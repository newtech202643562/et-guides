# -*- coding: utf-8 -*-
"""يبني موقع «أدلة التكنولوجيون المصريون» كملفات ثابتة."""
import json
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import common as C
from common import icon, esc, p, ul, ol, note, warn, table, acc, grid, card
import cyber
import ai

ROOT = C.ROOT
BUILD = os.path.join(ROOT, "build")
SITE = "https://newtech202643562.github.io/et-guides"
BRAND_AR = "أدلة التكنولوجيون المصريون"
BRAND_EN = "Egyptian Technologists Guides"
TODAY = "2026-12-18"
LAST_UPDATE_AR = "١٩ ديسمبر ٢٠٢٦"

NAV = [
    ("", "الرئيسية", "home"),
    ("cyber/", "الأمن السيبراني", "shield-lock"),
    ("twofa/", "المصادقة الثنائية", "key"),
    ("ai/", "الذكاء الاصطناعي", "brain"),
    ("tools/", "كل الأدوات", "list-search"),
    ("osint/", "OSINT", "eye"),
]


def norm(s):
    s = (s or "").lower()
    s = re.sub(r"[\u064B-\u0652\u0640\u0670]", "", s)
    for a, b in (("أ", "ا"), ("إ", "ا"), ("آ", "ا"), ("ى", "ي"), ("ة", "ه"), ("ؤ", "ء"), ("ئ", "ء")):
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


def slug(s):
    s = re.sub(r"[^a-z0-9]+", "-", (s or "").lower()).strip("-")
    return s[:60]


LOGO_DIR = os.path.join(ROOT, "assets", "logos")


def logo_for(key):
    return key if key and os.path.exists(os.path.join(LOGO_DIR, key + ".png")) else None


def logo_path_factory(prefix):
    def f(key):
        p = logo_for(prefix + slug(key))
        return ("../assets/logos/%s.png" % (prefix + slug(key))) if p else None
    return f


# ------------------------------------------------------------------ shell
def head(title, desc, depth, canonical, extra_css=""):
    up = "../" * depth
    return f"""<!doctype html>
<html lang="ar" dir="rtl" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#0d6e5a">
<meta name="author" content="Egyptian Technologists | التكنولوجيون المصريون">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{SITE}/{canonical}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{esc(BRAND_AR)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{SITE}/{canonical}">
<meta property="og:image" content="{SITE}/assets/img/logo-et.png">
<meta property="og:locale" content="ar_EG">
<meta name="twitter:card" content="summary">
<link rel="icon" href="{up}assets/img/logo-et.png" type="image/png">
<link rel="apple-touch-icon" href="{up}assets/img/logo-et.png">
<link rel="stylesheet" href="{up}assets/css/site.css?v=20261218f">
<link rel="stylesheet" href="{up}assets/css/print.css?v=20261218f" media="print">
{extra_css}</head>
<body>
<a class="skip" href="#main">تخطَّ إلى المحتوى</a>
<header class="site-head">
  <div class="wrap head-in">
    <a class="brand" href="{up}index.html">
      <img src="{up}assets/img/logo-et.png" alt="شعار التكنولوجيون المصريون" width="36" height="36">
      <span class="brand-txt"><b>{esc(BRAND_AR)}</b><i>{esc(BRAND_EN)}</i></span>
    </a>
    <nav class="head-nav" aria-label="أدلة الموقع">
      {{NAVLINKS}}
    </nav>
    <button class="theme-btn" id="themeBtn" type="button" aria-label="تبديل الوضع الليلي">
      <svg class="icon-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v1m0 16v1m9-9h-1M4 12H3m15.4-6.4l-.7.7M7.3 18.7l-.7.7m12.8 0l-.7-.7M7.3 5.3l-.7-.7M16 12a4 4 0 11-8 0 4 4 0 018 0z"/></svg>
      <svg class="icon-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20.9 13.5A8.5 8.5 0 1110.5 3a7 7 0 0010.4 10.5z"/></svg>
    </button>
  </div>
</header>
"""


def nav_links(depth, current):
    up = "../" * depth
    out = []
    for href, label, ico in NAV:
        cur = ' aria-current="page"' if href == current else ""
        out.append('<a href="%s%s"%s>%s</a>' % (up, href or "index.html", cur, esc(label)))
    return "".join(out)


def footer(depth):
    up = "../" * depth
    return f"""<footer class="site-foot">
  <div class="wrap">
    <div class="foot-grid">
      <div class="foot-brand">
        <img src="{up}assets/img/logo-et.png" alt="" width="44" height="44">
        <div>
          <strong>{esc(BRAND_AR)}</strong>
          <p>أدلة عملية بالعربي في الأمن السيبراني والمصادقة الثنائية والذكاء الاصطناعي وأدواته. مبنية على مصادر مفتوحة، وتتحدّث باستمرار.</p>
        </div>
      </div>
      <div>
        <h4>الأدلة</h4>
        <ul>
          <li><a href="{up}cyber/">دليل الأمن السيبراني</a></li>
          <li><a href="{up}twofa/">دليل المصادقة الثنائية</a></li>
          <li><a href="{up}ai/">دليل الذكاء الاصطناعي</a></li>
          <li><a href="{up}tools/">جدول الأدوات الموحّد</a></li>
        </ul>
      </div>
      <div>
        <h4>الجهة</h4>
        <ul>
          <li><a href="https://egyptiantechnologists.com" target="_blank" rel="noopener noreferrer">الموقع الرسمي</a></li>
          <li><a href="https://egyptiantechnologists.com/courses" target="_blank" rel="noopener noreferrer">الكورسات</a></li>
          <li><a href="https://egyptiantechnologists.com/contact" target="_blank" rel="noopener noreferrer">تواصل معنا</a></li>
          <li><a href="https://newtech202643562.github.io/dar3-osint/" target="_blank" rel="noopener noreferrer">درع — أدوات حماية رقمية</a></li>
        </ul>
      </div>
    </div>
    <div class="copy">
      <span>© 2026 {esc(BRAND_AR)} — التكنولوجيون المصريون. المحتوى تعليمي ولا يُغني عن استشارة مختص.</span>
      <span>آخر تحديث: {LAST_UPDATE_AR}</span>
    </div>
  </div>
</footer>
<script src="{up}assets/js/site.js?v=20261218e" defer></script>
</body>
</html>
"""


