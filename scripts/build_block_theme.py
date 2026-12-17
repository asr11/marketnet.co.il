#!/usr/bin/env python3
"""
Builds the 100% WordPress 7.x Clean-Core FSE Block Theme for marketnet.co.il:
  wp-theme/marketnet-2030/  +  dist/marketnet-2030.zip

Architecture:
  - Pure Gutenberg core blocks (0 core/html, 0 core/freeform)
  - 5 dynamic blocks (apiVersion: 3 + InspectorControls):
      mn/a11y, mn/live-status, mn/contact-form, mn/quote-modal, mn/sticky-bar
  - Distinct MarketNet Hardware & Home E-Commerce Palette (WCAG 2.1 AA/AAA >= 5.4:1):
      Slate-Blue #0F2942 + Workshop Amber #B43B08 + Emerald Teal #0F766E
  - Local woff2 Rubik + Heebo fonts with preload (0 external requests)
  - Full optional WooCommerce integration (works standalone or with WooCommerce active)
  - Strict HUB Sovereign Shield compliance (072-3951709 + office@marketnet.co.il ONLY, ח.פ. 516263779)
"""

import json
import os
import shutil
import urllib.parse
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
VER = "1.0.0"
SLUG = "marketnet-2030"
THEME = os.path.join(ROOT, "wp-theme", SLUG)
DIST = os.path.join(ROOT, "dist", f"{SLUG}.zip")
FONTS_SRC = os.path.join(HERE, "fonts")

EMAIL = "office@marketnet.co.il"
PHONE_DISP = "072-3951709"
PHONE_TEL = "+972723951709"


def svg_uri(svg: str) -> str:
    return "data:image/svg+xml," + urllib.parse.quote(svg.strip(), safe="")


LOGO_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 36 36" fill="none">'
    '<rect width="36" height="36" rx="8" fill="#0F2942"/>'
    '<path d="M8 25V11l6.5 8.5L21 11v14" stroke="#FFFFFF" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'
    '<path d="M24.5 14.5h4.5v10.5" stroke="#F97316" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'
    '<circle cx="29" cy="11" r="2" fill="#F97316"/>'
    "</svg>"
)

FAVICON_SVG = LOGO_SVG


