<?php
$title = !empty($attributes['title']) ? $attributes['title'] : 'בדיקת מלאי / הצעת מחיר מרוכזת — מרקט נט';
$endpoint = function_exists('rest_url') ? rest_url('marketnet-sovereign/v1/lead') : '/wp-json/marketnet-sovereign/v1/lead';
?>
<dialog id="mn-quote-dialog" class="mn-dialog" aria-labelledby="mn-quote-title">
  <div class="mn-dialog-head">
    <h2 id="mn-quote-title"><?php echo esc_html($title); ?></h2>
    <button type="button" class="mn-dialog-close" aria-label="סגירת חלון">&times;</button>
  </div>
  <div class="mn-dialog-body">
    <form class="mn-form mn-lead-form" data-endpoint="<?php echo esc_url($endpoint); ?>" novalidate>
      <div class="mn-hp" aria-hidden="true">
        <label for="mn-qd-web">Website</label>
        <input id="mn-qd-web" name="website" type="text" tabindex="-1" autocomplete="off">
      </div>
      <div class="mn-field">
        <label for="mn-qd-name">שם מלא / שם העסק *</label>
        <input id="mn-qd-name" name="name" type="text" required autocomplete="name">
      </div>
      <div class="mn-field">
        <label for="mn-qd-email">כתובת דוא״ל *</label>
        <input id="mn-qd-email" name="email" type="email" required autocomplete="email">
      </div>
      <div class="mn-field">
        <label for="mn-qd-dept">מחלקה מבוקשת</label>
        <select id="mn-qd-dept" name="department">
          <option value="כלי עבודה וציוד טכני">כלי עבודה וציוד טכני</option>
          <option value="תאורה וחשמל">תאורה וחשמל</option>
          <option value="צבע, דבקים ותחזוקה">צבע, דבקים ותחזוקה</option>
          <option value="אינסטלציה ואמבטיה">אינסטלציה ואמבטיה</option>
          <option value="הכל לבית, למטבח ולניקיון">הכל לבית, למטבח ולניקיון</option>
          <option value="גינון, קמפינג ואביזרים לרכב">גינון, קמפינג ואביזרים לרכב</option>
          <option value="רכש לעסקים וטמבוריות (B2B)">רכש לעסקים וטמבוריות (B2B)</option>
        </select>
      </div>
      <div class="mn-field">
        <label for="mn-qd-msg">רשימת פריטים / כמויות</label>
        <textarea id="mn-qd-msg" name="message" rows="3"></textarea>
      </div>
      <label class="mn-consent">
        <input type="checkbox" name="consent" value="1" required>
        <span>אני מאשר/ת את <a href="/privacy-policy/">מדיניות הפרטיות (תיקון 13)</a> לצורך טיפול בבקשה בלבד.</span>
      </label>
      <button type="submit" class="mn-btn mn-btn-primary">שליחת בקשה להצעת מחיר</button>
      <div class="mn-form-status" role="status" aria-live="polite"></div>
    </form>
  </div>
</dialog>
