# AGENTS.md — ספר הפיקוד, המשילות וה־QA (`marketnet.co.il`)

**סמכות פיקוד עליונה:** האב מערכות מתקדמות בע"מ (`HUB Advanced Systems Ltd`, `ח.פ. 516263779`) — יו"ר הדירקטוריון: **אשר נובחוב**  
**פילוסופיית ליבה:** **"הכל צפוי והרשות נתונה"** (*מערכות, לא גיבורים*) — 100% דיוק דטרמיניסטי (`EEUMA`), אפס הזיות, אפס חשיפה משפטית, ו־100% עריכת WYSIWYG תקנית ב־WordPress 7.x FSE + תאימות מלאה ל־WooCommerce.

---

## 1. חוקת הנתונים ומקורות האמת (`inventory/DATA_GOVERNANCE_SSOT.json`)

לפני כל שינוי קוד, תוכן, תבנית או מחיר — קרא את **`inventory/DATA_GOVERNANCE_SSOT.json`** ואת **`ASSET_CARD.json`**.

| דירוג | שכבה | מקור האמת המוסמך | הערכים המאומתים והמחייבים עבור `marketnet.co.il` |
|---|---|---|---|
| **Rank 1** | `OBSERVED` | **רשם החברות + הסכם שותפות עסקית** | • מפעיל המרחב הדיגיטלי והטכנולוגי: **`האב מערכות מתקדמות בע"מ`** (`HUB Advanced Systems Ltd.`, **`ח.פ. 516263779`**) |
| **Rank 2** | `OBSERVED` | **צילום מצב חי 17.12.2026** (Cloudflare DNS + `marketnet.e-shop6.co.il`) | • מותג: **`מרקט נט` (`MarketNet`)** · דומיין: `marketnet.co.il` (`InterSpace` + Cloudflare `cruz`/`jack`) · דוא"ל: Hostinger MX<br>• ערוצי קשר פומביים מאומתים בלבד: **`office@marketnet.co.il`** · טלפון עסקי וירטואלי (`PayCall`): **`072-3951709`** |
| **Rank 3** | `OBSERVED` | **תיקיית הנכס ב־Drive** (`Basic marketnet.xlsx`, `טמפלייט טמבוריות.csv`) | • 6 מחלקות על (27 תתי־קטגוריות): כלי עבודה וציוד טכני · תאורה וחשמל · צבע, דבקים ותחזוקה · אינסטלציה ואמבטיה · הכל לבית, למטבח ולניקיון · גינה, מרפסת, קמפינג ורכב |
| **Rank 4** | `POLICY` | **הנחיית יו"ר 17.12.2026 + `HUB Sovereign Shield`** | • בנייה **מאפס** ב־WordPress 7.x FSE טהור + תאימות מלאה ל־WooCommerce (ללא `e-shop6`, ללא `UserWay`, ללא `CookieYes`)<br>• חובה בכל פוטר ועמוד: `האב מערכות מתקדמות בע"מ (ח.פ. 516263779)`, `office@marketnet.co.il`, `072-3951709`, `"ו/או"`, `"ט.ל.ח."`, קישורים ל־`/privacy-policy/`, `/terms-and-conditions/`, `/shipping-returns/`, `/accessibility/` |
| **Rank 5** | `CLAIM` | **מורשת שגויה / מספרים פרטיים / הזיות (`exit 1` ב־`audit_vibe_coding.py`)** | • **אסור:** כל מספר טלפון פרט ל־`072-3951709` · כל דוא"ל פרט ל־`office@marketnet.co.il`<br>• **אסור:** `e-shop6.co.il`, `"ייעוץ חינם"`, `"המחיר הזול בארץ"`, מחירי דמו מומצאים וסלאגי דמו (`long-sleeve-tee`, `hoodie-with-zipper`, `v-neck-t-shirt`) |

---

## 2. ארכיטקטורת WordPress 7.x Clean-Core FSE (`marketnet-2030` v1.0.0)

1. **100% WYSIWYG בלוקי ליבה:** כל 14 העמודים בנויים מבלוקי ליבה טהורים (`core/group`, `core/heading`, `core/paragraph`, `core/list`, `core/table`, `core/buttons`, `core/details`, `core/navigation`) ללא `core/html` וללא `core/freeform`.
2. **5 בלוקים דינמיים (`apiVersion: 3` + `InspectorControls`):**
   - `mn/contact-form` · `mn/quote-modal` · `mn/live-status` · `mn/sticky-bar` · `mn/a11y`
3. **תאימות מלאה ל־WooCommerce (אופציונלי):** התבנית והתוסף עובדים 100% עצמאית על התקנת וורדפרס נקייה מאפס ומשתלבים אוטומטית עם WooCommerce (חנות, עגלה, תשלום, ייבוא קטלוג CSV).
4. **"WordPress Wins":** סנכרון תוכן מגבה כל עמוד ב־`inventory/wp_backup/` ומשווה `sha256(content.raw)` מול `mn_deployed_hash` כדי לא לדרוס עריכה אנושית ללא `--force`.

---

## 3. 6 שערי החובה לפני חתימת `SHA256SUMS`

1. `python3 scripts/audit_vibe_coding.py .` → **`exit 0`** (רק `072-3951709` ו־`office@marketnet.co.il`, 0 ביטויים אסורים, מגן משפטי מלא).
2. **W3C Nu HTML Validator (`vnu.jar`)** → **`0 errors`** בכל 14 העמודים המרונדרים.
3. **Gutenberg Block & Site Editor Audit (Docker WordPress + Playwright)** → **`0 invalid`, `0 core/missing`, `0 core/freeform`, `0 warnings`**.
4. **`axe-core 4` (`WCAG 2.1 AA` / ת"י 5568)** → **`0 violations`** בכל 14 העמודים.
5. **Playwright RTL Multi-Viewport (`390×844` + `1366×900`)** → `0px` גלישה אופקית, יעדי מגע `≥ 44px`, בדיוק `1 <header>`, `1 <footer>`, `1 <h1>`.
6. **Lighthouse 12 + Security Headers + `verify_live_golden.py`** → `Performance ≥ 95`, `A11y 100`, `Best Practices 100`, `SEO 100`, ו־`100% PASS`.
