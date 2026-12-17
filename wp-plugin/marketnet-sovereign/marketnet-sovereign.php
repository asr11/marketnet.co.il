<?php
/**
 * Plugin Name: MarketNet HUB Sovereign Shield
 * Plugin URI:  https://marketnet.co.il/
 * Description: מגן אבטחה, משילות, תיקון 13, AEO/GEO (/llms.txt + JSON-LD), הפניות 301 והקמה מאפס של 14 עמודי הליבה עבור marketnet.co.il — האב מערכות מתקדמות בע"מ (ח.פ. 516263779).
 * Version:     1.0.0
 * Author:      HUB Advanced Systems Ltd. (516263779)
 * Requires at least: 6.7
 * Requires PHP: 8.1
 * Text Domain: marketnet-sovereign
 */

if (!defined('ABSPATH')) {
    exit;
}

define('MN_SHIELD_VER', '1.0.0');
define('MN_SHIELD_EMAIL', 'office@marketnet.co.il');
define('MN_SHIELD_PHONE', '072-3951709');
define('MN_SHIELD_COMPANY_NO', '516263779');
define('MN_SHIELD_DIR', plugin_dir_path(__FILE__));

// =========================================================================
// 1. ACTIVATION: DB TABLE FOR LEADS / B2B QUOTES
// =========================================================================
register_activation_hook(__FILE__, function () {
    global $wpdb;
    $table = $wpdb->prefix . 'mn_leads';
    $charset = $wpdb->get_charset_collate();
    $sql = "CREATE TABLE IF NOT EXISTS {$table} (
        id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
        created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
        name VARCHAR(190) NOT NULL,
        email VARCHAR(190) NOT NULL,
        department VARCHAR(255) NOT NULL DEFAULT '',
        message TEXT NOT NULL,
        consent TINYINT(1) NOT NULL DEFAULT 1,
        source_url VARCHAR(500) NOT NULL DEFAULT '',
        ip_hash VARCHAR(64) NOT NULL DEFAULT '',
        PRIMARY KEY (id),
        KEY created_at (created_at)
    ) {$charset};";
    require_once ABSPATH . 'wp-admin/includes/upgrade.php';
    dbDelta($sql);
});

// =========================================================================
// 2. SECURITY HARDENING
// =========================================================================
add_filter('xmlrpc_enabled', '__return_false');
add_action('init', function () {
    if (defined('XMLRPC_REQUEST') && XMLRPC_REQUEST) {
        status_header(403);
        exit('Forbidden');
    }
});

add_filter('wp_sitemaps_add_provider', function ($provider, $name) {
    return ($name === 'users') ? false : $provider;
}, 10, 2);

add_filter('rest_endpoints', function ($endpoints) {
    if (!is_user_logged_in()) {
        unset($endpoints['/wp/v2/users'], $endpoints['/wp/v2/users/(?P<id>[\d]+)']);
    }
    return $endpoints;
});

add_filter('oembed_response_data', function ($data) {
    unset($data['author_name'], $data['author_url']);
    return $data;
});

add_action('template_redirect', function () {
    if (!is_admin() && (isset($_GET['author']) || is_author())) {
        wp_safe_redirect(home_url('/'), 301);
        exit;
    }
}, 1);

add_filter('login_errors', function () {
    return 'פרטי ההתחברות אינם נכונים.';
});

add_action('send_headers', function () {
    if (headers_sent()) {
        return;
    }
    header('Strict-Transport-Security: max-age=31536000; includeSubDomains; preload');
    header('X-Content-Type-Options: nosniff');
    header('X-Frame-Options: SAMEORIGIN');
    header('Referrer-Policy: strict-origin-when-cross-origin');
    header('Permissions-Policy: geolocation=(), microphone=(), camera=()');
});

// =========================================================================
// 3. LEGACY E-SHOP & WOOCOMMERCE DEMO SLUG 301 REDIRECTS
// =========================================================================
add_action('template_redirect', function () {
    $req = isset($_SERVER['REQUEST_URI']) ? (string) $_SERVER['REQUEST_URI'] : '/';
    $path = rawurldecode((string) wp_parse_url($req, PHP_URL_PATH));
    $norm = '/' . trim($path, '/') . '/';
    if ($norm === '//') {
        return;
    }
    $map = array(
        '/page/אודותינו/'              => '/about/',
        '/page/תקנון/'                 => '/terms-and-conditions/',
        '/cart.asp/'                   => '/catalog/',
        '/wishlist.asp/'               => '/catalog/',
        '/club.asp/'                   => '/b2b-wholesale/',
        '/product/long-sleeve-tee/'    => '/catalog/',
        '/product/hoodie-with-zipper/' => '/catalog/',
        '/product/v-neck-t-shirt/'     => '/catalog/',
        '/home/'                       => '/',
    );
    if (isset($map[$norm])) {
        wp_safe_redirect(home_url($map[$norm]), 301);
        exit;
    }
    if (strpos($norm, '/category/') === 0 || strpos($norm, '/department/') === 0) {
        wp_safe_redirect(home_url('/catalog/'), 301);
        exit;
    }
}, 2);