def page(title, desc, depth, canonical, hero, toc_items, content, current, extra_css=""):
    up = "../" * depth
    toc = ""
    if toc_items:
        lis = []
        for it in toc_items:
            subs = it.get("subs") or []
            subhtml = ""
            if subs:
                subhtml = '<ol class="toc-sub">%s</ol>' % "".join(
                    '<li><a href="#%s">%s</a></li>' % (sid, esc(st)) for sid, st in subs)
            lis.append('<li><a href="#%s">%s</a></li>%s' % (it["id"], esc(it["title"]), subhtml))
        toc = ('<aside class="toc" aria-label="فهرس الصفحة"><h2>في الصفحة</h2><nav><ol>%s</ol></nav></aside>'
               % "".join(lis))
    body = head(title, desc, depth, canonical, extra_css).replace("{NAVLINKS}", nav_links(depth, current))
    short = title.split("—")[0].strip()
    body += ('<div class="print-head"><img src="%sassets/img/logo-et.png" alt="" width="14" height="14">'
             '<b>أدلة التكنولوجيون المصريون</b><span class="ph-title">%s</span></div>'
             '<div class="print-foot"><span>egyptiantechnologists.com</span>'
             '<span>%s · Egyptian Technologists Guides</span></div>') % (up, esc(short), esc(short))
    body += hero
    body += '<main id="main" class="wrap layout%s">%s<div class="content">%s</div></main>' % ("" if toc else " no-toc", toc, content)
    body += footer(depth)
    return body


def hero_block(depth, eyebrow, title, lede, meta, art, ico=""):
    metas = "".join("<li>%s%s</li>" % (icon(i), esc(t)) for i, t in meta)
    return f"""<section class="hero">
  <div class="wrap hero-in">
    <div class="hero-txt">
      <p class="eyebrow">{icon(ico) if ico else ""}{esc(eyebrow)}</p>
      <h1>{esc(title)}</h1>
      <p class="lede">{lede}</p>
      <ul class="hero-meta">{metas}</ul>
    </div>
    <div class="hero-art" aria-hidden="true">{art}</div>
  </div>
</section>
"""


# ------------------------------------------------------------------ artwork
ART_CYBER = """<svg viewBox="0 0 260 220" fill="none" xmlns="http://www.w3.org/2000/svg" role="img">
<defs><linearGradient id="gc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="var(--brand)" stop-opacity=".22"/><stop offset="1" stop-color="var(--brand)" stop-opacity=".04"/></linearGradient></defs>
<path d="M130 18l76 30v56c0 44-32 76-76 92-44-16-76-48-76-92V48l76-30z" fill="url(#gc)" stroke="var(--brand)" stroke-width="2.5"/>
<rect x="104" y="98" width="52" height="42" rx="8" stroke="var(--brand)" stroke-width="2.5"/>
<path d="M114 98V88a16 16 0 0132 0v10" stroke="var(--brand)" stroke-width="2.5" stroke-linecap="round"/>
<circle cx="130" cy="119" r="5" fill="var(--brand)"/><path d="M130 124v8" stroke="var(--brand)" stroke-width="2.5" stroke-linecap="round"/>
<circle cx="46" cy="60" r="6" stroke="var(--brand)" stroke-width="2" opacity=".7"/>
<circle cx="214" cy="72" r="6" stroke="var(--brand)" stroke-width="2" opacity=".7"/>
<circle cx="52" cy="168" r="6" stroke="var(--brand)" stroke-width="2" opacity=".7"/>
<circle cx="208" cy="160" r="6" stroke="var(--brand)" stroke-width="2" opacity=".7"/>
<path d="M52 60l32 22M208 72l-30 20M58 164l30-22M202 156l-28-20" stroke="var(--brand)" stroke-width="1.6" stroke-dasharray="4 5" opacity=".55"/>
</svg>"""

ART_2FA = """<svg viewBox="0 0 260 220" fill="none" xmlns="http://www.w3.org/2000/svg" role="img">
<rect x="82" y="18" width="96" height="184" rx="18" stroke="var(--brand)" stroke-width="2.5" fill="var(--brand)" fill-opacity=".05"/>
<rect x="112" y="30" width="36" height="6" rx="3" fill="var(--brand)" opacity=".35"/>
<rect x="100" y="58" width="60" height="46" rx="10" stroke="var(--brand)" stroke-width="2.5"/>
<circle cx="120" cy="81" r="9" stroke="var(--brand)" stroke-width="2.5"/><path d="M129 81h17M141 81v7M135 81v5" stroke="var(--brand)" stroke-width="2.5" stroke-linecap="round"/>
<g fill="var(--brand)"><circle cx="110" cy="126" r="4"/><circle cx="130" cy="126" r="4"/><circle cx="150" cy="126" r="4"/><circle cx="110" cy="146" r="4"/><circle cx="130" cy="146" r="4"/><circle cx="150" cy="146" r="4"/><circle cx="110" cy="166" r="4"/><circle cx="130" cy="166" r="4"/><circle cx="150" cy="166" r="4"/></g>
<path d="M56 96a74 74 0 0114-38M204 96a74 74 0 00-14-38" stroke="var(--brand)" stroke-width="2" stroke-dasharray="5 6" opacity=".5"/>
<circle cx="44" cy="112" r="9" stroke="var(--brand)" stroke-width="2"/><circle cx="216" cy="112" r="9" stroke="var(--brand)" stroke-width="2"/>
</svg>"""

