# -*- coding: utf-8 -*-
"""يبني صفحة /osint/ — منهجية الاستخبارات مفتوحة المصدر.

صفحة مستقلة تُبنى بنفس هيكل الموقع (page() من build.py) ونفس الهوية،
ولا تمسّ أي صفحة أخرى. شغّلها كده:

    python3 build/osint_page.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import build as B
from common import icon, esc, note, warn, table

ROOT = B.ROOT
SITE = B.SITE

EXTRA_CSS = """<style>
.oh-wrap{background:radial-gradient(900px 320px at 82% -10%,rgba(201,162,74,.20),transparent 62%),linear-gradient(140deg,#0a1220 0%,#0e1729 52%,#131a2b 100%);color:#eef2f8;border-bottom:2px solid #c9a24a}
.oh-in{max-width:1180px;margin:0 auto;padding:clamp(1.6rem,4vw,2.8rem) 1rem;display:grid;grid-template-columns:1fr auto;gap:1.4rem;align-items:center}
.oh-txt{min-width:0}
.oh-art{display:flex;align-items:center;justify-content:center}
.oh-art svg{width:100%;max-width:200px;height:auto}
@media(max-width:820px){.oh-in{grid-template-columns:1fr}.oh-art{display:none}}
.oh-eyebrow svg{width:15px;height:15px}
.oh-eyebrow{display:inline-flex;align-items:center;gap:.45rem;font-size:.78rem;color:#d9b563;border:1px solid rgba(201,162,74,.45);border-radius:999px;padding:.22rem .8rem;margin:0 0 .9rem;font-weight:700}
.oh-wrap h1{color:#fff;font-size:clamp(1.6rem,3.4vw,2.3rem);margin:0 0 .7rem;line-height:1.3}
.oh-lede{color:#c7d2e4;font-size:clamp(1rem,2.2vw,1.14rem);max-width:64ch;margin:0 0 1.1rem}
.oh-chips{display:flex;flex-wrap:wrap;gap:.45rem;list-style:none;padding:0;margin:0}
.oh-chips li{font-size:.79rem;color:#e8edf6;background:rgba(255,255,255,.06);border:1px solid rgba(201,162,74,.35);border-radius:999px;padding:.2rem .7rem;margin:0}
.flow{display:grid;grid-template-columns:repeat(5,1fr);gap:.55rem;margin:1rem 0 1.2rem;counter-reset:fl}
.flow .fl{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:.75rem .85rem;box-shadow:var(--shadow-sm);counter-increment:fl}
.flow .fl::before{content:counter(fl);display:inline-flex;align-items:center;justify-content:center;width:1.5rem;height:1.5rem;border-radius:50%;background:var(--brand-soft);color:var(--brand-ink);font-weight:800;font-size:.8rem;margin-bottom:.35rem}
.flow .fl b{display:block;font-size:.95rem;margin-bottom:.2rem}
.flow .fl span{font-size:.82rem;color:var(--muted);line-height:1.7;display:block}
@media(max-width:900px){.flow{grid-template-columns:repeat(2,1fr)}}
@media(max-width:560px){.flow{grid-template-columns:1fr}}
.soon svg{width:16px;height:16px}
.soon{display:flex;width:fit-content;margin-inline-end:auto;align-items:center;gap:.45rem;font-weight:800;font-size:.82rem;color:#8a5a10;background:#fdf3e3;border:1px solid #e8c98a;border-radius:999px;padding:.32rem .9rem;margin:.2rem 0 .9rem}
html[data-theme="dark"] .soon{color:#e0b25a;background:#2a2114;border-color:#4a3a1c}
.cta{display:flex;flex-wrap:wrap;gap:.6rem;margin:1rem 0 .4rem;padding:0;list-style:none}
.cta li{margin:0}
.cta a{display:inline-flex;align-items:center;gap:.5rem;font-weight:700;font-size:.95rem;padding:.6rem 1.1rem;border-radius:12px;border:1px solid var(--brand);color:var(--brand);background:var(--card);text-decoration:none}
.cta a:hover{background:var(--brand-soft);text-decoration:none}
.cta a.primary{background:var(--brand);color:#fff}
.cta a.primary:hover{background:var(--brand-2);color:#fff}
.cta a svg{width:18px;height:18px}
.mono{direction:ltr;display:inline-block;font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:.88em}
@media print{
 .oh-wrap{background:#fff!important;color:#000!important;border-bottom:2px solid #000}
 .oh-wrap h1,.oh-lede,.oh-eyebrow,.oh-chips li{color:#000!important}
 .oh-eyebrow,.oh-chips li{border-color:#888!important;background:#fff!important}
 .flow .fl{break-inside:avoid}
}
</style>"""

ART = """<svg viewBox="0 0 240 240" fill="none" xmlns="http://www.w3.org/2000/svg" role="img">
<circle cx="120" cy="120" r="112" stroke="#d9b563" stroke-opacity=".2" stroke-width="1.5"/>
<circle cx="120" cy="120" r="88" stroke="#d9b563" stroke-opacity=".32" stroke-width="1.5" stroke-dasharray="3 6"/>
<circle cx="120" cy="120" r="62" fill="#d9b563" fill-opacity=".07" stroke="#d9b563" stroke-width="2"/>
<path d="M120 84c26 0 46 16 58 36-12 20-32 36-58 36s-46-16-58-36c12-20 32-36 58-36z" stroke="#e6c987" stroke-width="2.5"/>
<circle cx="120" cy="120" r="18" fill="#d9b563" fill-opacity=".22" stroke="#e6c987" stroke-width="2.5"/>
<circle cx="120" cy="120" r="7" fill="#e6c987"/>
<g stroke="#d9b563" stroke-opacity=".55" stroke-width="2" stroke-linecap="round">
<path d="M120 10v12M120 218v12M10 120h12M218 120h12"/>
</g>
<g fill="#d9b563" fill-opacity=".45">
<circle cx="120" cy="52" r="3"/><circle cx="188" cy="120" r="3"/><circle cx="120" cy="188" r="3"/><circle cx="52" cy="120" r="3"/>
</g>
</svg>"""

HERO = """<section class="oh-wrap">
  <div class="oh-in">
    <div class="oh-txt">
      <p class="oh-eyebrow">%sاستخبارات مفتوحة المصدر · منهجية وتنفيذ</p>
      <h1>منهجية الاستخبارات مفتوحة المصدر</h1>
      <p class="oh-lede">من البيانات الخام إلى تقييم الاستخبارات: جمع، معالجة، ربط، تحليل، وتوظيف الذكاء الاصطناعي في بناء التقارير.</p>
      <ul class="oh-chips">
        <li>جمع · معالجة · ربط · تحليل</li>
        <li>تشغيل محلي على GPU</li>
        <li>بيئة معزولة بلا إنترنت</li>
        <li>قدرات فحص وتقييم</li>
      </ul>
    </div>
    <div class="oh-art" aria-hidden="true">%s</div>
  </div>
</section>""" % (icon("eye"), ART)


def sec(id_, title, ico, body, lede=""):
    out = ['<section class="section" id="%s">' % id_]
    out.append('<h2><span class="ico">%s</span>%s</h2>' % (icon(ico), esc(title)))
    if lede:
        out.append('<p class="lede">%s</p>' % lede)
    out.append(body)
    out.append("</section>")
    return "".join(out)


# ------------------------------------------------------------------ 1. المنهجية
FLOW = [
    ("الجمع", "استخراج من مصادر متاحة للجميع: الويب، النطاقات، السجلات العامة، الحسابات العامة، والملفات المكشوفة."),
    ("المعالجة", "تنظيف وتوحيد: إزالة التكرار، ضبط الصيغ والتواريخ، وتثبيت مرجع لكل معلومة."),
    ("الربط", "تجميع المعلومة في صورة واحدة: نطاق، بريد، حساب، عنوان، منظمة، وعلاقة كل واحد بالآخر."),
    ("التحليل", "قراءة الأنماط وتقييم الثقة: ما هو مؤكد، ما هو محتمل، وما يحتاج تحققًا قبل استخدامه."),
    ("التقرير", "تقييم مكتوب بلغة واضحة، مع توصية قابلة للتنفيذ وحدود صريحة لما لم يُثبت."),
]

OVERVIEW = (
    '<p>الاستخبارات مفتوحة المصدر ليست مجموعة أدوات متفرقة، بل سلسلة متصلة تبدأ من بيانات خام متاحة وتنتهي بتقييم يمكن الاعتماد عليه في قرار. '
    'هذه الصفحة تجمع البنية التي بُنيت حول هذه السلسلة، والقدرات التي تعمل عليها، والمسار التدريبي المرتبط بها.</p>'
    '<div class="flow">' + "".join(
        '<div class="fl"><b>%s</b><span>%s</span></div>' % (esc(t), esc(d)) for t, d in FLOW) + "</div>"
    '<p class="small muted">كل خطوة تُغذّي التي بعدها: جمع بلا معالجة ينتج ضجيجًا، وربط بلا تحليل ينتج رسمًا بلا معنى، وتحليل بلا تقرير لا يُغيّر قرارًا.</p>'
    + note("نطاق هذه الصفحة",
           "<p>الصفحة تصف المنهجية والبنية والقدرات ومسارًا تدريبيًا مرتبطًا بها. لا تعرض بيانات عملاء ولا نتائج مشروعات، ولا تنشر أسماء جهات أو أرقامًا غير مؤكدة.</p>")
)

# ------------------------------------------------------------------ 2. البنية
ARCH_ITEMS = [
    ("دراسة المشروعات المرجعية: SpiderFoot وMaltego",
     "<p>بداية العمل كانت قراءة وتحليل مشروعين معروفين في المجال: نموذج البيانات، طريقة تدفّق الوحدات (Modules)، وأسلوب عرض النتائج والربط بين الكيانات. "
     "الهدف كان فهم الأنماط المتكررة وأين تتعثر، ثم تصميم بنية تناسب التشغيل المحلي الكامل، لا نسخ واجهة.</p>"),
    ("البنية الأساسية (Core Architecture)",
     "<p>تصميم وتنفيذ النواة: تحديد مسؤولية كل طبقة، واجهة موحّدة بين الوحدات والمخزن، جدولة تشغيل المهام، وحدود واضحة بين الجمع والمعالجة والتحليل. "
     "النواة هي الجزء الذي يحدد هل النظام يتحمل التشغيل اليومي أم لا.</p>"),
    ("الوحدات (Modules)",
     "<p>كل وحدة تتولى مصدرًا أو نوع بيانات واحدًا، تُفعَّل أو تُعطَّل باستقلال، وتُخرج نتيجتها بصيغة موحّدة، حتى يمكن ربطها بغيرها دون كود خاص لكل حالة. "
     "إضافة مصدر جديد تصبح إضافة وحدة، لا تعديلًا في النظام كله.</p>"),
    ("الحاويات (Containers)",
     "<p>كل خدمة داخل حاوية مستقلة بحدود موارد محددة: معالج، ذاكرة، وتخزين. هذا ما يجعل تشغيل المنصة كاملة ممكنًا على جهاز واحد أو سيرفر محلي، "
     "ويمنع مكوّنًا واحدًا من استهلاك موارد الباقي، ويسهّل إعادة التشغيل عند تعطل جزء.</p>"),
    ("الموصّلات (Connectors)",
     "<p>طبقة تربط المكوّنات ببعضها: مصادر البيانات، المخزن، النماذج المحلية، وواجهة الاستخدام. كل موصّل بعقد واضح للمدخلات والمخرجات، "
     "فيبقى استبدال أي جزء ممكنًا دون إعادة بناء الباقي.</p>"),
    ("بيئة محلية متكاملة",
     "<p>التجميع النهائي: المنصة تعمل كوحدة واحدة على عتاد محلي، بلا اعتماد على خدمات خارجية في التشغيل اليومي، "
     "من لحظة دخول البيانات حتى خروج التقرير.</p>"),
]

ARCHITECTURE = (
    '<div class="grid cols-2">' + "".join(
        '<article class="card"><h3>%s</h3>%s</article>' % (esc(t), b) for t, b in ARCH_ITEMS) + "</div>"
    + note("دور الوكلاء الذكية في التنفيذ",
           "<p>استُخدمت الوكلاء الذكية (AI Agents) كمساعد في تطوير الواجهات ولوحات التحكم. أما البنية المعمارية ومكونات التشغيل فصُمّمت ونُفّذت بشكل مستقل. "
           "الفرق جوهري: الواجهة أسرع ما يُبنى، والبنية هي ما يحدد هل النظام يصلح للتشغيل أم لا.</p>")
)

# ------------------------------------------------------------------ 3. الذكاء الاصطناعي المحلي
LOCAL_TABLE = table(
    ["المكوّن", "الدور في البنية"],
    [
        ("Open WebUI", "واجهة تشغيل النماذج وإدارة المحادثات والمستخدمين داخل الشبكة المحلية."),
        ("Ollama", "تشغيل النماذج المفتوحة المصدر وإدارتها محليًا، وتحميل النموذج عند الطلب."),
        ("Qwen", "نماذج مفتوحة تُستخدم للمهام اللغوية داخل المنصة: تلخيص، استخراج، ومساعدة في صياغة التقارير."),
        ("GPUs (on-prem / edge)", "تسريع التشغيل محليًا بدل الاعتماد على السحابة."),
    ],
    cls="tools-table",
)

LOCAL_CARDS = [
    ("إدارة النماذج", "توزيع النماذج على الحاويات حسب احتياج كل حاوية: نموذج أصغر لمهام التصنيف والاستخراج، ونموذج أكبر للمهام التي تحتاج فهمًا أعمق."),
    ("توزيع الاستخدام", "تحديد أي حاوية تستخدم أي نموذج وبأي حد، حتى لا يسحب مكوّن واحد موارد بقية المكونات."),
    ("تحسين الموارد والرام", "ضبط عدد النماذج المحمّلة في وقت واحد وحجم السياق، وتحرير الذاكرة عند عدم الاستخدام، لأن الرام هي العنصر الذي يحدد سعة التشغيل الفعلية."),
    ("الاستثمار في العتاد", "الاعتماد على GPUs مملوكة (on-prem أو edge) بدل ساعات سحابية، ما يجعل تكلفة التشغيل ثابتة وقابلة للتخطيط."),
]

LOCAL_AI = (
    '<p>تشغيل النماذج داخل نفس البيئة المعزولة، بدل إرسال البيانات إلى خدمة خارجية. المكوّنات الثلاثة المستخدمة هنا مفتوحة المصدر، وتعمل داخل نفس حدود الحاويات.</p>'
    + LOCAL_TABLE
    + '<div class="grid cols-2">' + "".join(
        '<article class="card"><h3>%s</h3><p class="small">%s</p></article>' % (esc(t), esc(d)) for t, d in LOCAL_CARDS) + "</div>"
)

# ------------------------------------------------------------------ 4. القدرات
CAPS = [
    ("scan", "تحليل سطح الهجوم (Attack Surface)",
     "تحديد ما هو مكشوف فعلًا: نطاقات فرعية، خدمات، منافذ، صفحات، وحسابات مرتبطة، بدل الاعتماد على تصور داخلي قد يكون قديمًا."),
    ("bug", "اكتشاف الثغرات",
     "فحص الإعدادات والاعتماديات والمكوّنات المعروفة، وترتيب النتائج بحسب الأثر الفعلي لا بحسب سهولة الاكتشاف."),
    ("shield-exclamation", "محاكاة اختبار الاختراق",
     "تنفيذ سيناريوهات هجوم مضبوطة على أصول مصرّح بها، لقياس ما يمكن أن يحدث فعلًا لا ما يُفترض أنه ممكن."),
    ("file-search", "مراجعة الكود المصدري (Source Code Review)",
     "قراءة الكود بحثًا عن أنماط الخطر: تعامل غير آمن مع المدخلات، أسرار مسرّبة داخل المستودع، وأخطاء في الصلاحيات."),
    ("checklist", "تقييم التوافق مع OWASP وضوابط الأمان",
     "قياس الإعدادات والممارسات على مراجع معروفة (OWASP وضوابط الأمان)، وتحديد الفجوات وترتيبها."),
    ("chart-bar", "تقارير فنية وتوصيات معالجة",
     "تقرير يفصل المؤكد عن المحتمل، مع خطوة معالجة (Mitigation) لكل نتيجة وأولوية تنفيذ واضحة."),
]

CAPABILITIES = (
    '<div class="grid cols-3">' + "".join(
        '<article class="card"><span class="gc-ico">%s</span><h3>%s</h3><p class="small">%s</p></article>'
        % (icon(i), esc(t), esc(d)) for i, t, d in CAPS) + "</div>"
    + note("نطاق الاستخدام",
           "<p>الفحص والاختبار يُنفّذان على أصول يملكها المستخدم أو لديه تفويض صريح بفحصها. القدرات نفسها لا تُستخدم على جهة ثالثة بلا إذنها.</p>")
)

# ------------------------------------------------------------------ 5. لماذا محلي
ONPREM = [
    ("lock", "خصوصية البيانات", "ما يُجمع وما يُحلَّل يبقى داخل الشبكة. لا تُرسل بيانات إلى خدمة خارجية، ولا تُستخدم في تدريب نموذج لا تملكه."),
    ("world", "صفر اعتماد على الإنترنت", "المنصة تعمل بلا اتصال. انقطاع الشبكة لا يوقف العمل، ولا يتحول إلى عذر لتأجيل التحليل."),
    ("credit-card", "تكلفة تشغيل ثابتة", "استثمار في العتاد مرة واحدة، مقابل تكلفة تشغيل يمكن توقعها. لا فاتورة شهرية تتغير مع حجم الاستخدام."),
    ("puzzle", "تحكم كامل في النماذج", "اختيار النماذج وإصداراتها، وضبط سلوكها، وتحديثها في الوقت الذي يناسب العمل، لا في الوقت الذي يقرره مزوّد خارجي."),
]

WHY_ONPREM = (
    '<div class="grid cols-2">' + "".join(
        '<article class="card"><span class="gc-ico">%s</span><h3>%s</h3><p class="small">%s</p></article>'
        % (icon(i), esc(t), esc(d)) for i, t, d in ONPREM) + "</div>"
    + note("المقابل، بصراحة",
           "<p>التشغيل المحلي يحتاج عتادًا مبدئيًا مناسبًا، وصيانة دورية للنماذج والحاويات، ومسؤولية داخلية لتحديث الأمان. "
           "هذا الخيار مناسب لمن تكون بياناته أهم عنده من سرعة البدء، ويحتاج حساب تكلفة صريحًا قبل الشراء.</p>")
)

# ------------------------------------------------------------------ 6. المسار التدريبي
COURSE = [
    ("school", "محاضرات", "شرح المنهجية خطوة بخطوة: الجمع، المعالجة، الربط، التحليل، وكتابة التقرير."),
    ("puzzle", "أدوات", "تعامل عملي مع الأدوات المستخدمة في كل مرحلة، على بيئة مُعدّة مسبقًا لا على تجهيز فردي."),
    ("shield-lock", "معامل افتراضية", "تمارين على أهداف افتراضية داخل معمل معزول، بلا أي مساس بأنظمة حقيقية."),
    ("checklist", "اختبار تحديد مستوى تقني", "قياس مبدئي قبل البدء، لتوجيه المشارك إلى المستوى المناسب وضمان أن المخرجات عملية لا نظرية."),
]

TRAINING = (
    '<p class="soon">%sالتفاصيل قريبًا — يناير ٢٠٢٦</p>' % icon("clock")
    + '<p>المسار مبني على نفس البنية الموصوفة فوق: شرح، ثم تطبيق على أدوات حقيقية، ثم معمل افتراضي، ثم قياس مستوى قبل البدء.</p>'
    + '<div class="grid cols-2">' + "".join(
        '<article class="card"><span class="gc-ico">%s</span><h3>%s</h3><p class="small">%s</p></article>'
        % (icon(i), esc(t), esc(d)) for i, t, d in COURSE) + "</div>"
    + '<p class="small muted">تُعلن التفاصيل والمواعيد عند اكتمالها. لا تُنشر على هذه الصفحة أسعار ولا مواعيد نهائية.</p>'
)

# ------------------------------------------------------------------ 7. روابط
LINKS = (
    '<p>ابدأ من الموقع الرسمي، أو من دليل الأدوات وقائمة المراجعة داخل نفس الموقع.</p>'
    '<ul class="cta">'
    '<li><a class="primary" href="https://horus360i.com/" target="_blank" rel="noopener noreferrer">%sموقع الشركة — horus360i.com</a></li>'
    '<li><a href="../tools/">%sدليل الأدوات</a></li>'
    '<li><a href="../ai-site-checklist/">%sقائمة المراجعة (Checklist)</a></li>'
    '</ul>' % (icon("external-link"), icon("list-search"), icon("checklist"))
    + '<p class="small muted">دليل الأدوات يجمع الأدوات في ١١ قسمًا مع تفاصيل التسطيب والرخصة والبدائل. وقائمة المراجعة تفاعلية لموقع مبني بالذكاء الاصطناعي: أمان، أداء، SEO، إمكانية وصول، وامتثال.</p>'
)


def build():
    toc = [
        {"id": "overview", "title": "المنهجية"},
        {"id": "architecture", "title": "إعادة هندسة الأنظمة"},
        {"id": "local-ai", "title": "الذكاء الاصطناعي المحلي"},
        {"id": "capabilities", "title": "القدرات"},
        {"id": "onprem", "title": "لماذا محلي (on-prem)"},
        {"id": "course", "title": "المسار التدريبي"},
        {"id": "links", "title": "روابط وبداية"},
    ]
    content = (
        sec("overview", "المنهجية في سلسلة واحدة", "world", OVERVIEW,
            "المنهجية تبدأ من البيانات الخام وتنتهي بتقييم. الترتيب هو ما يصنع الفرق، لا الأداة المستخدمة في أي خطوة.")
        + sec("architecture", "إعادة هندسة أنظمة OSINT القديمة", "puzzle", ARCHITECTURE,
              "بدلًا من ترقيع أدوات متفرقة، بدأت إعادة الهندسة (Architecture Revamping) من دراسة مشروعات مفتوحة المصدر راسخة، ثم إعادة تصميم المكوّنات وتنفيذها كبيئة واحدة تعمل محليًا.")
        + sec("local-ai", "الذكاء الاصطناعي المحلي والتشغيل بلا إنترنت", "brain", LOCAL_AI,
              "النماذج تعمل داخل نفس البيئة، على عتاد محلي، بلا إرسال بيانات إلى خارج الشبكة.")
        + sec("capabilities", "القدرات", "shield-check", CAPABILITIES,
              "ما تنتجه البنية عمليًا: من تحديد سطح الهجوم حتى تقرير فيه توصية معالجة لكل نتيجة.")
        + sec("onprem", "لماذا محلي (on-prem)؟", "lock", WHY_ONPREM,
              "أربعة أسباب عملية، ومقابلها الذي يجب حسابه قبل القرار.")
        + sec("course", "المسار التدريبي المرتبط", "school", TRAINING,
              "مسار تدريبي على نفس المنهجية والبنية، بمخرجات عملية لا شرحًا نظريًا.")
        + sec("links", "روابط وبداية", "link", LINKS)
    )
    html = B.page(
        "منهجية الاستخبارات مفتوحة المصدر (OSINT) — %s" % B.BRAND_AR,
        "منهجية عملية للاستخبارات مفتوحة المصدر: إعادة هندسة أنظمة OSINT، تشغيل الذكاء الاصطناعي محليًا على GPU بلا إنترنت، قدرات الفحص والتحليل، ومسار تدريبي بمعامل افتراضية.",
        1, "osint/", HERO, toc, content, "osint/", EXTRA_CSS,
    )
    out = os.path.join(ROOT, "osint", "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote osint/index.html", len(html), "chars")


if __name__ == "__main__":
    build()