def build_css() -> str:
    return f"""/* MarketNet 2030 — Clean-Core FSE Stylesheet (v{VER}) */
:root {{
  --mn-primary: #0F2942;
  --mn-primary-dark: #091B2E;
  --mn-accent: #B43B08;
  --mn-accent-hover: #9A3412;
  --mn-teal: #0F766E;
  --mn-teal-dark: #115E59;
  --mn-surface: #F8FAFC;
  --mn-surface-alt: #F1F5F9;
  --mn-white: #FFFFFF;
  --mn-ink: #0F172A;
  --mn-muted: #475569;
  --mn-border: #CBD5E1;
  --mn-border-soft: #E2E8F0;
  --mn-radius: 10px;
  --mn-radius-sm: 6px;
  --mn-shadow: 0 2px 10px rgba(15, 41, 66, 0.06);
  --mn-shadow-lg: 0 12px 32px rgba(15, 41, 66, 0.14);
  --mn-max: 1180px;
}}

@font-face {{
  font-family: 'Heebo';
  src: url('../fonts/heebo-hebrew.woff2') format('woff2');
  font-weight: 400 700;
  font-style: normal;
  font-display: swap;
}}
@font-face {{
  font-family: 'Heebo';
  src: url('../fonts/heebo-latin.woff2') format('woff2');
  font-weight: 400 700;
  font-style: normal;
  font-display: swap;
}}
@font-face {{
  font-family: 'Rubik';
  src: url('../fonts/rubik-hebrew.woff2') format('woff2');
  font-weight: 500 800;
  font-style: normal;
  font-display: swap;
}}
@font-face {{
  font-family: 'Rubik';
  src: url('../fonts/rubik-latin.woff2') format('woff2');
  font-weight: 500 800;
  font-style: normal;
  font-display: swap;
}}

*, *::before, *::after {{ box-sizing: border-box; }}
html {{ direction: rtl; scroll-behavior: smooth; overflow-x: clip; }}
body {{
  margin: 0;
  font-family: 'Heebo', system-ui, -apple-system, sans-serif;
  font-size: 16px;
  line-height: 1.65;
  color: var(--mn-ink);
  background: var(--mn-surface);
  overflow-x: clip;
}}

/* Accessibility modes (IS-5568 AA) */
html.mn-a11y-lg {{ font-size: 118%; }}
html.mn-a11y-font body, html.mn-a11y-font h1, html.mn-a11y-font h2, html.mn-a11y-font h3 {{ font-family: Arial, Helvetica, sans-serif !important; }}
html.mn-a11y-links a {{ text-decoration: underline !important; text-underline-offset: 3px; }}
html.mn-a11y-hc body {{ background: #000 !important; color: #FFF !important; }}
html.mn-a11y-hc .mn-card, html.mn-a11y-hc .mn-hero, html.mn-a11y-hc .mn-section, html.mn-a11y-hc .mn-header, html.mn-a11y-hc .mn-footer {{
  background: #000 !important; color: #FFF !important; border-color: #FFD700 !important;
}}
html.mn-a11y-hc a {{ color: #FFD700 !important; }}
html.mn-a11y-nomotion *, html.mn-a11y-nomotion *::before, html.mn-a11y-nomotion *::after {{
  animation: none !important; transition: none !important; scroll-behavior: auto !important;
}}

.mn-skip {{
  position: absolute; top: -100px; right: 16px; z-index: 9999;
  background: var(--mn-primary); color: #FFF; padding: 12px 18px;
  border-radius: var(--mn-radius-sm); font-weight: 700; text-decoration: none;
}}
.mn-skip:focus {{ top: 12px; outline: 3px solid #F97316; outline-offset: 2px; }}

:focus-visible {{ outline: 3px solid var(--mn-accent); outline-offset: 2px; }}

h1, h2, h3, h4 {{
  font-family: 'Rubik', 'Heebo', system-ui, sans-serif;
  color: var(--mn-primary);
  line-height: 1.25;
  margin-top: 0;
}}
h1 {{ font-size: clamp(1.85rem, 3.6vw, 2.75rem); font-weight: 800; margin-bottom: 0.75rem; }}
h2 {{ font-size: clamp(1.4rem, 2.5vw, 1.95rem); font-weight: 700; margin-bottom: 0.75rem; }}
h3 {{ font-size: 1.2rem; font-weight: 700; margin-bottom: 0.5rem; }}
p {{ margin: 0 0 1rem; max-width: 72ch; }}
a {{ color: var(--mn-primary); text-underline-offset: 3px; }}
a:hover {{ color: var(--mn-accent); }}

/* Layout shell */
.wp-site-blocks {{ padding: 0 !important; }}
.mn-wrap {{ width: 100%; max-width: var(--mn-max); margin-inline: auto; padding-inline: clamp(16px, 3vw, 28px); }}

/* Header */
.mn-header {{
  position: sticky; top: 0; z-index: 900;
  background: var(--mn-white);
  border-bottom: 1px solid var(--mn-border-soft);
  box-shadow: 0 1px 6px rgba(15, 41, 66, 0.05);
}}
.mn-header-inner {{
  max-width: var(--mn-max); margin-inline: auto;
  padding: 10px clamp(16px, 3vw, 28px);
  display: flex; align-items: center; justify-content: space-between; gap: 14px; flex-wrap: wrap;
}}
.mn-brand {{
  display: inline-flex; align-items: center; gap: 10px;
  text-decoration: none; color: var(--mn-primary); font-family: 'Rubik', sans-serif;
  font-weight: 800; font-size: 1.25rem; min-height: 44px;
}}
.mn-brand-mark {{
  width: 36px; height: 36px; flex: 0 0 36px; display: inline-block;
  background: url("{svg_uri(LOGO_SVG)}") center/contain no-repeat;
}}
.mn-brand-sub {{ display: block; font-size: 0.74rem; font-weight: 500; color: var(--mn-muted); font-family: 'Heebo', sans-serif; line-height: 1.1; }}
.mn-nav {{ flex: 1 1 auto; display: flex; justify-content: center; }}
.mn-nav .wp-block-navigation__container {{ gap: 6px 14px; flex-wrap: wrap; justify-content: center; }}
.mn-nav .wp-block-navigation-item__content {{
  padding: 10px 10px; min-height: 44px; display: inline-flex; align-items: center;
  font-weight: 600; font-size: 0.95rem; color: var(--mn-ink); text-decoration: none; border-radius: 6px;
}}
.mn-nav .wp-block-navigation-item__content:hover {{ background: var(--mn-surface-alt); color: var(--mn-accent); }}
.mn-header-actions {{ display: inline-flex; align-items: center; gap: 8px; flex-wrap: wrap; }}

/* Unified Button System (48px height, 6px radius, >=5.4:1 contrast) */
.wp-block-button__link, .mn-btn {{
  display: inline-flex; align-items: center; justify-content: center; gap: 8px;
  min-height: 48px; padding: 11px 20px;
  border-radius: var(--mn-radius-sm);
  font-family: 'Heebo', sans-serif; font-weight: 700; font-size: 1rem; line-height: 1.2;
  text-decoration: none; cursor: pointer; border: 2px solid transparent;
  transition: background-color 0.15s ease, color 0.15s ease, border-color 0.15s ease;
}}
.is-style-primary .wp-block-button__link, .wp-block-button:not([class*="is-style-"]) .wp-block-button__link, .mn-btn-primary {{
  background: var(--mn-accent); color: #FFFFFF; border-color: var(--mn-accent);
}}
.is-style-primary .wp-block-button__link:hover, .wp-block-button:not([class*="is-style-"]) .wp-block-button__link:hover, .mn-btn-primary:hover {{
  background: var(--mn-accent-hover); border-color: var(--mn-accent-hover); color: #FFFFFF;
}}
.is-style-secondary .wp-block-button__link, .mn-btn-secondary {{
  background: var(--mn-primary); color: #FFFFFF; border-color: var(--mn-primary);
}}
.is-style-secondary .wp-block-button__link:hover, .mn-btn-secondary:hover {{
  background: var(--mn-primary-dark); border-color: var(--mn-primary-dark); color: #FFFFFF;
}}
.is-style-teal .wp-block-button__link, .mn-btn-teal {{
  background: var(--mn-teal); color: #FFFFFF; border-color: var(--mn-teal);
}}
.is-style-teal .wp-block-button__link:hover, .mn-btn-teal:hover {{
  background: var(--mn-teal-dark); border-color: var(--mn-teal-dark); color: #FFFFFF;
}}
.is-style-outline .wp-block-button__link, .mn-btn-outline {{
  background: var(--mn-white); color: var(--mn-primary); border-color: var(--mn-primary);
}}
.is-style-outline .wp-block-button__link:hover, .mn-btn-outline:hover {{
  background: var(--mn-surface-alt); color: var(--mn-accent); border-color: var(--mn-accent);
}}
.mn-header-cta {{ min-height: 44px; padding: 9px 14px; font-size: 0.92rem; }}

/* Hero */
.mn-hero {{
  background: linear-gradient(135deg, #0F2942 0%, #163A5F 100%);
  color: #FFFFFF;
  padding: clamp(32px, 5vw, 60px) 0;
  border-bottom: 4px solid #F97316;
}}
.mn-hero h1, .mn-hero h2, .mn-hero p, .mn-hero li {{ color: #FFFFFF; }}
.mn-hero .mn-kicker {{
  display: inline-block; background: rgba(255,255,255,0.14); color: #FED7AA;
  padding: 5px 12px; border-radius: 999px; font-size: 0.88rem; font-weight: 700; margin-bottom: 12px;
}}
.mn-hero .mn-lead {{ font-size: 1.12rem; color: #E2E8F0; max-width: 64ch; margin-bottom: 1.25rem; }}
.mn-hero .is-style-outline .wp-block-button__link {{
  background: rgba(255,255,255,0.08); color: #FFFFFF; border-color: #FFFFFF;
}}
.mn-hero .is-style-outline .wp-block-button__link:hover {{ background: #FFFFFF; color: var(--mn-primary); }}

/* Sections & Cards */
.mn-section {{ padding: clamp(28px, 4.5vw, 52px) 0; }}
.mn-section-alt {{ background: var(--mn-surface-alt); border-block: 1px solid var(--mn-border-soft); }}
.mn-section-white {{ background: var(--mn-white); }}

.mn-capsule {{
  background: var(--mn-white);
  border-right: 5px solid var(--mn-teal);
  border-top: 1px solid var(--mn-border-soft);
  border-bottom: 1px solid var(--mn-border-soft);
  border-left: 1px solid var(--mn-border-soft);
  border-radius: var(--mn-radius);
  padding: 18px 22px;
  box-shadow: var(--mn-shadow);
  margin-bottom: 24px;
}}
.mn-capsule p:last-child {{ margin-bottom: 0; }}

.mn-grid-3 {{
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(270px, 1fr));
  gap: 18px;
}}
.mn-grid-2 {{
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 20px;
}}
.mn-card {{
  background: var(--mn-white);
  border: 1px solid var(--mn-border-soft);
  border-radius: var(--mn-radius);
  padding: 22px;
  box-shadow: var(--mn-shadow);
  display: flex; flex-direction: column; gap: 10px;
}}
.mn-card-accent {{ border-top: 4px solid var(--mn-accent); }}
.mn-card-teal {{ border-top: 4px solid var(--mn-teal); }}
.mn-card p {{ color: var(--mn-muted); font-size: 0.96rem; margin-bottom: 0.4rem; }}
.mn-card .wp-block-buttons {{ margin-top: auto; padding-top: 8px; }}

/* Tables (core/table) */
.wp-block-table {{ overflow-x: auto; margin: 16px 0 24px; }}
.wp-block-table table {{
  width: 100%; border-collapse: collapse; background: var(--mn-white);
  border: 1px solid var(--mn-border-soft); border-radius: var(--mn-radius);
  font-size: 0.95rem;
}}
.wp-block-table th {{
  background: var(--mn-primary); color: #FFFFFF; text-align: right;
  padding: 12px 14px; font-weight: 700;
}}
.wp-block-table td {{
  padding: 12px 14px; border-top: 1px solid var(--mn-border-soft); vertical-align: top;
}}
.wp-block-table tr:nth-child(even) td {{ background: var(--mn-surface); }}

/* FAQ (core/details.mn-faq-item) */
details.mn-faq-item {{
  background: var(--mn-white); border: 1px solid var(--mn-border-soft);
  border-radius: var(--mn-radius); padding: 14px 18px; margin-bottom: 12px;
  box-shadow: var(--mn-shadow);
}}
details.mn-faq-item > summary {{
  cursor: pointer; font-weight: 700; color: var(--mn-primary);
  font-family: 'Rubik', sans-serif; min-height: 44px;
  display: flex; align-items: center; list-style: none;
}}
details.mn-faq-item > summary::-webkit-details-marker {{ display: none; }}
details.mn-faq-item > summary::before {{
  content: '+'; display: inline-flex; align-items: center; justify-content: center;
  width: 26px; height: 26px; border-radius: 50%; margin-left: 12px; flex: 0 0 26px;
  background: var(--mn-surface-alt); color: var(--mn-accent); font-weight: 800;
}}
details.mn-faq-item[open] > summary::before {{ content: '−'; background: var(--mn-accent); color: #FFF; }}
details.mn-faq-item p {{ margin-top: 10px; margin-bottom: 0; color: var(--mn-ink); }}

/* Live status bar */
.mn-live-status {{
  display: inline-flex; align-items: center; gap: 10px;
  background: rgba(255,255,255,0.12); border: 1px solid rgba(255,255,255,0.28);
  color: #FFFFFF; padding: 8px 14px; border-radius: 999px; font-size: 0.9rem; font-weight: 600;
  margin-bottom: 16px;
}}
.mn-section .mn-live-status {{ background: var(--mn-surface-alt); border-color: var(--mn-border); color: var(--mn-primary); }}
.mn-live-dot {{ width: 10px; height: 10px; border-radius: 50%; background: #22C55E; flex: 0 0 10px; }}
.mn-live-status.is-closed .mn-live-dot {{ background: #F59E0B; }}

/* A11y native widget */
.mn-a11y {{ position: relative; }}
.mn-a11y-btn {{
  display: inline-flex; align-items: center; gap: 6px;
  min-height: 44px; padding: 8px 12px; border-radius: 6px;
  background: var(--mn-surface-alt); color: var(--mn-primary);
  border: 1px solid var(--mn-border); font-weight: 700; font-size: 0.88rem; cursor: pointer;
}}
.mn-a11y-btn:hover {{ background: var(--mn-primary); color: #FFF; }}
.mn-a11y-panel {{
  position: absolute; top: calc(100% + 8px); left: 0; z-index: 1000;
  width: 280px; background: var(--mn-white); color: var(--mn-ink);
  border: 2px solid var(--mn-primary); border-radius: var(--mn-radius);
  box-shadow: var(--mn-shadow-lg); padding: 14px;
}}
.mn-a11y-head {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px; }}
.mn-a11y-close {{
  min-width: 44px; min-height: 44px; border: 1px solid var(--mn-border); border-radius: 6px;
  background: var(--mn-surface-alt); color: var(--mn-ink); font-size: 1.25rem; cursor: pointer;
}}
.mn-a11y-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }}
.mn-a11y-opt {{
  min-height: 44px; padding: 8px; border: 1px solid var(--mn-border); border-radius: 6px;
  background: var(--mn-surface); color: var(--mn-ink); font-size: 0.86rem; font-weight: 600; cursor: pointer;
}}
.mn-a11y-opt[aria-pressed="true"] {{ background: var(--mn-primary); color: #FFF; border-color: var(--mn-primary); }}

/* Contact form & Quote modal */
.mn-form {{
  background: var(--mn-white); border: 1px solid var(--mn-border-soft);
  border-radius: var(--mn-radius); padding: 24px; box-shadow: var(--mn-shadow);
  display: flex; flex-direction: column; gap: 14px; max-width: 680px;
}}
.mn-field {{ display: flex; flex-direction: column; gap: 6px; }}
.mn-field label {{ font-weight: 700; color: var(--mn-primary); font-size: 0.94rem; }}
.mn-field input, .mn-field select, .mn-field textarea {{
  min-height: 46px; padding: 10px 12px; border: 1px solid var(--mn-border);
  border-radius: 6px; font-family: inherit; font-size: 1rem; color: var(--mn-ink); background: #FFF;
}}
.mn-field textarea {{ min-height: 110px; resize: vertical; }}
.mn-hp {{ position: absolute; width: 1px; height: 1px; padding: 0; margin: -1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; border: 0; }}
.mn-consent {{ display: flex; align-items: flex-start; gap: 10px; font-size: 0.9rem; color: var(--mn-muted); }}
.mn-consent input {{ width: 22px; height: 22px; margin-top: 2px; flex: 0 0 22px; }}
.mn-form-status {{ font-weight: 700; min-height: 24px; }}
.mn-form-status.is-ok {{ color: var(--mn-teal); }}
.mn-form-status.is-err {{ color: #B91C1C; }}

dialog.mn-dialog {{
  width: min(560px, calc(100vw - 24px)); border: 2px solid var(--mn-primary);
  border-radius: var(--mn-radius); padding: 0; box-shadow: var(--mn-shadow-lg);
  color: var(--mn-ink);
}}
dialog.mn-dialog::backdrop {{ background: rgba(9, 27, 46, 0.65); }}
dialog.mn-dialog a {{ color: var(--mn-primary); text-decoration: underline; }}
.mn-dialog-head {{
  display: flex; align-items: center; justify-content: space-between;
  background: var(--mn-primary); color: #FFF; padding: 14px 18px;
}}
.mn-dialog-head h2 {{ color: #FFF; font-size: 1.2rem; margin: 0; }}
.mn-dialog-close {{
  min-width: 44px; min-height: 44px; background: rgba(255,255,255,0.16); color: #FFF;
  border: 1px solid rgba(255,255,255,0.4); border-radius: 6px; font-size: 1.3rem; cursor: pointer;
}}
.mn-dialog-body {{ padding: 18px; }}

/* Footer */
.mn-footer {{
  background: var(--mn-primary-dark); color: #E2E8F0;
  padding: 40px 0 28px; margin-top: 40px; border-top: 4px solid var(--mn-accent);
}}
.mn-footer h2, .mn-footer h3, .mn-footer strong {{ color: #FFFFFF; }}
.mn-footer-grid a, .mn-footer-legal a {{ color: #FED7AA; text-decoration: none; display: inline-flex; align-items: center; min-height: 44px; }}
.mn-footer-grid a:hover, .mn-footer-legal a:hover {{ color: #FFFFFF; text-decoration: underline; }}
.mn-footer-grid {{
  display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 24px;
  padding-bottom: 24px; border-bottom: 1px solid rgba(255,255,255,0.15);
}}
.mn-footer-list {{ list-style: none; padding: 0; margin: 0; }}
.mn-footer-legal {{ padding-top: 18px; font-size: 0.88rem; color: #CBD5E1; }}
.mn-footer-legal p {{ max-width: none; margin-bottom: 0.5rem; }}

/* Mobile Sticky Bar */
.mn-sticky-bar {{
  display: none; position: fixed; bottom: 0; right: 0; left: 0; z-index: 950;
  background: var(--mn-primary-dark); border-top: 2px solid var(--mn-accent);
  padding: 8px 10px; gap: 8px;
}}
.mn-sticky-bar a, .mn-sticky-bar button {{
  flex: 1 1 0; min-height: 46px; border-radius: 6px; font-weight: 700; font-size: 0.9rem;
  display: inline-flex; align-items: center; justify-content: center; text-decoration: none;
  border: none; cursor: pointer; font-family: inherit;
}}
.mn-sticky-cat {{ background: var(--mn-white); color: var(--mn-primary); }}
.mn-sticky-call {{ background: var(--mn-teal); color: #FFFFFF; }}
.mn-sticky-quote {{ background: var(--mn-accent); color: #FFFFFF; }}

@media (max-width: 780px) {{
  .mn-sticky-bar {{ display: flex; }}
  body {{ padding-bottom: 70px; }}
  .mn-a11y-panel {{ left: auto; right: 0; }}
}}

/* WooCommerce Optional Clean Integration */
.woocommerce ul.products li.product {{
  background: var(--mn-white); border: 1px solid var(--mn-border-soft);
  border-radius: var(--mn-radius); padding: 16px; box-shadow: var(--mn-shadow);
}}
.woocommerce a.button, .woocommerce button.button, .woocommerce input.button {{
  background: var(--mn-accent) !important; color: #FFFFFF !important;
  min-height: 46px; border-radius: 6px !important; font-weight: 700 !important;
}}
.woocommerce a.button:hover, .woocommerce button.button:hover {{
  background: var(--mn-accent-hover) !important;
}}

/* Editor helper */
.mn-editor-box {{
  border: 2px dashed #0F2942; background: #F1F5F9; color: #0F2942;
  padding: 14px 18px; border-radius: 8px; font-weight: 700;
}}
"""