ART_AI = """<svg viewBox="0 0 260 220" fill="none" xmlns="http://www.w3.org/2000/svg" role="img">
<rect x="72" y="52" width="116" height="116" rx="20" stroke="var(--brand)" stroke-width="2.5" fill="var(--brand)" fill-opacity=".05"/>
<rect x="102" y="82" width="56" height="56" rx="12" stroke="var(--brand)" stroke-width="2.5"/>
<path d="M130 96v28M116 110h28" stroke="var(--brand)" stroke-width="2.5" stroke-linecap="round" opacity=".7"/>
<g stroke="var(--brand)" stroke-width="2.5" stroke-linecap="round"><path d="M108 52V36M130 52V32M152 52V36M108 168v16M130 168v20M152 168v16M72 80H56M72 110H52M72 140H56M188 80h16M188 110h20M188 140h16"/></g>
<g fill="var(--brand)"><circle cx="108" cy="34" r="3.5"/><circle cx="130" cy="30" r="3.5"/><circle cx="152" cy="34" r="3.5"/><circle cx="52" cy="110" r="3.5"/><circle cx="208" cy="110" r="3.5"/></g>
<path d="M206 40l3.5 8 8 3.5-8 3.5-3.5 8-3.5-8-8-3.5 8-3.5z" fill="var(--brand)" opacity=".7"/>
</svg>"""

ART_TOOLS = """<svg viewBox="0 0 260 220" fill="none" xmlns="http://www.w3.org/2000/svg" role="img">
<g stroke="var(--brand)" stroke-width="2.5">
<rect x="26" y="30" width="52" height="52" rx="12" fill="var(--brand)" fill-opacity=".06"/>
<rect x="92" y="30" width="52" height="52" rx="12" fill="var(--brand)" fill-opacity=".06"/>
<rect x="158" y="30" width="52" height="52" rx="12" fill="var(--brand)" fill-opacity=".06"/>
<rect x="26" y="96" width="52" height="52" rx="12" fill="var(--brand)" fill-opacity=".06"/>
<rect x="92" y="96" width="52" height="52" rx="12" fill="var(--brand)" fill-opacity=".06"/>
<rect x="158" y="96" width="52" height="52" rx="12" fill="var(--brand)" fill-opacity=".06"/>
<rect x="26" y="162" width="52" height="40" rx="12" fill="var(--brand)" fill-opacity=".06"/>
<rect x="92" y="162" width="52" height="40" rx="12" fill="var(--brand)" fill-opacity=".06"/>
<rect x="158" y="162" width="52" height="40" rx="12" fill="var(--brand)" fill-opacity=".06"/>
</g>
<circle cx="118" cy="122" r="46" stroke="var(--brand)" stroke-width="3" fill="var(--bg)" fill-opacity=".85"/>
<path d="M150 156l26 26" stroke="var(--brand)" stroke-width="4" stroke-linecap="round"/>
<path d="M104 122h28M118 108v28" stroke="var(--brand)" stroke-width="3" stroke-linecap="round" opacity=".7"/>
</svg>"""


# ------------------------------------------------------------------ data
def load():
    tools = json.load(open(os.path.join(BUILD, "tools.json")))
    twofa = json.load(open(os.path.join(BUILD, "2fa.json")))
    cat = json.load(open(os.path.join(BUILD, "2fa-catalog.json")))
    return tools, twofa, cat


PRICE_AR = {"free": ("free", "مجاني"), "paid": ("paid", "مدفوع"), "freemium": ("freemium", "مجاني/مدفوع")}


