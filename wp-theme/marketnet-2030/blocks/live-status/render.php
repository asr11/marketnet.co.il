<?php
$open = !empty($attributes['openText']) ? $attributes['openText'] : 'מוקד הזמנות פעיל כעת (א׳–ה׳ 09:00–17:00) · 072-3951709 · office@marketnet.co.il';
$closed = !empty($attributes['closedText']) ? $attributes['closedText'] : 'הזמנות ופניות אונליין 24/7 · מוקד טלפוני א׳–ה׳ 09:00–17:00 · 072-3951709';
?>
<div class="mn-live-status" data-open="<?php echo esc_attr($open); ?>" data-closed="<?php echo esc_attr($closed); ?>">
  <span class="mn-live-dot" aria-hidden="true"></span>
  <span class="mn-live-text"><?php echo esc_html($closed); ?></span>
</div>