MARKETNET_JS = r"""(function(){
  'use strict';

  // 1. Live Business Status (Asia/Jerusalem: Sun-Thu 09:00-17:00)
  function updateLiveStatus(){
    var els = document.querySelectorAll('.mn-live-status');
    if(!els.length) return;
    var isOpen = false;
    try {
      var now = new Date();
      var parts = new Intl.DateTimeFormat('en-US', {
        timeZone: 'Asia/Jerusalem', weekday: 'short', hour: '2-digit', hour12: false
      }).formatToParts(now);
      var wd = '', hr = 0;
      parts.forEach(function(p){
        if(p.type === 'weekday') wd = p.value;
        if(p.type === 'hour') hr = parseInt(p.value, 10);
      });
      var workDays = { Sun:1, Mon:1, Tue:1, Wed:1, Thu:1 };
      isOpen = !!workDays[wd] && hr >= 9 && hr < 17;
    } catch(e) { isOpen = false; }
    els.forEach(function(el){
      var txt = el.querySelector('.mn-live-text');
      if(!txt) return;
      el.classList.toggle('is-closed', !isOpen);
      txt.textContent = isOpen ? el.getAttribute('data-open') : el.getAttribute('data-closed');
    });
  }

  // 2. Native IS-5568 Accessibility Panel
  function initA11y(){
    var root = document.documentElement;
    var key = 'mn_a11y_v1';
    var state = {};
    try { state = JSON.parse(localStorage.getItem(key) || '{}'); } catch(e) { state = {}; }
    function apply(){
      ['lg','hc','links','font','nomotion'].forEach(function(k){
        root.classList.toggle('mn-a11y-' + k, !!state[k]);
        document.querySelectorAll('.mn-a11y-opt[data-a11y="' + k + '"]').forEach(function(b){
          b.setAttribute('aria-pressed', state[k] ? 'true' : 'false');
        });
      });
      try { localStorage.setItem(key, JSON.stringify(state)); } catch(e){}
    }
    apply();

    document.querySelectorAll('.mn-a11y').forEach(function(wrap){
      var btn = wrap.querySelector('.mn-a11y-btn');
      var panel = wrap.querySelector('.mn-a11y-panel');
      var close = wrap.querySelector('.mn-a11y-close');
      if(!btn || !panel) return;
      function setOpen(open){
        panel.hidden = !open;
        btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      }
      btn.addEventListener('click', function(){ setOpen(panel.hidden); });
      if(close) close.addEventListener('click', function(){ setOpen(false); btn.focus(); });
      panel.querySelectorAll('.mn-a11y-opt').forEach(function(opt){
        opt.addEventListener('click', function(){
          var k = opt.getAttribute('data-a11y');
          if(k === 'reset'){ state = {}; } else { state[k] = !state[k]; }
          apply();
        });
      });
      document.addEventListener('keydown', function(ev){
        if(ev.key === 'Escape' && !panel.hidden){ setOpen(false); btn.focus(); }
      });
    });
  }

  // 3. Quote / Bulk Order Modal (<dialog>)
  function initModal(){
    var dlg = document.getElementById('mn-quote-dialog');
    if(!dlg) return;
    var deptSelect = dlg.querySelector('select[name="department"]');
    function openModal(dept){
      if(dept && deptSelect){
        Array.prototype.forEach.call(deptSelect.options, function(o){
          if(o.value === dept || o.text === dept) deptSelect.value = o.value;
        });
      }
      if(typeof dlg.showModal === 'function'){ dlg.showModal(); } else { dlg.setAttribute('open',''); }
    }
    document.addEventListener('click', function(ev){
      var trg = ev.target.closest('.mn-open-quote, [data-mn-quote], a[href="#quote"]');
      if(trg){
        ev.preventDefault();
        openModal(trg.getAttribute('data-mn-quote') || '');
      }
    });
    var closeBtn = dlg.querySelector('.mn-dialog-close');
    if(closeBtn){
      closeBtn.addEventListener('click', function(){
        if(typeof dlg.close === 'function'){ dlg.close(); } else { dlg.removeAttribute('open'); }
      });
    }
  }

  // 4. Secure REST Lead Forms (Amendment 13 compliant)
  function initForms(){
    document.querySelectorAll('form.mn-lead-form').forEach(function(form){
      form.addEventListener('submit', function(ev){
        ev.preventDefault();
        var status = form.querySelector('.mn-form-status');
        var btn = form.querySelector('button[type="submit"]');
        var endpoint = form.getAttribute('data-endpoint') || '/wp-json/marketnet-sovereign/v1/lead';
        var fd = new FormData(form);
        var payload = {
          name: (fd.get('name') || '').toString().trim(),
          email: (fd.get('email') || '').toString().trim(),
          department: (fd.get('department') || '').toString().trim(),
          message: (fd.get('message') || '').toString().trim(),
          consent: !!fd.get('consent'),
          website: (fd.get('website') || '').toString(),
          source_url: window.location.href
        };
        if(status){ status.className = 'mn-form-status'; status.textContent = 'שולח פנייה...'; }
        if(btn) btn.disabled = true;
        fetch(endpoint, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(payload)
        }).then(function(r){ return r.json().then(function(j){ return { ok: r.ok, body: j }; }); })
        .then(function(res){
          if(res.ok && res.body && res.body.ok){
            if(status){ status.className = 'mn-form-status is-ok'; status.textContent = res.body.message || 'הפנייה התקבלה בהצלחה. נחזור אליכם בהקדם.'; }
            form.reset();
          } else {
            if(status){ status.className = 'mn-form-status is-err'; status.textContent = (res.body && res.body.message) || 'אירעה שגיאה. ניתן לפנות ישירות אל office@marketnet.co.il או 072-3951709.'; }
          }
        }).catch(function(){
          if(status){ status.className = 'mn-form-status is-err'; status.textContent = 'תקלת תקשורת. ניתן לפנות ישירות אל office@marketnet.co.il או 072-3951709.'; }
        }).finally(function(){
          if(btn) btn.disabled = false;
        });
      });
    });
  }

  document.addEventListener('DOMContentLoaded', function(){
    updateLiveStatus();
    initA11y();
    initModal();
    initForms();
  });
})();
"""