# ------------------------------------------------------------------ home
def build_home(tools, twofa, cat):
    n_ai = len(tools["tools"])
    n_cyber = len(cyber.DAR3)
    n_2fa = len(twofa["apps"])
    n_svc = len(cat)
    hero = hero_block(0, "أدلة عربية من التكنولوجيون المصريون",
                      "أربعة أدلة عملية، في مكان واحد",
                      "الأمن السيبراني، المصادقة الثنائية، الذكاء الاصطناعي، وكل الأدوات في جدول واحد. شرح بالعربي، خطوات قابلة للتنفيذ، ولوجو حقيقي لكل أداة.",
                      [("book", "٤ أدلة"), ("list-search", "%d أداة" % (n_ai + n_cyber + n_2fa)),
                       ("shield-check", "مصادر متحققة"), ("moon", "وضع ليلي وطباعة")],
                      ART_TOOLS, "shield-lock")

    body = '<section class="section">'
    body += '<h2><span class="ico">%s</span>ابدأ من اللي يهمك</h2>' % icon("book")
    body += '<div class="grid cols-2">'
    guides = [
        ("cyber/", "دليل الأمن السيبراني", "shield-lock",
         "المصطلحات، التهديدات الشائعة، حماية الحساب، كلمات المرور، النسخ الاحتياطي، الواي فاي، التصيّد، أمان الموبايل، وحماية الشركات الصغيرة + قايمة أدوات درع.",
         "%d أقسام · %d أداة" % (10, n_cyber)),
        ("twofa/", "دليل المصادقة الثنائية", "key",
         "الفرق بين SMS والتطبيق والمفتاح الفيزيائي والـpasskeys، أفضل تطبيقات المصادقة، خطوات التفعيل والاسترداد لكل خدمة، وكتالوج %d خدمة." % n_svc,
         "١٠ تطبيقات · %d خدمة" % n_svc),
        ("ai/", "دليل الذكاء الاصطناعي", "brain",
         "البرومبت وأنواعه وقوالبه العربية، الوكلاء (Agents) وأمثلتها العملية، الأتمتة بسيناريوهات جاهزة، و%d أداة مقسمة على ١٢ قسم." % n_ai,
         "٤ أقسام · %d أداة" % n_ai),
        ("tools/", "جدول الأدوات الموحّد", "list-search",
         "بحث وفلترة في كل الأدوات: ذكاء اصطناعي وسيبرانية ومصادقة ثنائية، في جدول واحد بلوجو كل أداة ووصفها وسعرها.",
         "%d أداة في جدول واحد" % (n_ai + n_cyber + n_2fa)),
    ]
    for href, title, ico, desc, meta in guides:
        body += ('<article class="card guide-card"><div class="gc-top"><span class="gc-ico">%s</span>'
                 '<h3>%s</h3></div><p class="small">%s</p>'
                 '<p class="small"><strong>%s</strong></p>'
                 '<a class="gc-link" href="%s">افتح الدليل %s</a></article>'
                 % (icon(ico), esc(title), desc, esc(meta), href, icon("arrow-left")))
    body += "</div></section>"

    body += '<section class="section"><h2><span class="ico">%s</span>ليه الدليل ده مختلف</h2>' % icon("bulb")
    body += '<div class="grid cols-3">'
    for ico, t, d in [
        ("check", "خطوات مش كلام", "كل قسم بينتهي بخطوة تعملها النهاردة: إعداد، إصلاح، أو فحص."),
        ("shield-check", "مصادر ولينكات متحققة", "كل لينك خارجي اتفحص وقت البناء، وكل أداة ليها لوجو حقيقي محفوظ محليًا."),
        ("world", "عربي مصري واضح", "مصطلح إنجليزي واحد جنب شرحه العربي، بلا حشو ولا تعقيد."),
        ("moon", "وضع ليلي وطباعة", "اقرأ بالليل، أو اطبع الدليل ورقة نظيفة للفريق."),
        ("device-mobile", "موبايل أولًا", "الصفحات مبنية تبدأ من شاشة ٣٦٠ بكسل، بلا تمرير أفقي."),
        ("bolt", "أدوات جاهزة", "أدوات درع للفحص السريع، وجدول موحد للبحث في كل الأدوات."),
    ]:
        body += C.card(t, "<p class=\"small\">%s</p>" % d, ico)
    body += "</div></section>"

    body += '<section class="section"><h2><span class="ico">%s</span>من الأدلة</h2>' % icon("sparkles")
    body += '<div class="stats">'
    for n, l in [("%d" % (n_ai + n_cyber + n_2fa), "أداة وخدمة"), ("%d" % n_svc, "خدمة في كتالوج 2FA"),
                 ("%d" % n_ai, "أداة ذكاء اصطناعي"), ("%d" % n_cyber, "أداة سيبرانية")]:
        body += '<div class="stat"><b>%s</b><span>%s</span></div>' % (n, l)
    body += "</div>"
    body += C.note("اقتراح أو تصحيح؟", C.p("الدليل بيتحدّث. لو لقيت أداة اتغير سعرها أو خدمة اتغيرت خطواتها، ابعت لنا من <a href=\"https://egyptiantechnologists.com/contact\" target=\"_blank\" rel=\"noopener noreferrer\">صفحة التواصل</a> وهنراجعها."))
    body += "</section>"

    content = body
    return page("%s — %s" % (BRAND_AR, "أدلة الأمن السيبراني والذكاء الاصطناعي والمصادقة الثنائية"),
                "أربعة أدلة عربية عملية من التكنولوجيون المصريون: الأمن السيبراني، المصادقة الثنائية، الذكاء الاصطناعي والوكلاء والأتمتة، وجدول موحد لكل الأدوات.",
                0, "", hero, [], content, "")


# ------------------------------------------------------------------ guide pages
def render_sections(secs, depth):
    up = "../" * depth
    out = []
    for s in secs:
        out.append('<section class="section" id="%s">' % s["id"])
        out.append('<h2>%s%s</h2>' % ('<span class="ico">%s</span>' % icon(s["icon"]) if s["icon"] else "", esc(s["title"])))
        if s.get("intro"):
            out.append('<p class="lede">%s</p>' % s["intro"])
        out.append(s["body"])
        out.append("</section>")
    return "".join(out)


def build_cyber():
    secs = cyber.build_sections()
    hero = hero_block(1, "الدليل الأول", "دليل الأمن السيبراني",
                      "من المصطلح للخطوة: تهديدات بتوصل فعلًا، وحماية عملية لحسابك وبيتك وشغلك، وقايمة أدوات درع للفحص السريع.",
                      [("shield-lock", "١٠ أقسام"), ("checklist", "خطوات قابلة للتنفيذ"),
                       ("clock", "قراءة ٣٥ دقيقة"), ("printer", "قابل للطباعة")],
                      ART_CYBER, "shield-lock")
    toc = [{"id": s["id"], "title": s["title"]} for s in secs]
    content = render_sections(secs, 1)
    content += '<p class="muted" style="margin-top:2rem;font-size:.86rem">تنبيه: المحتوى تعليمي عام. أي إجراء على أنظمة أو بيانات غيرك يحتاج تصريحًا مكتوبًا.</p>'
    return page("دليل الأمن السيبراني بالعربي — %s" % BRAND_AR,
                "دليل أمن سيبراني عربي: المصطلحات، التهديدات الشائعة، حماية الحساب، كلمات المرور، النسخ الاحتياطي، الواي فاي، التصيّد، أمان الموبايل، وحماية الشركات الصغيرة.",
                1, "cyber/", hero, toc, content, "cyber/")


