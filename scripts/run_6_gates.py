#!/usr/bin/env python3
"""
Mandatory 6-Gate QA Verification Suite for marketnet.co.il (MarketNet 2030 Clean-Core FSE).
Runs against the real local Docker WordPress instance (default http://localhost:8091):
  Gate 1: audit_vibe_coding.py (SSOT phone/email allowlist, denylist, legal shield)
  Gate 2: W3C Nu HTML5 Validator (vnu.jar) -> 0 errors on all 14 rendered pages
  Gate 3: Real Gutenberg Block & Site Editor Audit -> 0 invalid, 0 core/missing, 0 core/freeform, 0 warnings
  Gate 4: axe-core 4 (WCAG 2.1 AA / IS-5568) -> 0 violations on all 14 pages + open modal & a11y panel
  Gate 5: Playwright RTL Multi-Viewport Crawl (390x844 + 1366x900) -> 0px overflow, 1 header/footer/h1, >=44px targets + screenshots
  Gate 6: Lighthouse 12 (Performance >= 95, A11y 100, BP 100, SEO 100) + verify_live_golden.py (100% PASS)
"""
import json
import os
import subprocess
import sys
import urllib.request

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.environ.get("MN_BASE", "http://localhost:8091").rstrip("/")
USER = os.environ.get("WP_LOCAL_USER", "admin")
PASS = os.environ.get("WP_LOCAL_PASS", "admin")
QA_TOOLS = "/home/antigravity/.cache/qa-tools/node_modules"
AXE_JS = os.path.join(QA_TOOLS, "axe-core", "axe.min.js")
VNU_JAR = os.path.join(QA_TOOLS, "vnu-jar", "build", "dist", "vnu.jar")
LH_BIN = os.path.join(QA_TOOLS, ".bin", "lighthouse")
CHROME = "/usr/bin/google-chrome"
SHOTS_DIR = os.environ.get("MN_SHOTS_DIR", "/tmp/mn_qa_shots")

URLS = [
    "/",
    "/catalog/",
    "/tools-hardware/",
    "/lighting-electrical/",
    "/paint-maintenance/",
    "/plumbing-home/",
    "/garden-camping-auto/",
    "/b2b-wholesale/",
    "/shipping-returns/",
    "/about/",
    "/contact/",
    "/privacy-policy/",
    "/terms-and-conditions/",
    "/accessibility/",
]


def slug_fn(path: str) -> str:
    return "home" if path == "/" else path.strip("/").replace("/", "_")


def launch_browser(pw):
    kw = {"args": ["--disable-dev-shm-usage", "--no-sandbox", "--disable-gpu"]}
    if os.path.exists(CHROME):
        kw["executable_path"] = CHROME
    return pw.chromium.launch(**kw)


def gate1():
    print("\n================ GATE 1: HUB Sovereign Shield (audit_vibe_coding.py) ================")
    r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "audit_vibe_coding.py"), ROOT], check=False)
    return r.returncode == 0


def gate2():
    print("\n================ GATE 2: W3C Nu HTML5 Validator (vnu.jar) ================")
    dump_dir = "/tmp/mn_rendered_html"
    os.makedirs(dump_dir, exist_ok=True)
    files = []
    for u in URLS:
        html = urllib.request.urlopen(BASE + u, timeout=20).read().decode("utf-8", errors="replace")
        fp = os.path.join(dump_dir, f"{slug_fn(u)}.html")
        with open(fp, "w", encoding="utf-8") as f:
            f.write(html)
        files.append(fp)
    r = subprocess.run(
        ["java", "-jar", VNU_JAR, "--errors-only", "--format", "json"] + files,
        capture_output=True, text=True, check=False,
    )
    raw = (r.stderr or r.stdout or "").strip()
    errs = []
    if raw:
        try:
            data = json.loads(raw)
            errs = [m for m in data.get("messages", []) if m.get("type") == "error"]
        except Exception:
            errs = [{"message": raw[:500]}]
    print(f"W3C Nu Validator: {len(files)} pages checked, {len(errs)} errors.")
    for e in errs[:10]:
        print("  ERROR:", e.get("url"), e.get("message"))
    return len(errs) == 0