def build_theme_json() -> dict:
    return {
        "$schema": "https://schemas.wp.org/trunk/theme.json",
        "version": 3,
        "settings": {
            "appearanceTools": True,
            "layout": {"contentSize": "1180px", "wideSize": "1280px"},
            "color": {
                "palette": [
                    {"slug": "primary", "color": "#0F2942", "name": "כחול תעשייתי (Primary)"},
                    {"slug": "primary-dark", "color": "#091B2E", "name": "כחול עמוק"},
                    {"slug": "accent", "color": "#B43B08", "name": "כתום סדנה (Accent)"},
                    {"slug": "teal", "color": "#0F766E", "name": "טורקיז אמון (Teal)"},
                    {"slug": "surface", "color": "#F8FAFC", "name": "רקע בהיר"},
                    {"slug": "surface-alt", "color": "#F1F5F9", "name": "רקע משני"},
                    {"slug": "ink", "color": "#0F172A", "name": "טקסט ראשי"},
                    {"slug": "muted", "color": "#475569", "name": "טקסט משני"},
                    {"slug": "white", "color": "#FFFFFF", "name": "לבן"},
                ]
            },
            "typography": {
                "fontFamilies": [
                    {"fontFamily": "'Heebo', system-ui, sans-serif", "name": "Heebo", "slug": "heebo"},
                    {"fontFamily": "'Rubik', 'Heebo', system-ui, sans-serif", "name": "Rubik", "slug": "rubik"},
                ]
            },
        },
        "styles": {
            "color": {"background": "#F8FAFC", "text": "#0F172A"},
            "typography": {"fontFamily": "var(--wp--preset--font-family--heebo)", "fontSize": "16px", "lineHeight": "1.65"},
        },
        "templateParts": [
            {"name": "header", "title": "כותרת עליונה — מרקט נט", "area": "header"},
            {"name": "footer", "title": "כותרת תחתונה — מרקט נט", "area": "footer"},
        ],
    }


