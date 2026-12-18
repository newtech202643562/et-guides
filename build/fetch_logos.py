#!/usr/bin/env python3
"""Download real favicons at build time into assets/logos (no runtime logo requests)."""
import json, os, re, sys, io, hashlib
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlparse
from urllib.request import Request, urlopen

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOGOS = os.path.join(ROOT, "assets", "logos")
os.makedirs(LOGOS, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126 Safari/537.36"}


def slug(s):
    s = re.sub(r"[^a-z0-9]+", "-", (s or "").lower()).strip("-")
    return s[:60] or hashlib.md5((s or "").encode()).hexdigest()[:10]


def fetch(url, timeout=15):
    req = Request(url, headers=UA)
    with urlopen(req, timeout=timeout) as r:
        return r.read()


def to_png(data):
    """Return PNG bytes (converting ICO when needed) or None."""
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        return data
    if data[:4] == b"\x00\x00\x01\x00" or data[:4] == b"\x00\x00\x02\x00":
        try:
            from PIL import Image
            im = Image.open(io.BytesIO(data)).convert("RGBA")
            out = io.BytesIO()
            im.save(out, "PNG")
            return out.getvalue()
        except Exception:
            return None
    if data[:6] in (b"GIF87a", b"GIF89a"):
        try:
            from PIL import Image
            im = Image.open(io.BytesIO(data)).convert("RGBA")
            out = io.BytesIO()
            im.save(out, "PNG")
            return out.getvalue()
        except Exception:
            return None
    return None


def grab(job):
    name, domain = job
    path = os.path.join(LOGOS, name + ".png")
    if os.path.exists(path) and os.path.getsize(path) > 250:
        return (name, "cached", os.path.getsize(path))
    for url in (
        "https://www.google.com/s2/favicons?domain=%s&sz=64" % domain,
        "https://icons.duckduckgo.com/ip3/%s.ico" % domain,
        "https://%s/favicon.ico" % domain,
    ):
        try:
            data = fetch(url)
        except Exception:
            continue
        png = to_png(data)
        if png and len(png) > 250:
            with open(path, "wb") as f:
                f.write(png)
            return (name, "ok", len(png))
    return (name, "miss", 0)


def domain_of(u):
    try:
        h = urlparse(u).netloc.lower()
        return h[4:] if h.startswith("www.") else h
    except Exception:
        return ""


def main():
    tools = json.load(open(os.path.join(ROOT, "build", "tools.json")))["tools"]
    d2 = json.load(open(os.path.join(ROOT, "build", "2fa.json")))
    cat = json.load(open(os.path.join(ROOT, "build", "2fa-catalog.json")))
    jobs = []
    for t in tools:
        jobs.append((slug(t["id"]), domain_of(t["url"])))
    for a in d2["apps"]:
        jobs.append((slug(a["id"]), domain_of(a["url"])))
    for c in cat:
        if c.get("d"):
            jobs.append(("svc-" + slug(c["d"]), c["d"]))
    # de-dupe by name
    seen, uniq = set(), []
    for j in jobs:
        if j[0] in seen or not j[1]:
            continue
        seen.add(j[0])
        uniq.append(j)
    print("jobs", len(uniq), flush=True)
    stats = {}
    with ThreadPoolExecutor(max_workers=16) as ex:
        for i, (name, st, size) in enumerate(ex.map(grab, uniq)):
            stats[st] = stats.get(st, 0) + 1
            if i % 250 == 0:
                print(i, stats, flush=True)
    print("done", stats)
    total = sum(os.path.getsize(os.path.join(LOGOS, f)) for f in os.listdir(LOGOS))
    print("files", len(os.listdir(LOGOS)), "bytes", total)


if __name__ == "__main__":
    main()