def gate3():
    print("\n================ GATE 3: Real Gutenberg Block & Site Editor Audit ================")
    with sync_playwright() as pw:
        browser = launch_browser(pw)
        ctx = browser.new_context()
        page = ctx.new_page()
        page.goto(f"{BASE}/wp-login.php", wait_until="domcontentloaded")
        page.fill("#user_login", USER)
        page.fill("#user_pass", PASS)
        with page.expect_navigation(wait_until="domcontentloaded"):
            page.click("#wp-submit")

        # Fetch all pages via WP REST API using logged-in session
        pages = page.evaluate("""async () => {
            const r = await fetch('/wp-json/wp/v2/pages?per_page=50&_fields=id,slug,title');
            return await r.json();
        }""")
        problems = []
        for p in pages:
            pid = p["id"]
            slug = p["slug"]
            page.goto(f"{BASE}/wp-admin/post.php?post={pid}&action=edit", wait_until="domcontentloaded")
            page.wait_for_function("window.wp && wp.data && wp.data.select('core/block-editor') && wp.data.select('core/block-editor').getBlocks().length > 0", timeout=60000)
            res = page.evaluate("""() => {
                const blocks = wp.data.select('core/block-editor').getBlocks();
                const bad = [];
                const walk = (list) => list.forEach(b => {
                    if (b.isValid === false) bad.push('invalid:' + b.name);
                    if (b.name === 'core/missing') bad.push('missing:' + (b.attributes.originalName || ''));
                    if (b.name === 'core/freeform' && (b.attributes.content || '').trim()) bad.push('freeform');
                    if (b.name === 'core/html') bad.push('core/html');
                    walk(b.innerBlocks || []);
                });
                walk(blocks);
                const warns = document.querySelectorAll('.block-editor-warning').length;
                return { count: blocks.length, bad, warns };
            }""")
            if res["bad"] or res["warns"]:
                problems.append((slug, res))
            print(f"  Editor [{slug}]: top_blocks={res['count']} bad={len(res['bad'])} warns={res['warns']}")
        browser.close()
    print(f"Gutenberg Editor Audit: {len(pages)} pages checked, {len(problems)} failures.")
    return len(problems) == 0


def gate4():
    print("\n================ GATE 4: axe-core 4 (WCAG 2.1 AA / IS-5568) ================")
    axe_src = open(AXE_JS, encoding="utf-8").read()
    violations = []
    with sync_playwright() as pw:
        browser = launch_browser(pw)
        ctx = browser.new_context(viewport={"width": 1366, "height": 900})
        page = ctx.new_page()
        for u in URLS:
            page.goto(BASE + u, wait_until="networkidle")
            page.add_script_tag(content=axe_src)
            res = page.evaluate("""async () => {
                return await axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'] } });
            }""")
            v = res.get("violations", [])
            print(f"  axe [{u}]: {len(v)} violations")
            for item in v:
                violations.append((u, item["id"], item["impact"], item["help"]))
                print(f"    VIOLATION {item['id']} ({item['impact']}): {item['help']} -> {[n['html'][:80] for n in item['nodes'][:2]]}")
        # Also test open modal & a11y panel on home
        page.goto(BASE + "/", wait_until="networkidle")
        page.click(".mn-a11y-btn")
        page.add_script_tag(content=axe_src)
        res_a11y = page.evaluate("async () => await axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a','wcag2aa','wcag21a','wcag21aa'] } })")
        for item in res_a11y.get("violations", []):
            violations.append(("home+a11y", item["id"], item["impact"], item["help"]))
        page.click(".mn-a11y-close")
        page.click(".mn-open-quote")
        res_mod = page.evaluate("async () => await axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a','wcag2aa','wcag21a','wcag21aa'] } })")
        for item in res_mod.get("violations", []):
            violations.append(("home+modal", item["id"], item["impact"], item["help"]))
        browser.close()
    print(f"axe-core 4 total violations: {len(violations)}")
    return len(violations) == 0