def nav_link(label: str, url: str) -> str:
    attrs = json.dumps({"label": label, "url": url, "kind": "custom"}, ensure_ascii=False)
    return f'<!-- wp:navigation-link {attrs} /-->'


def header_part() -> str:
    links = "\n".join([
        nav_link("קטלוג מחלקות", "/catalog/"),
        nav_link("כלי עבודה", "/tools-hardware/"),
        nav_link("תאורה וחשמל", "/lighting-electrical/"),
        nav_link("צבע ותחזוקה", "/paint-maintenance/"),
        nav_link("אינסטלציה ובית", "/plumbing-home/"),
        nav_link("גינה ורכב", "/garden-camping-auto/"),
        nav_link("רכש לעסקים B2B", "/b2b-wholesale/"),
        nav_link("צור קשר", "/contact/"),
    ])
    return f"""<!-- wp:group {{"className":"mn-header","layout":{{"type":"default"}}}} -->
<div class="wp-block-group mn-header">
<!-- wp:group {{"className":"mn-header-inner","layout":{{"type":"default"}}}} -->
<div class="wp-block-group mn-header-inner">
<!-- wp:paragraph {{"className":"mn-brand-wrap"}} -->
<p class="mn-brand-wrap"><a class="mn-brand" href="/"><span class="mn-brand-mark" aria-hidden="true"></span><span>מרקט נט<span class="mn-brand-sub">ציוד טכני, כלי עבודה והכל לבית</span></span></a></p>
<!-- /wp:paragraph -->
<!-- wp:navigation {{"overlayMenu":"mobile","className":"mn-nav","ariaLabel":"תפריט ראשי"}} -->
{links}
<!-- /wp:navigation -->
<!-- wp:group {{"className":"mn-header-actions","layout":{{"type":"default"}}}} -->
<div class="wp-block-group mn-header-actions">
<!-- wp:mn/a11y /-->
<!-- wp:buttons -->
<div class="wp-block-buttons"><!-- wp:button {{"className":"is-style-teal"}} -->
<div class="wp-block-button is-style-teal"><a class="wp-block-button__link wp-element-button mn-header-cta" href="tel:{PHONE_TEL}">חיוג: {PHONE_DISP}</a></div>
<!-- /wp:button --></div>
<!-- /wp:buttons -->
</div>
<!-- /wp:group -->
</div>
<!-- /wp:group -->
</div>
<!-- /wp:group -->"""


def footer_part() -> str:
    return f"""<!-- wp:group {{"className":"mn-footer","layout":{{"type":"default"}}}} -->
<div class="wp-block-group mn-footer">
<!-- wp:group {{"className":"mn-wrap","layout":{{"type":"default"}}}} -->
<div class="wp-block-group mn-wrap">
<!-- wp:group {{"className":"mn-footer-grid","layout":{{"type":"default"}}}} -->
<div class="wp-block-group mn-footer-grid">
<!-- wp:group {{"layout":{{"type":"default"}}}} -->
<div class="wp-block-group">
<!-- wp:heading {{"level":2}} -->
<h2 class="wp-block-heading">מרקט נט — MarketNet</h2>
<!-- /wp:heading -->
<!-- wp:paragraph -->
<p>חנות אונליין לציוד טכני, כלי עבודה, תאורה, חשמל, צבע, אינסטלציה, גינון ואביזרים לבית ולרכב — ללקוחות פרטיים, קבלנים ועסקים.</p>
<!-- /wp:paragraph -->
</div>
<!-- /wp:group -->
<!-- wp:group {{"layout":{{"type":"default"}}}} -->
<div class="wp-block-group">
<!-- wp:heading {{"level":3}} -->
<h3 class="wp-block-heading">מחלקות מרכזיות</h3>
<!-- /wp:heading -->
<!-- wp:list {{"className":"mn-footer-list"}} -->
<ul class="wp-block-list mn-footer-list"><!-- wp:list-item --><li><a href="/catalog/">קטלוג המחלקות המלא</a></li><!-- /wp:list-item --><!-- wp:list-item --><li><a href="/tools-hardware/">כלי עבודה וציוד טכני</a></li><!-- /wp:list-item --><!-- wp:list-item --><li><a href="/lighting-electrical/">תאורה ומוצרי חשמל</a></li><!-- /wp:list-item --><!-- wp:list-item --><li><a href="/paint-maintenance/">צבע, דבקים ותחזוקה</a></li><!-- /wp:list-item --><!-- wp:list-item --><li><a href="/plumbing-home/">אינסטלציה, אמבטיה ומטבח</a></li><!-- /wp:list-item --><!-- wp:list-item --><li><a href="/garden-camping-auto/">גינון, קמפינג ואביזרים לרכב</a></li><!-- /wp:list-item --></ul>
<!-- /wp:list -->
</div>
<!-- /wp:group -->
<!-- wp:group {{"layout":{{"type":"default"}}}} -->
<div class="wp-block-group">
<!-- wp:heading {{"level":3}} -->
<h3 class="wp-block-heading">שירות ומידע משפטי</h3>
<!-- /wp:heading -->
<!-- wp:list {{"className":"mn-footer-list"}} -->
<ul class="wp-block-list mn-footer-list"><!-- wp:list-item --><li><a href="/b2b-wholesale/">רכש לעסקים וטמבוריות (B2B)</a></li><!-- /wp:list-item --><!-- wp:list-item --><li><a href="/shipping-returns/">משלוחים, החזרות וביטול עסקה</a></li><!-- /wp:list-item --><!-- wp:list-item --><li><a href="/about/">אודות מרקט נט</a></li><!-- /wp:list-item --><!-- wp:list-item --><li><a href="/privacy-policy/">מדיניות פרטיות (תיקון 13)</a></li><!-- /wp:list-item --><!-- wp:list-item --><li><a href="/terms-and-conditions/">תקנון האתר ותנאי שימוש</a></li><!-- /wp:list-item --><!-- wp:list-item --><li><a href="/accessibility/">הצהרת נגישות (ת״י 5568)</a></li><!-- /wp:list-item --></ul>
<!-- /wp:list -->
</div>
<!-- /wp:group -->
<!-- wp:group {{"layout":{{"type":"default"}}}} -->
<div class="wp-block-group">
<!-- wp:heading {{"level":3}} -->
<h3 class="wp-block-heading">יצירת קשר ומוקד הזמנות</h3>
<!-- /wp:heading -->
<!-- wp:list {{"className":"mn-footer-list"}} -->
<ul class="wp-block-list mn-footer-list"><!-- wp:list-item --><li><a href="tel:{PHONE_TEL}">טלפון מוקד: {PHONE_DISP}</a></li><!-- /wp:list-item --><!-- wp:list-item --><li><a href="mailto:{EMAIL}">דוא״ל: {EMAIL}</a></li><!-- /wp:list-item --><!-- wp:list-item --><li><a href="/contact/">טופס יצירת קשר ודיווח על טעות</a></li><!-- /wp:list-item --></ul>
<!-- /wp:list -->
</div>
<!-- /wp:group -->
</div>
<!-- /wp:group -->
<!-- wp:group {{"className":"mn-footer-legal","layout":{{"type":"default"}}}} -->
<div class="wp-block-group mn-footer-legal">
<!-- wp:paragraph -->
<p><strong>האב מערכות מתקדמות בע״מ (ח.פ. 516263779)</strong> — מפעיל המרחב הדיגיטלי והתשתית הטכנולוגית של marketnet.co.il · דוא״ל: {EMAIL} · טלפון: {PHONE_DISP}.</p>
<!-- /wp:paragraph -->
<!-- wp:paragraph -->
<p>המידע, המפרטים, תיאורי הקטגוריות ו/או התכנים המוצגים באתר נועדו למידע כללי ולהמחשה בלבד ואינם מהווים ייעוץ מקצועי, הנדסי ו/או משפטי מחייב. זמינות המלאי, תנאי האספקה ו/או המחיר הסופי נקבעים במועד אישור ההזמנה ו/או הצעת המחיר בכתב בלבד. ט.ל.ח.</p>
<!-- /wp:paragraph -->
</div>
<!-- /wp:group -->
</div>
<!-- /wp:group -->
<!-- wp:mn/quote-modal /-->
<!-- wp:mn/sticky-bar /-->
</div>
<!-- /wp:group -->"""


