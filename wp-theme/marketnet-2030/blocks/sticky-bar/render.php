<?php
$cat = !empty($attributes['catalogLabel']) ? $attributes['catalogLabel'] : 'קטלוג';
$call = !empty($attributes['callLabel']) ? $attributes['callLabel'] : 'חיוג מהיר';
$quote = !empty($attributes['quoteLabel']) ? $attributes['quoteLabel'] : 'הצעת מחיר';
?>
<div class="mn-sticky-bar" role="region" aria-label="פעולות מהירות בנייד">
  <a class="mn-sticky-cat" href="/catalog/"><?php echo esc_html($cat); ?></a>
  <a class="mn-sticky-call" href="tel:+972723951709"><?php echo esc_html($call); ?></a>
  <button type="button" class="mn-sticky-quote mn-open-quote"><?php echo esc_html($quote); ?></button>
</div>
