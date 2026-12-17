#!/usr/bin/env python3
"""
HUB Sovereign Shield — Anti-Vibe-Coding, SSOT Contact Policy & Legal Safety Auditor (marketnet.co.il).
Enforces inventory/DATA_GOVERNANCE_SSOT.json:
  - allowed_public_phones -> ONLY 072-3951709 allowed on public surfaces; any other phone -> BLOCKER (exit 1)
  - allowed_public_emails -> ONLY office@marketnet.co.il allowed on public surfaces; any other email -> BLOCKER (exit 1)
  - forbidden_public_phrases -> e-shop6.co.il, private phones, ייעוץ חינם, המחיר הזול בארץ, demo slugs -> BLOCKER (exit 1)
  - mandatory legal disclaimer markers & company #516263779 in rendered HTML -> BLOCKER if missing
"""

import json
import os
import re
import sys

SCAN_EXTS = {".html", ".htm", ".tsx", ".jsx", ".ts", ".js", ".php", ".md"}
PUBLIC_EXTS = {".html", ".htm", ".tsx", ".jsx", ".ts", ".js", ".php"}
IGNORE_DIRS = {"node_modules", ".git", ".next", "dist", "build", "vendor", "storage", "__pycache__"}
GOVERNANCE_DOCS = {"AGENTS.md", "CLAUDE.md", "README.md"}

DUMMY_PHONE_RE = re.compile(r"\b0(?:5\d|[234789])[-\s]?(?:000000\d|123456\d|999999\d|555555\d)\b")
ANY_IL_PHONE_RE = re.compile(r"(?:\+972[-\s]?\d{1,2}[-\s]?\d{3}[-\s]?\d{4}|\b972\d{8,9}\b|\b0(?:5\d|7\d|[23489])[-\s]?\d{7}\b|\b1-?[78]00-?\d{6}\b)")
EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
COURT_CITATION_RE = re.compile(r'(?:ע"א|בג"ץ|רע"א|ת"א|ע"ע|ת"צ|ת"מ)\s+\d{2,6}/\d{2,4}')
DISCLAIMER_MARKERS = ("ט.ל.ח", "אינם מהווים ייעוץ", "אינו מהווה ייעוץ")


def _norm_digits(phone: str) -> str:
    d = re.sub(r"\D", "", phone)
    if d.startswith("972"):
        d = "0" + d[3:]
    return d


def _load_ssot(root_dir: str):
    ssot_path = os.path.join(root_dir, "inventory", "DATA_GOVERNANCE_SSOT.json")
    if not os.path.isfile(ssot_path):
        return None, set(), False, set(), []
    data = json.load(open(ssot_path, encoding="utf-8"))
    phone_policy = (data.get("policy_rules") or {}).get("allowed_public_phones") or {}
    allowed_raw = phone_policy.get("rule") or []
    strict_zero = bool(phone_policy.get("strict_zero_phones", False))
    allowed_norm = {_norm_digits(p) for p in allowed_raw if _norm_digits(p)}
    allowed_emails = {
        e.lower() for e in (((data.get("policy_rules") or {}).get("allowed_public_emails") or {}).get("rule") or [])
    }
    denylist = [
        item["pattern_or_value"]
        for item in ((data.get("claim_quarantine_and_denylist") or {}).get("forbidden_public_phrases") or [])
        if item.get("pattern_or_value")
    ]
    return ssot_path, allowed_norm, strict_zero, allowed_emails, denylist