def shell_template(main_inner: str) -> str:
    return (
        '<!-- wp:template-part {"slug":"header","area":"header"} /-->\n'
        '<!-- wp:group {"tagName":"main","layout":{"type":"default"}} -->\n'
        '<main id="mn-main" class="wp-block-group">\n'
        f"{main_inner}\n"
        "</main>\n"
        "<!-- /wp:group -->\n"
        '<!-- wp:template-part {"slug":"footer","area":"footer"} /-->'
    )


TEMPLATES = {
    "front-page.html": shell_template('<!-- wp:post-content {"layout":{"type":"default"}} /-->'),
    "page.html": shell_template('<!-- wp:post-content {"layout":{"type":"default"}} /-->'),
    "single.html": shell_template(
        '<!-- wp:group {"className":"mn-section","layout":{"type":"default"}} -->\n'
        '<div class="wp-block-group mn-section"><div class="mn-wrap">\n'
        '<!-- wp:post-title {"level":1} /-->\n'
        '<!-- wp:post-content {"layout":{"type":"default"}} /-->\n'
        "</div></div>\n<!-- /wp:group -->"
    ),
    "archive.html": shell_template(
        '<!-- wp:group {"className":"mn-section","layout":{"type":"default"}} -->\n'
        '<div class="wp-block-group mn-section"><div class="mn-wrap">\n'
        '<!-- wp:query-title {"type":"archive","level":1} /-->\n'
        '<!-- wp:query {"queryId":1,"query":{"perPage":12,"postType":"post"}} -->\n'
        '<div class="wp-block-query"><!-- wp:post-template --><!-- wp:post-title {"isLink":true} /--><!-- wp:post-excerpt /--><!-- /wp:post-template --></div>\n'
        "<!-- /wp:query -->\n"
        "</div></div>\n<!-- /wp:group -->"
    ),
    "search.html": shell_template(
        '<!-- wp:group {"className":"mn-section","layout":{"type":"default"}} -->\n'
        '<div class="wp-block-group mn-section"><div class="mn-wrap">\n'
        '<!-- wp:query-title {"type":"search","level":1} /-->\n'
        '<!-- wp:search {"label":"חיפוש באתר","buttonText":"חיפוש"} /-->\n'
        '<!-- wp:query {"queryId":2,"query":{"perPage":12,"inherit":true}} -->\n'
        '<div class="wp-block-query"><!-- wp:post-template --><!-- wp:post-title {"isLink":true} /--><!-- wp:post-excerpt /--><!-- /wp:post-template --></div>\n'
        "<!-- /wp:query -->\n"
        "</div></div>\n<!-- /wp:group -->"
    ),
    "404.html": shell_template(
        '<!-- wp:group {"className":"mn-section","layout":{"type":"default"}} -->\n'
        '<div class="wp-block-group mn-section"><div class="mn-wrap">\n'
        '<!-- wp:heading {"level":1} --><h1 class="wp-block-heading">העמוד שחיפשתם לא נמצא (404)</h1><!-- /wp:heading -->\n'
        '<!-- wp:paragraph --><p>ייתכן שהקישור הועבר או השתנה. ניתן לעבור לקטלוג המחלקות המלא או ליצור קשר ישירות עם מוקד מרקט נט.</p><!-- /wp:paragraph -->\n'
        '<!-- wp:buttons --><div class="wp-block-buttons"><!-- wp:button {"className":"is-style-primary"} --><div class="wp-block-button is-style-primary"><a class="wp-block-button__link wp-element-button" href="/catalog/">לקטלוג המחלקות</a></div><!-- /wp:button --><!-- wp:button {"className":"is-style-outline"} --><div class="wp-block-button is-style-outline"><a class="wp-block-button__link wp-element-button" href="/">חזרה לדף הבית</a></div><!-- /wp:button --></div><!-- /wp:buttons -->\n'
        "</div></div>\n<!-- /wp:group -->"
    ),
    "index.html": shell_template('<!-- wp:post-content {"layout":{"type":"default"}} /-->'),
}


