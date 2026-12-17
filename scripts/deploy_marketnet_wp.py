#!/usr/bin/env python3
"""
Deploy canonical 14 pages to live/staging WordPress via WP REST API with "WordPress Wins" protection.
- Backs up every existing page to inventory/wp_backup/<slug>.html before touching it.
- Compares sha256(content.raw) against post meta mn_deployed_hash; skips human-edited pages unless --force.

Usage:
  WP_URL=https://marketnet.co.il WP_USER=ceo WP_APP_PASS=... python3 scripts/deploy_marketnet_wp.py [--force]
"""
import base64
import hashlib
import json
import os
import sys
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BLOCKS_DIR = os.path.join(ROOT, "build_blocks")
BACKUP_DIR = os.path.join(ROOT, "inventory", "wp_backup")


def api(base: str, auth_hdr: str, path: str, method: str = "GET", payload=None):
    url = base.rstrip("/") + "/wp-json" + path
    headers = {"Authorization": auth_hdr, "Accept": "application/json"}
    data = None
    if payload is not None:
        headers["Content-Type"] = "application/json; charset=utf-8"
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main():
    base = os.environ.get("WP_URL", "").strip()
    user = os.environ.get("WP_USER", "").strip()
    pw = os.environ.get("WP_APP_PASS", "").strip()
    force = "--force" in sys.argv
    if not (base and user and pw):
        print("Set WP_URL, WP_USER, and WP_APP_PASS environment variables.")
        sys.exit(2)

    token = base64.b64encode(f"{user}:{pw}".encode("utf-8")).decode("ascii")
    auth_hdr = f"Basic {token}"
    os.makedirs(BACKUP_DIR, exist_ok=True)
    reg = json.load(open(os.path.join(BLOCKS_DIR, "registry.json"), encoding="utf-8"))

    for item in reg:
        slug = item["slug"]
        title = item["title"]
        content = open(os.path.join(BLOCKS_DIR, item["file"]), encoding="utf-8").read()
        new_hash = hashlib.sha256(content.encode("utf-8")).hexdigest()
        existing = api(base, auth_hdr, f"/wp/v2/pages?slug={urllib.parse.quote(slug)}&context=edit&status=any")
        if existing:
            pg = existing[0]
            pid = pg["id"]
            raw = (pg.get("content") or {}).get("raw", "")
            with open(os.path.join(BACKUP_DIR, f"{slug}.html"), "w", encoding="utf-8") as bf:
                bf.write(raw)
            cur_hash = hashlib.sha256(raw.encode("utf-8")).hexdigest()
            deployed_hash = (pg.get("meta") or {}).get("mn_deployed_hash", "")
            if not force and deployed_hash and cur_hash != deployed_hash:
                print(f"[SKIP] {slug} (id={pid}) — human edited in WordPress")
                continue
            api(base, auth_hdr, f"/wp/v2/pages/{pid}", method="POST", payload={
                "title": title, "content": content, "status": "publish",
                "meta": {"mn_deployed_hash": new_hash},
            })
            print(f"[UPDATED] {slug} (id={pid})")
        else:
            created = api(base, auth_hdr, "/wp/v2/pages", method="POST", payload={
                "slug": slug, "title": title, "content": content, "status": "publish",
            })
            print(f"[CREATED] {slug} (id={created.get('id')})")


if __name__ == "__main__":
    main()