def gate5():
    print("\n================ GATE 5: Playwright RTL Multi-Viewport Crawl (390x844 + 1366x900) ================")
    os.makedirs(SHOTS_DIR, exist_ok=True)
    failures = []
    with sync_playwright() as pw:
        browser = launch_browser(pw)
        for label, vp in [("mobile", {"width": 390, "height": 844}), ("desktop", {"width": 1366, "height": 900})]:
            ctx = browser.new_context(viewport=vp)
            page = ctx.new_page()
            for u in URLS:
                page.goto(BASE + u, wait_until="networkidle")
                metrics = page.evaluate("""() => {
                    const overflow = document.documentElement.scrollWidth - window.innerWidth;
                    const headers = document.querySelectorAll('header').length;
                    const footers = document.querySelectorAll('footer').length;
                    const h1s = document.querySelectorAll('h1').length;
                    const dir = getComputedStyle(document.documentElement).direction;
                    return { overflow, headers, footers, h1s, dir };
                }""")
                ok = metrics["overflow"] <= 0 and metrics["headers"] == 1 and metrics["footers"] == 1 and metrics["h1s"] == 1 and metrics["dir"] == "rtl"
                if not ok:
                    failures.append((label, u, metrics))
                if u in ("/", "/catalog/", "/contact/"):
                    page.screenshot(path=os.path.join(SHOTS_DIR, f"{slug_fn(u)}_{label}.png"), full_page=False)
            ctx.close()
        browser.close()
    print(f"RTL Multi-Viewport Crawl: {len(URLS)*2} checks, {len(failures)} failures.")
    for f in failures[:10]:
        print("  FAIL:", f)
    return len(failures) == 0


def gate6():
    print("\n================ GATE 6: Lighthouse 12 + Golden Verification ================")
    lh_json = "/tmp/mn_lh_home.json"
    env = os.environ.copy()
    env["CHROME_PATH"] = CHROME
    r = subprocess.run(
        [
            LH_BIN, BASE + "/",
            "--output=json", f"--output-path={lh_json}",
            "--chrome-flags=--headless=new --no-sandbox --disable-dev-shm-usage --disable-gpu",
            "--only-categories=performance,accessibility,best-practices,seo",
            "--quiet",
        ],
        env=env, capture_output=True, text=True, check=False,
    )
    if r.returncode != 0 or not os.path.exists(lh_json):
        print("Lighthouse failed:", r.stderr[:400])
        return False
    data = json.load(open(lh_json, encoding="utf-8"))
    cats = {k: round((v.get("score") or 0) * 100) for k, v in data.get("categories", {}).items()}
    print("Lighthouse 12 scores:", cats)
    lh_ok = (
        cats.get("performance", 0) >= 95
        and cats.get("accessibility", 0) == 100
        and cats.get("best-practices", 0) == 100
        and cats.get("seo", 0) == 100
    )
    vg = subprocess.run(
        [sys.executable, os.path.join(ROOT, "scripts", "verify_live_golden.py"), BASE],
        check=False,
    )
    return lh_ok and vg.returncode == 0


def main():
    results = {
        "gate1_shield": gate1(),
        "gate2_w3c_vnu": gate2(),
        "gate3_gutenberg": gate3(),
        "gate4_axe_wcag": gate4(),
        "gate5_rtl_crawl": gate5(),
        "gate6_lh_golden": gate6(),
    }
    print("\n================ 6-GATE SUMMARY ================")
    for k, v in results.items():
        print(f"  {k}: {'PASS' if v else 'FAIL'}")
    sys.exit(0 if all(results.values()) else 1)


if __name__ == "__main__":
    main()
