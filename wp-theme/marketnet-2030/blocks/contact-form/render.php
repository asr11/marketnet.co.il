<?php
$heading = !empty($attributes['heading']) ? $attributes['heading'] : 'פנייה למוקד מרקט נט / בקשת הצעת מחיר';
$submit = !empty($attributes['submitLabel']) ? $attributes['submitLabel'] : 'שליחת פנייה מאובטחת';
$uid = function_exists('wp_unique_id') ? wp_unique_id('mn-cf-') : 'mn-cf-1';
$endpoint = function_exists('rest_url') ? rest_url('marketnet-sovereign/v1/lead') : '/wp-json/marketnet-sovereign/v1/lead';
?>
<form class="mn-form mn-lead-form" data-endpoint="<?php echo esc_url($endpoint); ?>" novalidate>
  <h3><?php echo esc_html($heading); ?></h3>
  <div class="mn-hp" aria-hidden="true">
    <label for="<?php echo esc_attr($uid); ?>-web">Website</label>
    <input id="<?php echo esc_attr($uid); ?>-web" name="website" type="text" tabindex="-1" autocomplete="off">
  </div>
  <div class="mn-field">
    <label for="<?php echo esc_attr($uid); ?>-name">שם מלא / שם העסק *</label>
    <input id="<?php echo esc_attr($uid); ?>-name" name="name" type="text" required autocomplete="name">
  </div>
  <div class="mn-field">
    <label for="<?php echo esc_attr($uid); ?>-email">כתובת דוא״ל לחזרה *</label>
    <input id="<?php echo esc_attr($uid); ?>-email" name="email" type="email" required autocomplete="email">
  </div>
  <div class="mn-field">
    <label for="<?php echo esc_attr($uid); ?>-dept">מחלקה / נושא הפנייה</label>
    <select id="<?php echo esc_attr($uid); ?>-dept" name="department">
      <option value="כלי עבודה וציוד טכני">כלי עבודה וציוד טכני</option>
      <option value="תאורה וחשמל">תאורה וחשמל</option>
      <option value="צבע, דבקים ותחזוקה">צבע, דבקים ותחזוקה</option>
      <option value="אינסטלציה ואמבטיה">אינסטלציה ואמבטיה</option>
      <option value="הכל לבית, למטבח ולניקיון">הכל לבית, למטבח ולניקיון</option>
      <option value="גינון, קמפינג ואביזרים לרכב">גינון, קמפינג ואביזרים לרכב</option>
      <option value="רכש לעסקים וטמבוריות (B2B)">רכש לעסקים וטמבוריות (B2B)</option>
      <option value="שירות לקוחות / הזמנה קיימת / דיווח על טעות">שירות לקוחות / הזמנה קיימת / דיווח על טעות</option>
    </select>
  </div>
  <div class="mn-field">
    <label for="<?php echo esc_attr($uid); ?>-msg">פירוט מוצרים, מק״טים או שאלה</label>
    <textarea id="<?php echo esc_attr($uid); ?>-msg" name="message" rows="4"></textarea>
  </div>
  <label class="mn-consent">
    <input type="checkbox" name="consent" value="1" required>
    <span>אני מאשר/ת כי הפרטים שמסרתי יישמרו וישמשו את מפעיל האתר (האב מערכות מתקדמות בע״מ, ח.פ. 516263779) לצורך טיפול בפנייה ו/או מתן הצעת מחיר בלבד, בהתאם ל<a href="/privacy-policy/">מדיניות הפרטיות (תיקון 13)</a>.</span>
  </label>
  <button type="submit" class="mn-btn mn-btn-primary"><?php echo esc_html($submit); ?></button>
  <div class="mn-form-status" role="status" aria-live="polite"></div>
</form>