def build_twofa(twofa, cat):
    d = twofa
    secs = []
    # compare
    body = p("خمس طرق شائعة، مرتبة من الأضعف للأقوى. المبدأ واحد: حاجة تعرفها (كلمة المرور) + حاجة معاك (تليفون أو مفتاح).")
    rows = []
    for r in d["compare"]:
        meter = '<span class="meter">%s</span><div class="small">%s</div>' % (
            "".join('<i class="%s"></i>' % ("on" if i < r["level"] else "") for i in range(5)), esc(r["strength"]))
        rows.append(("%s %s" % (r["icon"], esc(r["name"])), esc(r["how"]), meter, esc(r["pros"]), esc(r["cons"]), esc(r["when"])))
    body += C.table(["الطريقة", "بتشتغل إزاي", "القوة", "الميزة", "العيب", "تستخدمها إمتى"], rows, first_is_name=True)
    body += C.note("الخلاصة في سطر", p("لو هتفعّل حاجة واحدة النهاردة: تطبيق رموز (TOTP) على الإيميل الأساسي، ورموز احتياط مطبوعة. لو الحساب مهم جدًا (بنك، بريد العمل، GitHub): مفتاح أمان أو passkey."))
    secs.append(dict(id="compare", title="المقارنة", icon="chart-bar", intro="", body=body))

    # apps
    body = p("كلهم بيولّدوا نفس نوع الأكواد (TOTP)، والفرق في النسخ الاحتياطي والتشفير والمنصات والسعر.")
    cards = []
    for a in d["apps"]:
        tags = [("neutral", a["price"])] if a.get("price") else []
        extra = '<p class="t-desc" style="margin-top:.35rem"><strong>المنصات:</strong> %s<br><strong>نسخة احتياطية:</strong> %s<br><strong>التشفير:</strong> %s</p>' % (
            esc(a["platforms"]), esc(a["backup"]), esc(a["encryption"]))
        extra += '<p class="t-desc" style="margin-top:.35rem"><strong>امتى تختاره:</strong> %s</p>' % esc(a["choose"])
        logo = "../assets/logos/%s.png" % slug(a["id"])
        if not os.path.exists(os.path.join(LOGO_DIR, slug(a["id"]) + ".png")):
            logo = None
        cards.append(C.tool_card(a["name"], "", logo, a["url"], tags, extra=extra))
    body += C.grid(cards)
    secs.append(dict(id="apps", title="تطبيقات المصادقة", icon="device-mobile", intro="", body=body))

    # services steps
    body = p("اضغط على اسم الخدمة تشوف الخطوات والاسترداد. الخطوات مكتوبة على الواجهات الحالية، ولو في اختلاف بسيط في الأسماء ابحث عن كلمة «أمان» أو «Security».")
    for i, s in enumerate(d["services"]):
        inner = ""
        if s.get("note"):
            inner += '<p class="muted">%s</p>' % esc(s["note"])
        inner += "<h4>خطوات التفعيل</h4>" + C.ol([esc(x) for x in s["steps"]])
        inner += "<h4>لو فقدت التليفون / الاسترداد</h4>" + C.ul([esc(x) for x in (s.get("recovery") or [])])
        inner += '<p><a href="%s" target="_blank" rel="noopener noreferrer">دليل الخدمة الرسمي ←</a></p>' % s["url"]
        body += C.acc("%s<span>%s</span>" % (s["icon"], esc(s["name"])), inner, open_=(i == 0))
    secs.append(dict(id="services", title="خطوات التفعيل لكل خدمة", icon="checklist", intro="", body=body))

    # before
    body = p("خمس خطوات قبل ما تفعّل، عشان ما تتقفلش بره حسابك.")
    body += C.grid([C.card(b["t"], "<p class=\"small\">%s</p>" % esc(b["d"]), "shield-check") for b in d["before"]], "cols-2")
    body += C.warn("لو فقدت التليفون", p("الترتيب الصح: ١) رمز احتياطي من اللي حفظتهم. ٢) تطبيق المصادقة على جهاز تاني لو مسجّل نفس المفتاح. ٣) مفتاح فيزيائي احتياطي. ٤) صفحة الاسترداد الرسمية. ٥) الدعم مع إثبات هوية — وده اللي بياخد أيام."))
    secs.append(dict(id="before", title="قبل ما تفعّل", icon="alert-circle", intro="", body=body))

    # warnings
    body = p("تحذيرات لازم تعرفها قبل ما تعتمد على 2FA كحل كامل.")
    for b in d["warnings"]:
        body += '<div class="warn"><h4>%s</h4><p>%s</p></div>' % (esc(b["t"]), esc(b["d"]))
    secs.append(dict(id="warn", title="تحذيرات", icon="alert-triangle", intro="", body=body))

    # checklist
    body = p("علّم على اللي خلصته. التقدم بيتحفظ في متصفحك لوحده (localStorage) — مفيش سيرفر ولا حساب.")
    body += '<div id="checkApp">'
    body += '<div class="progress"><span id="checkBar"></span></div><div class="count" id="checkCount"></div>'
    body += '<div class="card" style="padding:0">'
    for i, txt in enumerate(d["checklist"]):
        body += '<div class="check"><input type="checkbox" id="chk%d"><label for="chk%d">%s</label></div>' % (i, i, esc(txt))
    body += "</div>"
    body += '<button class="chip" id="checkReset" type="button" style="margin-top:1rem">إعادة ضبط القائمة</button></div>'
    secs.append(dict(id="check", title="قائمة التحقق", icon="checklist", intro="", body=body))

    # catalog
    body = p('كتالوج مأخوذ من مشروع <a href="https://github.com/2factorauth/twofactorauth" target="_blank" rel="noopener noreferrer">2factorauth</a> (رخصة MIT)، محفوظ داخل الموقع ويشتغل بدون إنترنت. اللينك في كل خدمة هو دليل التوثيق الرسمي.')
    body += '<div id="catalogApp" data-src="../data/catalog.json" data-assets="../assets/">'
    body += '<div class="controls"><div class="search-box">%s<input id="cq" type="search" placeholder="ابحث باسم الخدمة أو الدومين…" aria-label="بحث في الكتالوج" autocomplete="off"></div></div>' % (
        '<span class="ico">%s</span>' % icon("search"))
    body += '<div class="controls" id="catFilters" role="group" aria-label="تصفية بنوع التحقق">'
    body += '<button class="chip" type="button" data-value="" aria-pressed="true">كل الأنواع</button>'
    for t, lbl in [("totp", "تطبيق رموز"), ("sms", "رسالة نصية"), ("u2f", "مفتاح أمان"), ("hardware", "جهاز فيزيائي"), ("call", "مكالمة"), ("email", "إيميل")]:
        body += '<button class="chip" type="button" data-value="%s" aria-pressed="false">%s</button>' % (t, lbl)
    body += "</div>"
    body += '<div class="count" id="catCount">بيتم تحميل الكتالوج…</div>'
    body += '<div class="cat-list" id="catList"></div>'
    body += '<div class="center" style="margin-top:1rem"><button class="chip" id="catMore" type="button" hidden>عرض المزيد</button></div>'
    body += "</div>"
    body += C.note("ملاحظة عن اللوجوهات", p("لوجو كل خدمة محفوظ محليًا داخل الموقع (وقت البناء)، فمفيش أي طلب لوجو وقت التصفح. الخدمات اللي ملهاش لوجو متاح بيظهر لها بديل بحرف ملوّن."))
    secs.append(dict(id="catalog", title="كتالوج كل الخدمات (%d)" % len(cat), icon="list-search", intro="", body=body))

    hero = hero_block(1, "الدليل الثاني", "دليل المصادقة الثنائية",
                      "إيه الفرق بين SMS والتطبيق والمفتاح والـpasskey، وأنهي تطبيق تختار، وإزاي تفعّل 2FA على كل خدمة مهمة من غير ما تتقفل بره حسابك.",
                      [("key", "%d تطبيق" % len(d["apps"])), ("world", "%d خدمة" % len(cat)),
                       ("checklist", "قائمة تحقق"), ("shield-check", "خطوات استرداد")],
                      ART_2FA, "key")
    toc = [{"id": s["id"], "title": s["title"]} for s in secs]
    content = render_sections(secs, 1)
    return page("دليل المصادقة الثنائية 2FA بالعربي — %s" % BRAND_AR,
                "دليل عربي كامل للمصادقة الثنائية: الفرق بين SMS وTOTP والمفتاح الفيزيائي وpasskeys، أفضل تطبيقات المصادقة، خطوات التفعيل والاسترداد لكل خدمة، وكتالوج 2577 خدمة.",
                1, "twofa/", hero, toc, content, "twofa/")


