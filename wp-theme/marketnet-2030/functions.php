<?php
if (!defined('ABSPATH')) {
    exit;
}

define('MN_THEME_VER', '1.0.0');

add_action('after_setup_theme', function () {
    add_theme_support('title-tag');
    add_theme_support('post-thumbnails');
    add_theme_support('wp-block-styles');
    add_theme_support('responsive-embeds');
    add_theme_support('editor-styles');
    add_editor_style('assets/css/marketnet.css');

    // Optional full WooCommerce compatibility
    add_theme_support('woocommerce');
    add_theme_support('wc-product-gallery-zoom');
    add_theme_support('wc-product-gallery-lightbox');
    add_theme_support('wc-product-gallery-slider');
});

add_action('init', function () {
    // Register 5 dynamic apiVersion 3 blocks
    $blocks_dir = get_template_directory() . '/blocks';
    foreach (array('a11y', 'live-status', 'contact-form', 'quote-modal', 'sticky-bar') as $b) {
        $path = $blocks_dir . '/' . $b;
        if (file_exists($path . '/block.json')) {
            register_block_type($path);
        }
    }

    // Register button styles
    if (function_exists('register_block_style')) {
        register_block_style('core/button', array('name' => 'primary', 'label' => 'כתום ראשי'));
        register_block_style('core/button', array('name' => 'secondary', 'label' => 'כחול תעשייתי'));
        register_block_style('core/button', array('name' => 'teal', 'label' => 'טורקיז אמון'));
        register_block_style('core/button', array('name' => 'outline', 'label' => 'מסגרת'));
    }
});

add_action('wp_enqueue_scripts', function () {
    wp_enqueue_style('marketnet-2030', get_template_directory_uri() . '/assets/css/marketnet.css', array(), MN_THEME_VER);
    wp_enqueue_script('marketnet-2030', get_template_directory_uri() . '/assets/js/marketnet.js', array(), MN_THEME_VER, true);
});

// Clean head + local font preloads + SVG favicon
add_action('init', function () {
    remove_action('wp_head', 'print_emoji_detection_script', 7);
    remove_action('wp_print_styles', 'print_emoji_styles');
    remove_action('wp_head', 'wp_generator');
    remove_action('wp_head', 'wlwmanifest_link');
    remove_action('wp_head', 'rsd_link');
});

add_action('wp_head', function () {
    $uri = get_template_directory_uri();
    echo '<link rel="preload" href="' . esc_url($uri . '/assets/fonts/heebo-hebrew.woff2') . '" as="font" type="font/woff2" crossorigin="anonymous">' . "\n";
    echo '<link rel="preload" href="' . esc_url($uri . '/assets/fonts/rubik-hebrew.woff2') . '" as="font" type="font/woff2" crossorigin="anonymous">' . "\n";
    echo '<link rel="icon" type="image/svg+xml" href="' . esc_url($uri . '/assets/img/favicon.svg') . '">' . "\n";
}, 2);

add_action('wp_body_open', function () {
    echo '<a class="mn-skip" href="#mn-main">דלג לתוכן הראשי</a>' . "\n";
}, 1);

// Enforce lang="he-IL" dir="rtl"
add_filter('language_attributes', function ($output) {
    if (strpos($output, 'dir=') === false) {
        $output .= ' dir="rtl"';
    }
    return $output;
});
