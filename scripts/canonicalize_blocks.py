#!/usr/bin/env python3
"""
Canonicalize block markup through the REAL WordPress Gutenberg editor (marketnet-2030 v1.0.0).
Round-trips every page (*.blocks.html) and theme part/template through:
  wp.blocks.parse -> createBlock (recursive) -> serialize -> re-parse
Fails non-zero if ANY block is invalid, core/missing, core/freeform, non-idempotent, or drops visible text.

Usage:
  python3 scripts/canonicalize_blocks.py build_blocks build_blocks
  python3 scripts/canonicalize_blocks.py --theme wp-theme/marketnet-2030
"""
import glob
import os
import re
import sys
from html.parser import HTMLParser

from playwright.sync_api import sync_playwright

WP = os.environ.get("WP_LOCAL_URL", "http://localhost:8091").rstrip("/")
USER = os.environ.get("WP_LOCAL_USER", "admin")
PASS = os.environ.get("WP_LOCAL_PASS", "admin")

ROUNDTRIP_JS = r"""
(markup) => {
  const B = wp.blocks;
  const rebuild = (b) => {
    if (b.name === 'core/freeform' && !(b.attributes.content || '').trim()) return null;
    return B.createBlock(b.name, { ...b.attributes }, b.innerBlocks.map(rebuild).filter(Boolean));
  };
  const first = B.parse(markup);
  const out = B.serialize(first.map(rebuild).filter(Boolean));
  const problems = [];
  const walk = (list, path) => list.forEach((b, i) => {
    const p = path + '/' + b.name + '[' + i + ']';
    if (b.name === 'core/missing') problems.push('missing ' + p + ' ' + (b.attributes.originalName || ''));
    else if (b.name === 'core/freeform' && (b.attributes.content || '').trim()) problems.push('freeform ' + p);
    else if (b.isValid === false) problems.push('invalid ' + p);
    walk(b.innerBlocks || [], p);
  });
  const again = B.parse(out);
  walk(again, '');
  const firstInvalid = [];
  const w2 = (list) => list.forEach((b) => { if (b.isValid === false) firstInvalid.push(b.name); w2(b.innerBlocks || []); });
  w2(first);
  const count = (list) => list.reduce((n, b) => n + 1 + count(b.innerBlocks || []), 0);
  return { out, problems, firstInvalid, blocks: count(again), stable: B.serialize(again) === out };
}
"""


class _TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []

    def handle_data(self, data):
        self.parts.append(data)


def visible_text(markup: str) -> str:
    s = re.sub(r"<!--.*?-->", " ", markup, flags=re.S)
    p = _TextExtractor()
    p.feed(s)
    return re.sub(r"\s+", " ", " ".join(p.parts)).strip()


def open_editor(pw):
    launch_kw = {"args": ["--disable-dev-shm-usage", "--no-sandbox", "--disable-gpu"]}
    if os.path.exists("/usr/bin/google-chrome"):
        launch_kw["executable_path"] = "/usr/bin/google-chrome"
    browser = pw.chromium.launch(**launch_kw)
    last = None
    for _ in range(5):
        ctx = browser.new_context()
        page = ctx.new_page()
        try:
            page.goto(f"{WP}/wp-login.php", wait_until="domcontentloaded")
            page.fill("#user_login", USER)
            page.fill("#user_pass", PASS)
            with page.expect_navigation(wait_until="domcontentloaded"):
                page.click("#wp-submit")
            page.goto(f"{WP}/wp-admin/post-new.php?post_type=page", wait_until="domcontentloaded")
            page.wait_for_function(
                "window.wp && wp.blocks && wp.blocks.getBlockType('core/paragraph') && wp.blocks.getBlockType('mn/contact-form')"
                " && wp.blocks.getBlockType('core/navigation')",
                timeout=120000,
            )
            return browser, page
        except Exception as e:
            last = e
            ctx.close()
    browser.close()
    raise last


def canonicalize_files(pairs):
    failed = 0
    with sync_playwright() as pw:
        browser, page = open_editor(pw)
        for src, dst in pairs:
            raw = open(src, encoding="utf-8").read()
            res = page.evaluate(ROUNDTRIP_JS, raw)
            t_in = visible_text(raw)
            t_out = visible_text(res["out"])
            text_ok = (t_in == t_out)
            ok = (not res["problems"]) and res["stable"] and text_ok
            status = "OK" if ok else "FAIL"
            print(f"[{status}] {os.path.basename(src)}: blocks={res['blocks']} stable={res['stable']} text_ok={text_ok} problems={res['problems']}")
            if not ok:
                failed += 1
            else:
                with open(dst, "w", encoding="utf-8", newline="\n") as f:
                    f.write(res["out"] + "\n")
        browser.close()
    return failed


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--theme":
        tdir = sys.argv[2]
        files = sorted(glob.glob(os.path.join(tdir, "parts", "*.html")) + glob.glob(os.path.join(tdir, "templates", "*.html")))
        pairs = [(f, f) for f in files]
    elif len(sys.argv) == 3:
        src_dir, dst_dir = sys.argv[1], sys.argv[2]
        os.makedirs(dst_dir, exist_ok=True)
        files = sorted(glob.glob(os.path.join(src_dir, "*.blocks.html")))
        pairs = [(f, os.path.join(dst_dir, os.path.basename(f))) for f in files]
    else:
        print("Usage: canonicalize_blocks.py <src_dir> <dst_dir> | --theme <theme_dir>")
        sys.exit(2)

    failed = canonicalize_files(pairs)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
