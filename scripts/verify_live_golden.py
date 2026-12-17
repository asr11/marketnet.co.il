#!/usr/bin/env python3
"""
Golden Live / Local Verification Script for marketnet.co.il.
Verifies all 14 core pages, /llms.txt, security headers, JSON-LD @graph,
SSOT contact channels (072-3951709 + office@marketnet.co.il), and company #516263779.
"""
import sys
import urllib.request

BASE = (sys.argv[1] if len(sys.argv) > 1 else "https://marketnet.co.il").rstrip("/")

PAGES = [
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

REQUIRED_HEADERS = [
    "x-content-type-options",
    "x-frame-options",
    "referrer-policy",
    "permissions-policy",
    "strict-transport-security",
]


def main():
    passed = 0
    total = len(PAGES) + 2
    for u in PAGES:
        req = urllib.request.Request(BASE + u, headers={"User-Agent": "MarketNet-Golden-Verifier/1.0"})
        with urllib.request.urlopen(req, timeout=20) as resp:
            code = resp.status
            body = resp.read().decode("utf-8", errors="replace")
            hdrs = {k.lower(): v for k, v in resp.headers.items()}
            ok = (
                code == 200
                and "516263779" in body
                and "office@marketnet.co.il" in body
                and "072-3951709" in body
                and "ט.ל.ח" in body
                and "application/ld+json" in body
                and all(h in hdrs for h in REQUIRED_HEADERS)
            )
            print(f"  [{'PASS' if ok else 'FAIL'}] {u} (HTTP {code})")
            if ok:
                passed += 1

    # /llms.txt
    with urllib.request.urlopen(BASE + "/llms.txt", timeout=15) as resp:
        txt = resp.read().decode("utf-8", errors="replace")
        ok = resp.status == 200 and "516263779" in txt and "office@marketnet.co.il" in txt
        print(f"  [{'PASS' if ok else 'FAIL'}] /llms.txt (HTTP {resp.status})")
        if ok:
            passed += 1

    # REST lead validation check (missing consent -> 400)
    try:
        req = urllib.request.Request(
            BASE + "/wp-json/marketnet-sovereign/v1/lead",
            data=b'{"name":"Test","email":"office@marketnet.co.il","consent":false}',
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        urllib.request.urlopen(req, timeout=15)
        print("  [FAIL] /wp-json/marketnet-sovereign/v1/lead accepted without consent")
    except urllib.error.HTTPError as e:
        ok = e.code == 400
        print(f"  [{'PASS' if ok else 'FAIL'}] /wp-json/marketnet-sovereign/v1/lead Amendment-13 guard (HTTP {e.code})")
        if ok:
            passed += 1

    print(f"\nGolden Verification: {passed}/{total} PASS")
    sys.exit(0 if passed == total else 1)


if __name__ == "__main__":
    main()