def scan_directory(root_dir: str) -> int:
    ssot_path, allowed_norm, strict_zero, allowed_emails, forbidden_phrases = _load_ssot(root_dir)
    dummy_hits = []
    unverified_phone_hits = []
    unverified_email_hits = []
    forbidden_phrase_hits = []
    citation_hits = []
    html_files = []
    html_with_disclaimer = 0
    html_with_hp = 0

    for dirpath, dirnames, filenames in os.walk(root_dir):
        dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS]
        for fn in filenames:
            ext = os.path.splitext(fn)[1].lower()
            if ext not in SCAN_EXTS:
                continue
            fpath = os.path.join(dirpath, fn)
            rel = os.path.relpath(fpath, root_dir)
            if fn in GOVERNANCE_DOCS or rel.startswith("inventory" + os.sep) or rel.startswith("security" + os.sep):
                continue
            is_shield_php = rel.endswith("marketnet-sovereign.php")
            try:
                with open(fpath, "r", encoding="utf-8", errors="ignore") as f:
                    text = f.read()
            except OSError:
                continue

            if (
                ext in {".html", ".htm"}
                and not rel.startswith("wp-theme" + os.sep + "marketnet-2030" + os.sep + "templates")
                and not rel.startswith("wp-theme" + os.sep + "marketnet-2030" + os.sep + "parts")
                and not rel.startswith("build_blocks")
                and not rel.startswith("wp-plugin" + os.sep + "marketnet-sovereign" + os.sep + "canonical_blocks")
            ):
                html_files.append(rel)
                if any(m in text for m in DISCLAIMER_MARKERS):
                    html_with_disclaimer += 1
                if "516263779" in text:
                    html_with_hp += 1

            for m in DUMMY_PHONE_RE.finditer(text):
                dummy_hits.append((rel, m.group(0)))

            if ext in PUBLIC_EXTS:
                for m in ANY_IL_PHONE_RE.finditer(text):
                    ph = m.group(0)
                    if strict_zero or (allowed_norm and _norm_digits(ph) not in allowed_norm):
                        unverified_phone_hits.append((rel, ph))

                if allowed_emails:
                    for m in EMAIL_RE.finditer(text):
                        em = m.group(0).lower()
                        if em not in allowed_emails:
                            unverified_email_hits.append((rel, em))

            for m in COURT_CITATION_RE.finditer(text):
                citation_hits.append((rel, m.group(0)))

            if ext in PUBLIC_EXTS and fn not in {"verify_live_golden.py", "audit_vibe_coding.py"}:
                for phrase in forbidden_phrases:
                    if is_shield_php and phrase in {"long-sleeve-tee", "hoodie-with-zipper", "v-neck-t-shirt"}:
                        continue
                    if phrase in text:
                        forbidden_phrase_hits.append((rel, phrase))

    print("=== HUB SOVEREIGN SHIELD — AUDIT REPORT (marketnet.co.il) ===")
    print(f"Scanned root: {os.path.abspath(root_dir)}")
    if ssot_path:
        print(
            f"Bound SSOT:   {os.path.relpath(ssot_path, root_dir)} "
            f"(allowed_phones={sorted(allowed_norm)}, allowed_emails={sorted(allowed_emails)}, forbidden_phrases={len(forbidden_phrases)})"
        )
    print(f"Rendered HTML files scanned: {len(html_files)} (disclaimer: {html_with_disclaimer}, 516263779: {html_with_hp})")

    exit_code = 0
    if dummy_hits:
        print(f"\n[BLOCKER] Dummy phone numbers ({len(dummy_hits)}):", dummy_hits[:10])
        exit_code = 1
    if unverified_phone_hits:
        print(f"\n[BLOCKER] Disallowed phone numbers ({len(unverified_phone_hits)}):", sorted(set(unverified_phone_hits))[:15])
        exit_code = 1
    if unverified_email_hits:
        print(f"\n[BLOCKER] Unverified email addresses ({len(unverified_email_hits)}):", sorted(set(unverified_email_hits))[:15])
        exit_code = 1
    if forbidden_phrase_hits:
        print(f"\n[BLOCKER] Forbidden public phrases ({len(forbidden_phrase_hits)}):", sorted(set(forbidden_phrase_hits))[:15])
        exit_code = 1
    if citation_hits:
        print(f"\n[REVIEW] Court citations ({len(citation_hits)}):", citation_hits[:10])
    if html_files and (html_with_disclaimer < len(html_files) or html_with_hp < len(html_files)):
        print("\n[BLOCKER] Missing disclaimer or company #516263779 in some rendered HTML files.")
        exit_code = 1

    if exit_code == 0:
        print("RESULT: PASS (0 blockers)")
    return exit_code


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "."
    sys.exit(scan_directory(target))