def build_ai(tools):
    secs = ai.build_sections()
    secs.append(ai.tools_section(tools["tools"], tools["categories"], logo_path_factory("")))
    # subsection TOC for the tools section
    for s in secs:
        if s["id"] == "tools":
            s["subs"] = [("cat-" + c["id"], "%s (%d)" % (c["name"], sum(1 for t in tools["tools"] if t["cat"] == c["id"])))
                         for c in tools["categories"]]
    hero = hero_block(1, "الدليل الثالث", "دليل الذكاء الاصطناعي",
                      "البرومبت وأنواعه وقوالبه العربية، الوكلاء (Agents) وإمتى تستخدمهم، الأتمتة بسيناريوهات جاهزة، ومكتبة %d أداة مقسمة." % len(tools["tools"]),
                      [("message-circle", "١٠ قوالب برومبت"), ("robot", "٥ أمثلة وكلاء"),
                       ("bolt", "٧ سيناريوهات أتمتة"), ("list-search", "%d أداة" % len(tools["tools"]))],
                      ART_AI, "brain")
    toc = [{"id": s["id"], "title": s["title"], "subs": s.get("subs")} for s in secs]
    content = render_sections(secs, 1)
    return page("دليل الذكاء الاصطناعي بالعربي: البرومبت والوكلاء والأتمتة — %s" % BRAND_AR,
                "دليل عربي للذكاء الاصطناعي: أنواع البرومبت وقوالب جاهزة، الوكلاء (Agents) وأمثلة عملية، الأتمتة بسيناريوهات بالخطوات، و153 أداة مقسمة على 12 قسم.",
                1, "ai/", hero, toc, content, "ai/")


