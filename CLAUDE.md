# CLAUDE.md — MarketNet (`marketnet.co.il`) Sovereign Engineering Rules

Read [`AGENTS.md`](./AGENTS.md), [`ASSET_CARD.json`](./ASSET_CARD.json), and [`inventory/DATA_GOVERNANCE_SSOT.json`](./inventory/DATA_GOVERNANCE_SSOT.json) before making any change.

## Hard Invariants (Zero-Tolerance)
1. **Verified Contact Channels Only:**
   - Public Phone: `072-3951709` ONLY (PayCall verified). Never add any other phone number.
   - Public Email: `office@marketnet.co.il` ONLY. Never add personal or staging emails.
2. **Zero Legacy Leaks or Unverified Claims:**
   - Never reference `e-shop6.co.il`, unverified prices, `"ייעוץ חינם"`, `"המחיר הזול בארץ"`, or WooCommerce demo slugs.
3. **Legal Shield (`HUB Sovereign Shield`):**
   - Every page footer must display `האב מערכות מתקדמות בע"מ (ח.פ. 516263779)`, `office@marketnet.co.il`, `072-3951709`, `"ו/או"`, `"ט.ל.ח."`, and links to `/privacy-policy/`, `/terms-and-conditions/`, `/shipping-returns/`, and `/accessibility/`.
4. **WordPress 7.x Clean-Core FSE (`marketnet-2030`):**
   - 100% pure Gutenberg core blocks (`0 core/html`, `0 core/freeform`, `0 invalid`).
   - 5 dynamic blocks (`apiVersion: 3` + `InspectorControls`): `mn/contact-form`, `mn/quote-modal`, `mn/live-status`, `mn/sticky-bar`, `mn/a11y`.
5. **6 Mandatory QA Gates:**
   - Run `python3 scripts/run_6_gates.py` against local Docker WordPress before signing `SHA256SUMS` or deploying.
