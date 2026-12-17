<?php
$label = !empty($attributes['buttonLabel']) ? $attributes['buttonLabel'] : 'נגישות';
$uid = function_exists('wp_unique_id') ? wp_unique_id('mn-a11y-') : 'mn-a11y-1';
?>
<div class="mn-a11y">
  <button type="button" class="mn-a11y-btn" aria-expanded="false" aria-controls="<?php echo esc_attr($uid); ?>" aria-label="פתיחת תפריט נגישות">
    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="4.5" r="2"/><path d="m4 9 8 1.5L20 9"/><path d="M12 10.5V16"/><path d="m8.5 21 3.5-5 3.5 5"/></svg>
    <span><?php echo esc_html($label); ?></span>
  </button>
  <div id="<?php echo esc_attr($uid); ?>" class="mn-a11y-panel" hidden>
    <div class="mn-a11y-head">
      <strong>התאמות נגישות (ת״י 5568)</strong>
      <button type="button" class="mn-a11y-close" aria-label="סגירת תפריט נגישות">&times;</button>
    </div>
    <div class="mn-a11y-grid">
      <button type="button" class="mn-a11y-opt" data-a11y="lg" aria-pressed="false">הגדלת גופן</button>
      <button type="button" class="mn-a11y-opt" data-a11y="hc" aria-pressed="false">ניגודיות גבוהה</button>
      <button type="button" class="mn-a11y-opt" data-a11y="links" aria-pressed="false">הדגשת קישורים</button>
      <button type="button" class="mn-a11y-opt" data-a11y="font" aria-pressed="false">גופן קריא (Arial)</button>
      <button type="button" class="mn-a11y-opt" data-a11y="nomotion" aria-pressed="false">עצירת אנימציות</button>
      <button type="button" class="mn-a11y-opt" data-a11y="reset">איפוס הגדרות</button>
    </div>
  </div>
</div>