// =========================================================================
// 4. DYNAMIC /llms.txt AND /llms-full.txt (AEO / GEO)
// =========================================================================
add_action('template_redirect', function () {
    $req = isset($_SERVER['REQUEST_URI']) ? (string) $_SERVER['REQUEST_URI'] : '/';
    $path = (string) wp_parse_url($req, PHP_URL_PATH);
    if ($path !== '/llms.txt' && $path !== '/llms-full.txt') {
        return;
    }
    status_header(200);
    header('Content-Type: text/plain; charset=utf-8');
    $base = rtrim(home_url('/'), '/');
    $txt = "# מרקט נט — marketnet.co.il\n\n"
         . "> חנות אונליין לציוד טכני, כלי עבודה, תאורה, חשמל, צבע ותחזוקה, אינסטלציה, גינון, קמפינג ואביזרים לבית ולרכב.\n"
         . "> מפעיל המרחב הדיגיטלי והטכנולוגי: האב מערכות מתקדמות בע\"מ (HUB Advanced Systems Ltd., ח.פ. 516263779).\n"
         . "> ערוצי קשר רשמיים מאומתים: דוא\"ל office@marketnet.co.il | טלפון מוקד: 072-3951709.\n\n"
         . "## מחלקות ועמודי הליבה\n"
         . "- [דף הבית]({$base}/): מרקט נט — ציוד טכני, כלי עבודה והכל לבית באונליין.\n"
         . "- [קטלוג המחלקות המלא]({$base}/catalog/): 6 מחלקות על ו-27 תתי-קטגוריות.\n"
         . "- [כלי עבודה וציוד טכני]({$base}/tools-hardware/): כלי עבודה נטענים וחשמליים, סטים, ברגים, מקדחים, פרזול ומתקנים למסכים.\n"
         . "- [תאורה ומוצרי חשמל]({$base}/lighting-electrical/): פנסי הצפה ופרוז'קטורים, צמודי תקרה, גופי תאורה, נורות ואביזרי חשמל.\n"
         . "- [צבע, דבקים ותחזוקה]({$base}/paint-maintenance/): צבעים, ספריי צבע, מברשות ורולרים, דבקים וחומרי תחזוקה.\n"
         . "- [אינסטלציה, אמבטיה ומטבח]({$base}/plumbing-home/): ברזים, אביזרי אמבט, ברי מים וסננים, מוצרי חשמל לבית וחומרי ניקוי.\n"
         . "- [גינון, קמפינג ואביזרים לרכב]({$base}/garden-camping-auto/): הכל לגינה ולמרפסת, הדברה, ציוד קמפינג ואביזרים לרכב.\n"
         . "- [רכש לעסקים וטמבוריות B2B]({$base}/b2b-wholesale/): הזמנות מרוכזות לקבלנים, מוסדות, חברות אחזקה וטמבוריות.\n"
         . "- [משלוחים, החזרות וביטול עסקה]({$base}/shipping-returns/): מדיניות אספקה וביטול עסקה לפי חוק הגנת הצרכן.\n"
         . "- [אודות מרקט נט]({$base}/about/)\n"
         . "- [צור קשר ודיווח על טעות]({$base}/contact/)\n"
         . "- [מדיניות פרטיות — תיקון 13]({$base}/privacy-policy/)\n"
         . "- [תקנון האתר ותנאי שימוש]({$base}/terms-and-conditions/)\n"
         . "- [הצהרת נגישות — ת\"י 5568 AA]({$base}/accessibility/)\n\n"
         . "## הסתייגות משפטית\n"
         . "המידע והמפרטים באתר נועדו למידע כללי בלבד ו/או להמחשה; זמינות המלאי והמחיר הסופי נקבעים באישור ההזמנה בכתב בלבד. ט.ל.ח.\n";
    echo $txt;
    exit;
}, 0);