def build_tools(tools, twofa):
    up = "../"
    rows = []
    order = 0
    cat_names = {c["id"]: c["name"] for c in tools["categories"]}
    entries = []
    for t in tools["tools"]:
        price = PRICE_AR.get(t.get("price"), ("neutral", "—"))
        entries.append(dict(
            name=t["name"], url=t["url"], desc=t["desc"], type="ai", type_ar="ذكاء اصطناعي",
            cat=cat_names.get(t["cat"], t["cat"]), price=t.get("price"), price_ar=price[1], price_cls=price[0],
            ar=1 if t.get("arabic") == "yes" else 0, api=1 if t.get("api") else 0,
            added=t.get("added") or "", logo=("../assets/logos/%s.png" % slug(t["id"])) if os.path.exists(os.path.join(LOGO_DIR, slug(t["id"]) + ".png")) else None,
            extra="API" if t.get("api") else ""))
    for ico, name, desc, tags in cyber.DAR3:
        entries.append(dict(
            name=name, url=cyber.DAR3_BASE + "#" + cyber.DAR3_ANCHORS.get(ico, "home"), desc=desc,
            type="cyber", type_ar="أمن سيبراني", cat="أدوات درع", price="free", price_ar="مجاني", price_cls="free",
            ar=1, api=0, added="2026-12-18", logo=None, extra="بلا حساب"))
    for a in twofa["apps"]:
        lg = ("../assets/logos/%s.png" % slug(a["id"])) if os.path.exists(os.path.join(LOGO_DIR, slug(a["id"]) + ".png")) else None
        entries.append(dict(
            name=a["name"], url=a["url"], desc="%s — %s" % (a.get("platforms", ""), a.get("choose", "")),
            type="2fa", type_ar="مصادقة ثنائية", cat="تطبيقات المصادقة", price="freemium",
            price_ar=a.get("price") or "مجاني", price_cls="freemium", ar=1, api=0, added="", logo=lg, extra=""))

    for e in entries:
        order += 1
        search = norm(" ".join([e["name"], e["desc"], e["cat"], e["type_ar"]]))
        logo = ('<span class="logo"><img src="%s" alt="" width="26" height="26" loading="lazy"></span>' % e["logo"]) if e["logo"] else \
               ('<span class="logo fallback" aria-hidden="true">%s</span>' % esc(e["name"][:1]))
        tags = '<span class="tag %s">%s</span>' % (e["price_cls"], esc(e["price_ar"]))
        tags += '<span class="tag neutral">%s</span>' % esc(e["type_ar"])
        if e["ar"]:
            tags += '<span class="tag neutral">عربي</span>'
        if e["api"]:
            tags += '<span class="tag neutral">API</span>'
        if e["extra"] and e["extra"] != "API":
            tags += '<span class="tag neutral">%s</span>' % esc(e["extra"])
        rows.append(
            '<tr data-row data-name="%s" data-search="%s" data-type="%s" data-cat="%s" data-price="%s" data-ar="%d" data-api="%d" data-added="%s" data-order="%d">'
            '<td class="name-cell" data-label="الأداة">%s<div><a href="%s" target="_blank" rel="noopener noreferrer"><strong>%s</strong></a><div class="small muted">%s</div></div></td>'
            '<td data-label="الوصف">%s</td>'
            '<td data-label="النوع">%s</td>'
            '<td data-label="التصنيف">%s</td>'
            '<td data-label="الوسوم">%s</td>'
            "</tr>" % (esc(e["name"]), esc(search), e["type"], esc(e["cat"]), e["price"] or "", e["ar"], e["api"],
                       e["added"], order, logo, e["url"], esc(e["name"]), esc(e["type_ar"]),
                       esc(e["desc"]), esc(e["type_ar"]), esc(e["cat"]), tags))

    body = '<section class="section">'
    body += '<h2><span class="ico">%s</span>جدول الأدوات الموحّد</h2>' % icon("list-search")
    body += '<p class="lede">كل الأدوات في مكان واحد: %d أداة ذكاء اصطناعي، %d أداة سيبرانية من درع، و%d تطبيق مصادقة ثنائية. ابحث، فلتر، ورتّب — كله في المتصفح بلا سيرفر.</p>' % (
        len(tools["tools"]), len(cyber.DAR3), len(twofa["apps"]))
    body += '<div id="toolsApp">'
    body += '<div class="controls"><div class="search-box">%s<input id="tq" type="search" placeholder="ابحث باسم الأداة أو وصفها…" aria-label="بحث في الأدوات" autocomplete="off"></div>' % ('<span class="ico">%s</span>' % icon("search"))
    body += '<select id="tsort" class="chip" aria-label="ترتيب" style="padding:.5rem .8rem">'
    body += '<option value="def">الترتيب الافتراضي</option><option value="az">أبجدي</option><option value="new">الأحدث إضافة</option><option value="free">المجاني أولاً</option>'
    body += "</select>"
    body += '<button class="chip" id="treset" type="button">مسح الفلاتر</button></div>'
    body += '<div class="controls" id="ttype" role="group" aria-label="نوع الأداة">'
    body += '<button class="chip" type="button" data-value="" aria-pressed="true">كل الأنواع</button>'
    body += '<button class="chip" type="button" data-value="ai" aria-pressed="false">ذكاء اصطناعي</button>'
    body += '<button class="chip" type="button" data-value="cyber" aria-pressed="false">أمن سيبراني</button>'
    body += '<button class="chip" type="button" data-value="2fa" aria-pressed="false">مصادقة ثنائية</button>'
    body += "</div>"
    body += '<div class="controls" id="tprice" role="group" aria-label="السعر">'
    body += '<button class="chip" type="button" data-value="" aria-pressed="true">كل الأسعار</button>'
    body += '<button class="chip" type="button" data-value="free" aria-pressed="false">مجاني</button>'
    body += '<button class="chip" type="button" data-value="freemium" aria-pressed="false">مجاني/مدفوع</button>'
    body += '<button class="chip" type="button" data-value="paid" aria-pressed="false">مدفوع</button>'
    body += "</div>"
    body += '<div class="controls" id="tflags" role="group" aria-label="خصائص">'
    body += '<button class="chip" type="button" data-value="" aria-pressed="true">كل الأدوات</button>'
    body += '<button class="chip" type="button" data-value="ar" aria-pressed="false">يدعم العربية</button>'
    body += '<button class="chip" type="button" data-value="api" aria-pressed="false">فيه API</button>'
    body += "</div>"
    body += '<div class="controls" id="tcat" role="group" aria-label="التصنيف" style="gap:.35rem"></div>'
    body += '<div class="count" id="tcount"></div>'
    body += '<div class="table-wrap"><table><thead><tr><th>الأداة</th><th>الوصف</th><th>النوع</th><th>التصنيف</th><th>الوسوم</th></tr></thead><tbody id="tbody">'
    body += "".join(rows)
    body += "</tbody></table></div>"
    body += '<div class="empty" id="tempty" hidden>مفيش أداة مطابقة. جرّب كلمة أقصر، أو امسح الفلاتر.</div>'
    body += "</div>"
    body += C.note("عن الجدول", p("الوسوم: مجاني / مجاني-مدفوع / مدفوع، و«عربي» معناه دعم عملي للعربية، و«API» معناه تقدر توصله من كود أو أتمتة. كل اللينكات بتفتح في تاب جديد، واللوجوهات محفوظة محليًا."))
    body += "</section>"

    hero = hero_block(1, "الدليل الرابع", "جدول الأدوات الموحّد",
                      "بحث وفلترة في كل الأدوات: %d أداة ذكاء اصطناعي، وأدوات درع السيبرانية، وتطبيقات المصادقة الثنائية — في جدول واحد." % (len(tools["tools"]) + len(cyber.DAR3) + len(twofa["apps"])),
                      [("list-search", "%d أداة" % (len(tools["tools"]) + len(cyber.DAR3) + len(twofa["apps"]))),
                       ("filter", "فلترة بالنوع والسعر"), ("world", "بحث عربي"),
                       ("device-mobile", "يعمل على الموبايل")],
                      ART_TOOLS, "list-search")
    toc = [{"id": "main", "title": "الجدول"}]
    return page("جدول الأدوات الموحّد — %s" % BRAND_AR,
                "جدول واحد لكل الأدوات: 153 أداة ذكاء اصطناعي، وأدوات درع السيبرانية، وتطبيقات المصادقة الثنائية، ببحث وفلترة بلوجو كل أداة.",
                1, "tools/", hero, [], body, "tools/")