BLOCKS = {
    "a11y": {
        "block.json": {
            "$schema": "https://schemas.wp.org/trunk/block.json",
            "apiVersion": 3,
            "name": "mn/a11y",
            "title": "כלי נגישות ת״י 5568 (מרקט נט)",
            "category": "widgets",
            "icon": "universal-access-alt",
            "description": "תפריט נגישות נייטיבי ת״י 5568 AA ללא תוספים חיצוניים.",
            "attributes": {"buttonLabel": {"type": "string", "default": "נגישות"}},
            "editorScript": "file:./editor.js",
            "render": "file:./render.php",
        },
        "render.php": """<?php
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
""",
        "editor.js": """(function(wp){
  var el = wp.element.createElement;
  var InspectorControls = wp.blockEditor.InspectorControls;
  var PanelBody = wp.components.PanelBody;
  var TextControl = wp.components.TextControl;
  wp.blocks.registerBlockType('mn/a11y', {
    edit: function(props){
      return el(wp.element.Fragment, {},
        el(InspectorControls, {},
          el(PanelBody, { title: 'הגדרות נגישות' },
            el(TextControl, { label: 'תווית כפתור', value: props.attributes.buttonLabel || 'נגישות', onChange: function(v){ props.setAttributes({ buttonLabel: v }); } })
          )
        ),
        el('div', { className: 'mn-editor-box' }, 'נגישות ת״י 5568 AA — ' + (props.attributes.buttonLabel || 'נגישות'))
      );
    },
    save: function(){ return null; }
  });
})(window.wp);
""",
    },
    "live-status": {
        "block.json": {
            "$schema": "https://schemas.wp.org/trunk/block.json",
            "apiVersion": 3,
            "name": "mn/live-status",
            "title": "חיווי מוקד הזמנות חי (מרקט נט)",
            "category": "widgets",
            "icon": "clock",
            "description": "מציג מצב מוקד הזמנות ורכש חי לפי שעון ישראל (Asia/Jerusalem).",
            "attributes": {
                "openText": {"type": "string", "default": "מוקד הזמנות פעיל כעת (א׳–ה׳ 09:00–17:00) · 072-3951709 · office@marketnet.co.il"},
                "closedText": {"type": "string", "default": "הזמנות ופניות אונליין 24/7 · מוקד טלפוני א׳–ה׳ 09:00–17:00 · 072-3951709"},
            },
            "editorScript": "file:./editor.js",
            "render": "file:./render.php",
        },
        "render.php": """<?php
$open = !empty($attributes['openText']) ? $attributes['openText'] : 'מוקד הזמנות פעיל כעת (א׳–ה׳ 09:00–17:00) · 072-3951709 · office@marketnet.co.il';
$closed = !empty($attributes['closedText']) ? $attributes['closedText'] : 'הזמנות ופניות אונליין 24/7 · מוקד טלפוני א׳–ה׳ 09:00–17:00 · 072-3951709';
?>
<div class="mn-live-status" data-open="<?php echo esc_attr($open); ?>" data-closed="<?php echo esc_attr($closed); ?>">
  <span class="mn-live-dot" aria-hidden="true"></span>
  <span class="mn-live-text"><?php echo esc_html($closed); ?></span>
</div>
""",
        "editor.js": """(function(wp){
  var el = wp.element.createElement;
  var InspectorControls = wp.blockEditor.InspectorControls;
  var PanelBody = wp.components.PanelBody;
  var TextControl = wp.components.TextControl;
  wp.blocks.registerBlockType('mn/live-status', {
    edit: function(props){
      return el(wp.element.Fragment, {},
        el(InspectorControls, {},
          el(PanelBody, { title: 'טקסט חיווי מוקד' },
            el(TextControl, { label: 'בשעות פעילות', value: props.attributes.openText || '', onChange: function(v){ props.setAttributes({ openText: v }); } }),
            el(TextControl, { label: 'מחוץ לשעות פעילות', value: props.attributes.closedText || '', onChange: function(v){ props.setAttributes({ closedText: v }); } })
          )
        ),
        el('div', { className: 'mn-editor-box' }, 'חיווי מוקד הזמנות חי — Asia/Jerusalem (072-3951709)')
      );
    },
    save: function(){ return null; }
  });
})(window.wp);
""",
    },
    "contact-form": {
        "block.json": {
            "$schema": "https://schemas.wp.org/trunk/block.json",
            "apiVersion": 3,
            "name": "mn/contact-form",
            "title": "טופס פנייה והצעת מחיר (תיקון 13)",
            "category": "widgets",
            "icon": "email-alt",
            "description": "טופס יצירת קשר ובקשת הצעת מחיר מאובטח עם הסכמת פרטיות (סעיף 11, תיקון 13).",
            "attributes": {
                "heading": {"type": "string", "default": "פנייה למוקד מרקט נט / בקשת הצעת מחיר"},
                "submitLabel": {"type": "string", "default": "שליחת פנייה מאובטחת"},
            },
            "editorScript": "file:./editor.js",
            "render": "file:./render.php",
        },
        "render.php": """<?php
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
""",
        "editor.js": """(function(wp){
  var el = wp.element.createElement;
  var InspectorControls = wp.blockEditor.InspectorControls;
  var PanelBody = wp.components.PanelBody;
  var TextControl = wp.components.TextControl;
  wp.blocks.registerBlockType('mn/contact-form', {
    edit: function(props){
      return el(wp.element.Fragment, {},
        el(InspectorControls, {},
          el(PanelBody, { title: 'הגדרות טופס' },
            el(TextControl, { label: 'כותרת טופס', value: props.attributes.heading || '', onChange: function(v){ props.setAttributes({ heading: v }); } }),
            el(TextControl, { label: 'טקסט כפתור שליחה', value: props.attributes.submitLabel || '', onChange: function(v){ props.setAttributes({ submitLabel: v }); } })
          )
        ),
        el('div', { className: 'mn-editor-box' }, 'טופס פנייה והצעת מחיר מאובטח (תיקון 13) — ' + (props.attributes.heading || 'מרקט נט'))
      );
    },
    save: function(){ return null; }
  });
})(window.wp);
""",
    },
    "quote-modal": {
        "block.json": {
            "$schema": "https://schemas.wp.org/trunk/block.json",
            "apiVersion": 3,
            "name": "mn/quote-modal",
            "title": "מודאל הצעת מחיר מהירה (מרקט נט)",
            "category": "widgets",
            "icon": "cart",
            "description": "חלון <dialog> מהיר לבדיקת מלאי או הצעת מחיר מרוכזת.",
            "attributes": {
                "title": {"type": "string", "default": "בדיקת מלאי / הצעת מחיר מרוכזת — מרקט נט"},
            },
            "editorScript": "file:./editor.js",
            "render": "file:./render.php",
        },
        "render.php": """<?php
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
""",
        "editor.js": """(function(wp){
  var el = wp.element.createElement;
  var InspectorControls = wp.blockEditor.InspectorControls;
  var PanelBody = wp.components.PanelBody;
  var TextControl = wp.components.TextControl;
  wp.blocks.registerBlockType('mn/quote-modal', {
    edit: function(props){
      return el(wp.element.Fragment, {},
        el(InspectorControls, {},
          el(PanelBody, { title: 'הגדרות מודאל' },
            el(TextControl, { label: 'כותרת חלון', value: props.attributes.title || '', onChange: function(v){ props.setAttributes({ title: v }); } })
          )
        ),
        el('div', { className: 'mn-editor-box' }, 'מודאל הצעת מחיר מהירה (<dialog>) — ' + (props.attributes.title || 'מרקט נט'))
      );
    },
    save: function(){ return null; }
  });
})(window.wp);
""",
    },
    "sticky-bar": {
        "block.json": {
            "$schema": "https://schemas.wp.org/trunk/block.json",
            "apiVersion": 3,
            "name": "mn/sticky-bar",
            "title": "סרגל פעולה מהיר לנייד (מרקט נט)",
            "category": "widgets",
            "icon": "smartphone",
            "description": "סרגל תחתון דביק למובייל (קטלוג, חיוג 072-3951709 והצעת מחיר).",
            "attributes": {
                "catalogLabel": {"type": "string", "default": "קטלוג"},
                "callLabel": {"type": "string", "default": "חיוג מהיר"},
                "quoteLabel": {"type": "string", "default": "הצעת מחיר"},
            },
            "editorScript": "file:./editor.js",
            "render": "file:./render.php",
        },
        "render.php": """<?php
$cat = !empty($attributes['catalogLabel']) ? $attributes['catalogLabel'] : 'קטלוג';
$call = !empty($attributes['callLabel']) ? $attributes['callLabel'] : 'חיוג מהיר';
$quote = !empty($attributes['quoteLabel']) ? $attributes['quoteLabel'] : 'הצעת מחיר';
?>
<div class="mn-sticky-bar" role="region" aria-label="פעולות מהירות בנייד">
  <a class="mn-sticky-cat" href="/catalog/"><?php echo esc_html($cat); ?></a>
  <a class="mn-sticky-call" href="tel:+972723951709"><?php echo esc_html($call); ?></a>
  <button type="button" class="mn-sticky-quote mn-open-quote"><?php echo esc_html($quote); ?></button>
</div>
""",
        "editor.js": """(function(wp){
  var el = wp.element.createElement;
  var InspectorControls = wp.blockEditor.InspectorControls;
  var PanelBody = wp.components.PanelBody;
  var TextControl = wp.components.TextControl;
  wp.blocks.registerBlockType('mn/sticky-bar', {
    edit: function(props){
      return el(wp.element.Fragment, {},
        el(InspectorControls, {},
          el(PanelBody, { title: 'תוויות סרגל נייד' },
            el(TextControl, { label: 'כפתור קטלוג', value: props.attributes.catalogLabel || '', onChange: function(v){ props.setAttributes({ catalogLabel: v }); } }),
            el(TextControl, { label: 'כפתור חיוג', value: props.attributes.callLabel || '', onChange: function(v){ props.setAttributes({ callLabel: v }); } }),
            el(TextControl, { label: 'כפתור הצעת מחיר', value: props.attributes.quoteLabel || '', onChange: function(v){ props.setAttributes({ quoteLabel: v }); } })
          )
        ),
        el('div', { className: 'mn-editor-box' }, 'סרגל פעולה מהיר לנייד (390px) — קטלוג · 072-3951709 · הצעת מחיר')
      );
    },
    save: function(){ return null; }
  });
})(window.wp);
""",
    },
}