// =========================================================================
// 5. UNIFIED @graph JSON-LD (OnlineStore + Organization + FAQPage)
// =========================================================================
function mn_shield_schema_nodes() {
    $home = home_url('/');
    $nodes = array(
        array(
            '@type'     => array('Organization', 'OnlineStore'),
            '@id'       => $home . '#mn-store',
            'name'      => 'מרקט נט — MarketNet',
            'legalName' => 'האב מערכות מתקדמות בע״מ',
            'taxID'     => MN_SHIELD_COMPANY_NO,
            'url'       => $home,
            'email'     => MN_SHIELD_EMAIL,
            'telephone' => '+972-72-3951709',
            'address'   => array('@type' => 'PostalAddress', 'addressCountry' => 'IL'),
        ),
        array(
            '@type'      => 'WebSite',
            '@id'        => $home . '#mn-website',
            'url'        => $home,
            'name'       => 'מרקט נט — marketnet.co.il',
            'inLanguage' => 'he-IL',
            'publisher'  => array('@id' => $home . '#mn-store'),
        ),
    );
    if (is_singular()) {
        $post = get_post();
        if ($post) {
            $url = get_permalink($post);
            $bc = array(
                array('@type' => 'ListItem', 'position' => 1, 'name' => 'דף הבית', 'item' => $home),
            );
            if (!is_front_page()) {
                $bc[] = array('@type' => 'ListItem', 'position' => 2, 'name' => get_the_title($post), 'item' => $url);
            }
            $nodes[] = array('@type' => 'BreadcrumbList', '@id' => $url . '#mn-breadcrumb', 'itemListElement' => $bc);

            if (strpos($post->post_content, 'mn-faq-item') !== false
                && preg_match_all('/<details[^>]*mn-faq-item[^>]*>\s*<summary>(.*?)<\/summary>(.*?)<\/details>/is', $post->post_content, $m, PREG_SET_ORDER)) {
                $qa = array();
                foreach ($m as $pair) {
                    $q = trim(wp_strip_all_tags($pair[1]));
                    $a = trim(preg_replace('/\s+/', ' ', wp_strip_all_tags($pair[2])));
                    if ($q && $a) {
                        $qa[] = array('@type' => 'Question', 'name' => $q, 'acceptedAnswer' => array('@type' => 'Answer', 'text' => $a));
                    }
                }
                if ($qa) {
                    $nodes[] = array('@type' => 'FAQPage', '@id' => $url . '#mn-faq', 'mainEntity' => $qa);
                }
            }
        }
    }
    return $nodes;
}

add_filter('wpseo_schema_graph', function ($graph) {
    return array_merge(is_array($graph) ? $graph : array(), mn_shield_schema_nodes());
});

add_action('wp_head', function () {
    if (defined('WPSEO_VERSION')) {
        return;
    }
    $desc = 'מרקט נט (marketnet.co.il) — חנות אונליין לציוד טכני, כלי עבודה, תאורה, חשמל, צבע, אינסטלציה, גינון ואביזרים לבית ולרכב. מוקד: 072-3951709 | office@marketnet.co.il.';
    if (is_singular()) {
        $p = get_post();
        if ($p && !empty($p->post_title)) {
            $desc = wp_strip_all_tags($p->post_title) . ' — ' . $desc;
        }
    }
    echo '<meta name="description" content="' . esc_attr(mb_substr($desc, 0, 158)) . '">' . "\n";
    $payload = array('@context' => 'https://schema.org', '@graph' => mn_shield_schema_nodes());
    echo '<script type="application/ld+json">' . wp_json_encode($payload, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES) . "</script>\n";
}, 20);

// =========================================================================
// 6. SECURE LEAD / B2B QUOTE REST ENDPOINT
// =========================================================================
function mn_shield_client_ip() {
    if (!empty($_SERVER['HTTP_CF_CONNECTING_IP'])) {
        $cf = trim((string) $_SERVER['HTTP_CF_CONNECTING_IP']);
        if (filter_var($cf, FILTER_VALIDATE_IP)) {
            return $cf;
        }
    }
    $rem = isset($_SERVER['REMOTE_ADDR']) ? trim((string) $_SERVER['REMOTE_ADDR']) : '0.0.0.0';
    return filter_var($rem, FILTER_VALIDATE_IP) ? $rem : '0.0.0.0';
}

add_action('rest_api_init', function () {
    register_rest_route('marketnet-sovereign/v1', '/lead', array(
        'methods'             => 'POST',
        'permission_callback' => '__return_true',
        'callback'            => 'mn_shield_handle_lead',
    ));
});