def build_catalog(cat):
    out = []
    for c in cat:
        d = c.get("d") or ""
        logo = "svc-%s.png" % slug(d)
        out.append({"n": c["n"], "d": d, "t": c.get("t") or [], "u": c.get("u") or ("https://" + d),
                    "logo": logo if os.path.exists(os.path.join(LOGO_DIR, logo)) else None})
    with open(os.path.join(ROOT, "data", "catalog.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
    return len(out)


def build_misc():
    # .nojekyll
    open(os.path.join(ROOT, ".nojekyll"), "w").close()
    # dar3 logo svg
    dar3 = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" width="32" height="32">'
            '<path d="M16 3l10 4v9c0 6.5-4.2 11.2-10 13-5.8-1.8-10-6.5-10-13V7z" fill="#0f2740"/>'
            '<path d="M16 8l6 2.4v5.8c0 4-2.5 6.9-6 8.1-3.5-1.2-6-4.1-6-8.1v-5.8z" fill="#12b5a5"/></svg>')
    open(os.path.join(ROOT, "assets", "img", "logo-dar3.svg"), "w", encoding="utf-8").write(dar3)
    # robots + sitemap
    open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8").write(
        "User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n" % SITE)
    urls = ["", "cyber/", "twofa/", "ai/", "tools/"]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sm.append("<url><loc>%s/%s</loc><lastmod>%s</lastmod></url>" % (SITE, u, TODAY))
    sm.append("</urlset>")
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(sm))
    # 404
    hero = hero_block(0, "صفحة مش موجودة", "الصفحة مش موجودة (404)",
                      "يمكن اللينك قديم أو فيه حرف غلط. من هنا تقدر ترجع لأي دليل.",
                      [("home", "الرئيسية"), ("book", "٤ أدلة")], ART_TOOLS, "info-circle")
    content = '<section class="section"><div class="grid cols-2">'
    for href, t, d in [("index.html", "الرئيسية", "نقطة البداية"),
                       ("cyber/", "دليل الأمن السيبراني", "١٠ أقسام"),
                       ("twofa/", "دليل المصادقة الثنائية", "كتالوج الخدمات"),
                       ("ai/", "دليل الذكاء الاصطناعي", "برومبت ووكلاء وأتمتة"),
                       ("tools/", "جدول الأدوات", "كل الأدوات في مكان واحد")]:
        content += '<article class="card guide-card"><h3>%s</h3><p class="small">%s</p><a class="gc-link" href="%s">افتح %s</a></article>' % (esc(t), esc(d), href, icon("arrow-left"))
    content += "</div></section>"
    open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8").write(
        page("صفحة غير موجودة — %s" % BRAND_AR, "الصفحة غير موجودة.", 0, "404.html", hero, [], content, ""))
    # README
    readme = """# أدلة التكنولوجيون المصريون — Egyptian Technologists Guides

موقع ثابت (GitHub Pages) بأربعة أدلة عربية:

- `cyber/` — دليل الأمن السيبراني: المصطلحات، التهديدات، حماية الحساب، كلمات المرور، النسخ الاحتياطي، الواي فاي، التصيّد، أمان الموبايل، حماية الشركات الصغيرة، وأدوات درع.
- `twofa/` — دليل المصادقة الثنائية: المقارنة، التطبيقات، خطوات التفعيل، كتالوج الخدمات.
- `ai/` — دليل الذكاء الاصطناعي: البرومبت، الوكلاء، الأتمتة، ومكتبة الأدوات.
- `tools/` — جدول الأدوات الموحّد ببحث وفلترة.

## البناء

```bash
python3 build/build.py      # يولّد كل صفحات HTML و data/catalog.json
python3 build/fetch_logos.py  # (اختياري) يعيد تنزيل لوجوهات الأدوات والخدمات
```

- الهوية: ألوان وخط التكنولوجيون المصريون (Tajawal، `#0d6e5a`)، واللوجو الرسمي في `assets/img/logo-et.png`.
- كل اللوجوهات محفوظة محليًا في `assets/logos/` وقت البناء — مفيش أي طلب لوجو وقت التشغيل.
- أيقونات الأقسام: Tabler Icons (MIT).
- الكتالوج: مشروع 2factorauth (MIT).
"""
    open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8").write(readme)


def main():
    # تنبيه: صفحة tools/ المنشورة أُنتجت بمولّد أحدث (235 أداة + تبويبات + جماهير) وليست من build_tools هنا.
    # تشغيل هذا الملف يستبدل tools/index.html بنسخة الجدول القديمة. لا تشغّله قبل مزامنة مولّد الأدوات.
    # صفحة osint/ تُبنى منفصلة: python3 build/osint_page.py
    tools, twofa, cat = load()
    pages = {
        "index.html": build_home(tools, twofa, cat),
        "cyber/index.html": build_cyber(),
        "twofa/index.html": build_twofa(twofa, cat),
        "ai/index.html": build_ai(tools),
        "tools/index.html": build_tools(tools, twofa),
    }
    for path, html in pages.items():
        full = os.path.join(ROOT, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        open(full, "w", encoding="utf-8").write(html)
        print("wrote", path, len(html), "bytes")
    print("catalog entries", build_catalog(cat))
    build_misc()
    print("done")


if __name__ == "__main__":
    main()
