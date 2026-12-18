"""Shared HTML helpers for the guides build."""
import html as _html
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ICONS = os.path.join(ROOT, "assets", "icons")

_cache = {}


def esc(s):
    return _html.escape(str(s), quote=True)


def icon(name, cls=""):
    """Inline a Tabler outline SVG (downloaded at build time)."""
    if name not in _cache:
        p = os.path.join(ICONS, name + ".svg")
        if os.path.exists(p):
            raw = open(p, encoding="utf-8").read()
            start = raw.find("<svg")
            end = raw.find("</svg>") + 6
            body = raw[start:end]
            # strip width/height/class so CSS controls size
            for attr in ('width="24"', 'height="24"', 'class="icon icon-tabler icons-tabler-outline icon-tabler-' + name + '"'):
                body = body.replace(attr, "")
            _cache[name] = body
        else:
            _cache[name] = ""
    svg = _cache[name]
    if not svg:
        return ""
    if cls:
        svg = svg.replace("<svg", '<svg class="%s"' % cls, 1)
    return svg


def section(id_, title, icon_name, body, intro=""):
    return dict(id=id_, title=title, icon=icon_name, intro=intro, body=body)


def h3(text, icon_name="", id_=None):
    ico = icon(icon_name) if icon_name else ""
    anchor = ' id="%s"' % id_ if id_ else ""
    return '<h3%s>%s%s</h3>' % (anchor, ico, esc(text))


def p(text):
    return "<p>%s</p>" % text


def ul(items):
    return "<ul>%s</ul>" % "".join("<li>%s</li>" % i for i in items)


def ol(items):
    return "<ol>%s</ol>" % "".join("<li>%s</li>" % i for i in items)


def note(title, body, kind="note"):
    t = "<h4>%s</h4>" % title if title else ""
    return '<div class="%s">%s%s</div>' % (kind, t, body)


def warn(title, body):
    return note(title, body, "warn")


def table(headers, rows, cls="", first_is_name=False):
    head = "".join("<th>%s</th>" % h for h in headers)
    out = []
    for r in rows:
        cells = []
        for i, c in enumerate(r):
            if i == 0 and first_is_name:
                cells.append('<td class="name-cell" data-label="%s">%s</td>' % (esc(headers[i]), c))
            else:
                cells.append('<td data-label="%s">%s</td>' % (esc(headers[i]), c))
        out.append("<tr>%s</tr>" % "".join(cells))
    return '<div class="table-wrap"><table class="%s"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (cls, head, "".join(out))


def acc(summary, body, open_=False):
    return '<details class="acc"%s><summary>%s</summary><div class="acc-body">%s</div></details>' % (" open" if open_ else "", summary, body)


def logo_tag(logo, name, size=38):
    if logo:
        return '<span class="logo"><img src="%s" alt="" width="26" height="26" loading="lazy"></span>' % logo
    letter = (name or "?").strip()[:1]
    return '<span class="logo fallback" aria-hidden="true">%s</span>' % esc(letter)


def tool_card(name, desc, logo, href, tags=(), extra=""):
    t = "".join('<span class="tag %s">%s</span>' % (k, v) for k, v in tags)
    link = '<a href="%s" target="_blank" rel="noopener noreferrer">%s</a>' % (href, esc(name)) if href else esc(name)
    return ('<article class="tool">%s<div class="t-body"><h3 class="t-name">%s</h3>'
            '<p class="t-desc">%s</p>%s<div class="t-foot">%s</div></div></article>'
            % (logo_tag(logo, name), link, desc, extra, t))


def card(title, body, icon_name="", cls=""):
    ico = '<span class="gc-ico">%s</span>' % icon(icon_name) if icon_name else ""
    return '<article class="card %s">%s<h3>%s</h3>%s</article>' % (cls, ico, esc(title), body)


def grid(items, cls="auto"):
    return '<div class="grid %s">%s</div>' % (cls, "".join(items))