function mn_shield_handle_lead(WP_REST_Request $req) {
    $params = $req->get_json_params();
    if (!is_array($params)) {
        $params = $req->get_body_params();
    }
    if (!empty($params['website'])) {
        return new WP_REST_Response(array('ok' => true), 200);
    }

    $ip = mn_shield_client_ip();
    $ip_hash = hash('sha256', $ip . wp_salt('auth'));
    $rl_key = 'mn_rl_' . substr($ip_hash, 0, 20);
    $hits = (int) get_transient($rl_key);
    if ($hits >= 5) {
        return new WP_REST_Response(array('ok' => false, 'message' => 'חרגתם ממכסת הפניות הזמנית. ניתן לפנות ישירות אל office@marketnet.co.il או 072-3951709.'), 429);
    }

    $name = sanitize_text_field((string) ($params['name'] ?? ''));
    $email = sanitize_email((string) ($params['email'] ?? ''));
    $department = sanitize_text_field((string) ($params['department'] ?? ''));
    $message = sanitize_textarea_field((string) ($params['message'] ?? ''));
    $consent = !empty($params['consent']);
    $source_url = esc_url_raw((string) ($params['source_url'] ?? home_url('/')));

    if (mb_strlen($name) < 2 || !is_email($email) || !$consent) {
        return new WP_REST_Response(array('ok' => false, 'message' => 'נא למלא שם, דוא״ל תקין ולאשר את מדיניות הפרטיות (סעיף 11, תיקון 13).'), 400);
    }

    set_transient($rl_key, $hits + 1, 10 * MINUTE_IN_SECONDS);

    global $wpdb;
    $table = $wpdb->prefix . 'mn_leads';
    $wpdb->insert($table, array(
        'name'       => $name,
        'email'      => $email,
        'department' => $department,
        'message'    => $message,
        'consent'    => 1,
        'source_url' => $source_url,
        'ip_hash'    => $ip_hash,
    ), array('%s', '%s', '%s', '%s', '%d', '%s', '%s'));

    $subject = sprintf('[marketnet.co.il] פנייה חדשה: %s — %s', $department ?: 'כללי', $name);
    $body = "שם: {$name}\nדוא\"ל: {$email}\nמחלקה: {$department}\nמקור: {$source_url}\n\nהודעה:\n{$message}\n";
    @wp_mail(MN_SHIELD_EMAIL, $subject, $body, array('Reply-To: ' . $email));

    return new WP_REST_Response(array('ok' => true, 'message' => 'הפנייה התקבלה ונשמרה במערכת מרקט נט. נחזור אליכם בהקדם.'), 200);
}

// =========================================================================
// 7. CANONICAL PAGES SYNC ("WordPress Wins" SHA-256 Protection)
// =========================================================================
function mn_shield_sync_pages($force = false) {
    $reg_file = MN_SHIELD_DIR . 'canonical_blocks/registry.json';
    if (!file_exists($reg_file)) {
        return array('ok' => false, 'error' => 'registry.json missing');
    }
    $reg = json_decode((string) file_get_contents($reg_file), true);
    if (!is_array($reg)) {
        return array('ok' => false, 'error' => 'invalid registry.json');
    }
    $results = array();
    $home_id = 0;
    foreach ($reg as $item) {
        $slug = (string) ($item['slug'] ?? '');
        $title = (string) ($item['title'] ?? '');
        $file = MN_SHIELD_DIR . 'canonical_blocks/' . ($item['file'] ?? '');
        if (!$slug || !file_exists($file)) {
            continue;
        }
        $content = (string) file_get_contents($file);
        $new_hash = hash('sha256', $content);
        $existing = get_page_by_path($slug, OBJECT, 'page');
        if ($existing) {
            $deployed_hash = (string) get_post_meta($existing->ID, 'mn_deployed_hash', true);
            $cur_hash = hash('sha256', (string) $existing->post_content);
            if (!$force && $deployed_hash && $cur_hash !== $deployed_hash) {
                $results[$slug] = 'SKIP (human edited)';
                if (!empty($item['is_front'])) {
                    $home_id = (int) $existing->ID;
                }
                continue;
            }
            wp_update_post(array(
                'ID'           => $existing->ID,
                'post_title'   => $title,
                'post_content' => wp_slash($content),
                'post_status'  => 'publish',
            ));
            update_post_meta($existing->ID, 'mn_deployed_hash', $new_hash);
            $pid = (int) $existing->ID;
            $results[$slug] = 'UPDATED';
        } else {
            $pid = (int) wp_insert_post(array(
                'post_type'    => 'page',
                'post_name'    => $slug,
                'post_title'   => $title,
                'post_content' => wp_slash($content),
                'post_status'  => 'publish',
            ));
            if ($pid > 0) {
                update_post_meta($pid, 'mn_deployed_hash', $new_hash);
            }
            $results[$slug] = 'CREATED';
        }
        if (!empty($item['is_front']) && $pid > 0) {
            $home_id = $pid;
        }
    }
    if ($home_id > 0) {
        update_option('show_on_front', 'page');
        update_option('page_on_front', $home_id);
    }
    return array('ok' => true, 'pages' => $results, 'front_id' => $home_id);
}

if (defined('WP_CLI') && WP_CLI) {
    WP_CLI::add_command('marketnet sync', function ($args, $assoc_args) {
        $force = !empty($assoc_args['force']);
        $res = mn_shield_sync_pages($force);
        WP_CLI::success(wp_json_encode($res, JSON_UNESCAPED_UNICODE));
    });
}