STYLE_CSS = f"""/*
Theme Name: MarketNet 2030
Theme URI: https://marketnet.co.il/
Author: HUB Advanced Systems Ltd. (516263779)
Author URI: https://marketnet.co.il/about/
Description: תבנית בלוקים נקייה WordPress 7.x FSE (100% WYSIWYG + WooCommerce-Ready) עבור מרקט נט — marketnet.co.il.
Version: {VER}
Requires at least: 6.7
Tested up to: 7.1
Requires PHP: 8.1
License: GNU General Public License v2 or later
Text Domain: marketnet-2030
*/
"""

FUNCTIONS_PHP = f"""<?php
if (!defined('ABSPATH')) {{
    exit;
}}

define('MN_THEME_VER', '{VER}');

add_action('after_setup_theme', function () {{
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
}});

add_action('init', function () {{
    // Register 5 dynamic apiVersion 3 blocks
    $blocks_dir = get_template_directory() . '/blocks';
    foreach (array('a11y', 'live-status', 'contact-form', 'quote-modal', 'sticky-bar') as $b) {{
        $path = $blocks_dir . '/' . $b;
        if (file_exists($path . '/block.json')) {{
            register_block_type($path);
        }}
    }}

    // Register button styles
    if (function_exists('register_block_style')) {{
        register_block_style('core/button', array('name' => 'primary', 'label' => 'כתום ראשי'));
        register_block_style('core/button', array('name' => 'secondary', 'label' => 'כחול תעשייתי'));
        register_block_style('core/button', array('name' => 'teal', 'label' => 'טורקיז אמון'));
        register_block_style('core/button', array('name' => 'outline', 'label' => 'מסגרת'));
    }}
}});

add_action('wp_enqueue_scripts', function () {{
    wp_enqueue_style('marketnet-2030', get_template_directory_uri() . '/assets/css/marketnet.css', array(), MN_THEME_VER);
    wp_enqueue_script('marketnet-2030', get_template_directory_uri() . '/assets/js/marketnet.js', array(), MN_THEME_VER, true);
}});

// Clean head + local font preloads + SVG favicon
add_action('init', function () {{
    remove_action('wp_head', 'print_emoji_detection_script', 7);
    remove_action('wp_print_styles', 'print_emoji_styles');
    remove_action('wp_head', 'wp_generator');
    remove_action('wp_head', 'wlwmanifest_link');
    remove_action('wp_head', 'rsd_link');
}});

add_action('wp_head', function () {{
    $uri = get_template_directory_uri();
    echo '<link rel="preload" href="' . esc_url($uri . '/assets/fonts/heebo-hebrew.woff2') . '" as="font" type="font/woff2" crossorigin="anonymous">' . "\\n";
    echo '<link rel="preload" href="' . esc_url($uri . '/assets/fonts/rubik-hebrew.woff2') . '" as="font" type="font/woff2" crossorigin="anonymous">' . "\\n";
    echo '<link rel="icon" type="image/svg+xml" href="' . esc_url($uri . '/assets/img/favicon.svg') . '">' . "\\n";
}}, 2);

add_action('wp_body_open', function () {{
    echo '<a class="mn-skip" href="#mn-main">דלג לתוכן הראשי</a>' . "\\n";
}}, 1);

// Enforce lang="he-IL" dir="rtl"
add_filter('language_attributes', function ($output) {{
    if (strpos($output, 'dir=') === false) {{
        $output .= ' dir="rtl"';
    }}
    return $output;
}});
"""


def write_file(path: str, content: str):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)


def package_zip():
    os.makedirs(os.path.dirname(DIST), exist_ok=True)
    with zipfile.ZipFile(DIST, "w", zipfile.ZIP_DEFLATED) as zf:
        for dirpath, _, filenames in os.walk(THEME):
            for fn in sorted(filenames):
                full = os.path.join(dirpath, fn)
                arc = os.path.join(SLUG, os.path.relpath(full, THEME))
                zf.write(full, arc)
    print(f"Packaged {DIST} ({os.path.getsize(DIST)} bytes)")


def build_all():
    if os.path.exists(THEME):
        shutil.rmtree(THEME)
    os.makedirs(THEME, exist_ok=True)

    write_file(os.path.join(THEME, "style.css"), STYLE_CSS)
    write_file(os.path.join(THEME, "functions.php"), FUNCTIONS_PHP)
    write_file(os.path.join(THEME, "theme.json"), json.dumps(build_theme_json(), ensure_ascii=False, indent=2) + "\n")
    write_file(os.path.join(THEME, "assets/css/marketnet.css"), build_css())
    write_file(os.path.join(THEME, "assets/js/marketnet.js"), MARKETNET_JS)
    write_file(os.path.join(THEME, "assets/img/favicon.svg"), FAVICON_SVG)

    fonts_dst = os.path.join(THEME, "assets/fonts")
    os.makedirs(fonts_dst, exist_ok=True)
    for fn in sorted(os.listdir(FONTS_SRC)):
        if fn.endswith(".woff2"):
            shutil.copy2(os.path.join(FONTS_SRC, fn), os.path.join(fonts_dst, fn))

    write_file(os.path.join(THEME, "parts/header.html"), header_part())
    write_file(os.path.join(THEME, "parts/footer.html"), footer_part())
    for name, content in TEMPLATES.items():
        write_file(os.path.join(THEME, "templates", name), content)

    asset_php = f"<?php return array('dependencies' => array('wp-blocks', 'wp-element', 'wp-block-editor', 'wp-components'), 'version' => '{VER}');\n"
    for bname, files in BLOCKS.items():
        bdir = os.path.join(THEME, "blocks", bname)
        write_file(os.path.join(bdir, "block.json"), json.dumps(files["block.json"], ensure_ascii=False, indent=2) + "\n")
        write_file(os.path.join(bdir, "render.php"), files["render.php"])
        write_file(os.path.join(bdir, "editor.js"), files["editor.js"])
        write_file(os.path.join(bdir, "editor.asset.php"), asset_php)

    package_zip()
    print(f"Built theme {THEME} successfully.")


if __name__ == "__main__":
    build_all()
