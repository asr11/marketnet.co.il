# marketnet.co.il — מרקט נט (WordPress 7.x Clean-Core FSE & WooCommerce-Ready)

**סמכות פיקוד ומשילות:** האב מערכות מתקדמות בע"מ (`HUB Advanced Systems Ltd.`, ח.פ. `516263779`)  
**ארכיטקטורה:** WordPress 7.x Clean-Core FSE (`marketnet-2030` v1.0.0) + תוסף מגן וריבונות (`marketnet-sovereign` v1.0.0) + תאימות מלאה ל־WooCommerce.

## עקרונות ליבה מאומתים (`OBSERVED` + `POLICY`)
- **ערוצי קשר רשמיים מאומתים בלבד:** `office@marketnet.co.il` · `072-3951709` (PayCall).
- **100% WYSIWYG בלוקי ליבה:** כל 14 העמודים בנויים מבלוקי ליבה טהורים (`core/group`, `core/heading`, `core/paragraph`, `core/list`, `core/table`, `core/buttons`, `core/details`, `core/navigation`), ללא `core/html` וללא `core/freeform`.
- **5 בלוקים דינמיים (`apiVersion: 3` + `InspectorControls`):** `mn/a11y`, `mn/live-status`, `mn/contact-form`, `mn/quote-modal`, `mn/sticky-bar`.
- **אפס תלויות חיצוניות צפות:** גופני `Rubik` + `Heebo` מקומיים ב־`woff2` עם `preload`, אייקוני SVG גיאומטריים, כלי נגישות נייטיבי ת"י 5568 AA, אפס עוגיות צד ג'.
- **תאימות מלאה ל־WooCommerce:** עובד 100% עצמאית על וורדפרס נקי מאפס ומשתלב אוטומטית עם WooCommerce (חנות, עגלה, תשלום וייבוא קטלוג).

## פקודות בנייה, קנוניזציה ואימות (6 שערי QA)
```bash
python3 scripts/build_block_theme.py      # בונה wp-theme/marketnet-2030 + dist/marketnet-2030.zip
python3 scripts/site_content.py           # מייצר 14 עמודים נקיים ל-build_blocks/
python3 scripts/build_shield_plugin.py    # אורז dist/marketnet-sovereign.zip כולל canonical_blocks/
python3 scripts/audit_vibe_coding.py .    # שער 1: מגן משפטי ו-SSOT (חייב exit 0)
python3 scripts/run_6_gates.py            # מריץ את כל 6 שערי ה-QA מול WordPress מקומי ב-Docker
```

## פריסה ל־Hostinger / WordPress ייצור
1. העלאת `dist/marketnet-2030.zip` (עיצוב → תבניות) והפעלתה.
2. העלאת `dist/marketnet-sovereign.zip` (תוספים → הוסף תוסף) והפעלתו.
3. סנכרון 14 העמודים הקנוניים באמצעות `wp marketnet sync` (או `scripts/deploy_marketnet_wp.py`).
4. ב־Cloudflare (Zone `58071eefeae19aa398b491aca1206098`): החלפת רשומת ה־CNAME הישנה (`marketnet.e-shop6.co.il` המחזירה `Error 1014`) ל־`A` של שרת ה־Hostinger + הוספת `www` CNAME.
