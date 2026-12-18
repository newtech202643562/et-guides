/* أدلة التكنولوجيون المصريون — site.js */
(function () {
  "use strict";

  /* ---------- theme ---------- */
  var root = document.documentElement;
  var KEY = "etg-theme";
  function apply(t) {
    root.setAttribute("data-theme", t);
    var m = document.querySelector('meta[name="theme-color"]');
    if (m) m.setAttribute("content", t === "dark" ? "#0a111c" : "#0d6e5a");
    var b = document.getElementById("themeBtn");
    if (b) b.setAttribute("aria-label", t === "dark" ? "الوضع النهاري" : "الوضع الليلي");
  }
  try {
    var saved = localStorage.getItem(KEY);
    if (saved) apply(saved);
    else apply(window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");
  } catch (e) {}
  document.addEventListener("click", function (ev) {
    var btn = ev.target.closest && ev.target.closest("#themeBtn");
    if (!btn) return;
    var next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
    apply(next);
    try { localStorage.setItem(KEY, next); } catch (e) {}
  });

  /* ---------- arabic normalisation ---------- */
  function norm(s) {
    return (s || "").toString().toLowerCase()
      .replace(/[\u064B-\u0652\u0640\u0670]/g, "")
      .replace(/[أإآٱ]/g, "ا").replace(/ى/g, "ي").replace(/ة/g, "ه")
      .replace(/[ؤئ]/g, "ء").replace(/\s+/g, " ").trim();
  }

  /* ---------- TOC scrollspy ---------- */
  var tocLinks = Array.prototype.slice.call(document.querySelectorAll(".toc a[href^='#']"));
  if (tocLinks.length && "IntersectionObserver" in window) {
    var map = {};
    tocLinks.forEach(function (a) {
      var id = decodeURIComponent(a.getAttribute("href").slice(1));
      var el = document.getElementById(id);
      if (el) map[id] = a;
    });
    var visible = {};
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        visible[en.target.id] = en.isIntersecting ? en.intersectionRatio : 0;
      });
      var best = null, bestR = 0;
      Object.keys(visible).forEach(function (id) {
        if (visible[id] > bestR) { bestR = visible[id]; best = id; }
      });
      if (best && map[best]) {
        tocLinks.forEach(function (a) { a.classList.remove("active"); a.removeAttribute("aria-current"); });
        map[best].classList.add("active");
        map[best].setAttribute("aria-current", "true");
      }
    }, { rootMargin: "-72px 0px -60% 0px", threshold: [0, 0.05, 0.25, 0.6] });
    Object.keys(map).forEach(function (id) { io.observe(document.getElementById(id)); });
  }

  /* ---------- generic chip filter groups ---------- */
  function chipGroup(el, onChange) {
    if (!el) return;
    el.addEventListener("click", function (ev) {
      var b = ev.target.closest("button.chip");
      if (!b) return;
      Array.prototype.forEach.call(el.querySelectorAll("button.chip"), function (x) {
        x.setAttribute("aria-pressed", x === b ? "true" : "false");
      });
      onChange(b.dataset.value || "");
    });
  }

  /* ---------- tools table (unified) ---------- */
  var toolsRoot = document.getElementById("toolsApp");
  if (toolsRoot) {
    var rows = Array.prototype.slice.call(toolsRoot.querySelectorAll("[data-row]"));
    var q = document.getElementById("tq");
    var sortSel = document.getElementById("tsort");
    var countEl = document.getElementById("tcount");
    var emptyEl = document.getElementById("tempty");
    var state = { q: "", type: "", cat: "", price: "", ar: "", api: "", page: 1 };
    var PER = 20;
    var booting = true;
    var pagerEl = document.getElementById("tpager");
    if (!pagerEl) {
      pagerEl = document.createElement("div");
      pagerEl.className = "pager";
      pagerEl.id = "tpager";
      var twrap = toolsRoot.querySelector(".table-wrap");
      if (twrap && twrap.parentNode) twrap.parentNode.insertBefore(pagerEl, twrap.nextSibling);
      else toolsRoot.appendChild(pagerEl);
    }

    var catEl = document.getElementById("tcat");
    if (catEl) {
      var cats = {};
      rows.forEach(function (r) {
        var c = r.dataset.cat || "";
        if (c) cats[c] = (cats[c] || 0) + 1;
      });
      var all = document.createElement("button");
      all.className = "chip"; all.type = "button"; all.dataset.value = "";
      all.setAttribute("aria-pressed", "true"); all.textContent = "كل التصنيفات";
      catEl.appendChild(all);
      Object.keys(cats).sort(function (a, b) { return cats[b] - cats[a]; }).forEach(function (c) {
        var b = document.createElement("button");
        b.className = "chip"; b.type = "button"; b.dataset.value = c;
        b.setAttribute("aria-pressed", "false");
        b.textContent = c + " (" + cats[c] + ")";
        catEl.appendChild(b);
      });
    }

    function pressGroup(id, val) {
      var box = document.getElementById(id);
      if (!box) return;
      Array.prototype.forEach.call(box.querySelectorAll("button.chip"), function (x) {
        x.setAttribute("aria-pressed", (x.dataset.value || "") === (val || "") ? "true" : "false");
      });
    }
    function tableVisible() {
      var pane = document.getElementById("tab-table");
      return !pane || !pane.hidden;
    }
    function writeHash() {
      if (booting || !tableVisible()) return;
      var p = new URLSearchParams();
      if (state.q) p.set("q", state.q);
      if (state.type) p.set("type", state.type);
      if (state.cat) p.set("cat", state.cat);
      if (state.price) p.set("price", state.price);
      if (state.ar) p.set("ar", "1");
      if (state.api) p.set("api", "1");
      if (sortSel && sortSel.value !== "def") p.set("sort", sortSel.value);
      if (state.page > 1) p.set("t", state.page);
      var qs = p.toString();
      history.replaceState(null, "", "#table" + (qs ? "&" + qs : ""));
    }
    function readHash() {
      var h = location.hash || "";
      if (h.indexOf("#table") !== 0) return;
      var body = h.slice(6).replace(/^&/, "");
      state = { q: "", type: "", cat: "", price: "", ar: "", api: "", page: 1 };
      if (q) q.value = "";
      pressGroup("ttype", ""); pressGroup("tcat", ""); pressGroup("tprice", ""); pressGroup("tflags", "");
      if (sortSel) sortSel.value = "def";
      if (!body) return;
      var P = new URLSearchParams(body);
      if (P.get("q")) { state.q = norm(P.get("q")); if (q) q.value = P.get("q"); }
      if (P.get("type")) { state.type = P.get("type"); pressGroup("ttype", state.type); }
      if (P.get("cat")) { state.cat = P.get("cat"); pressGroup("tcat", state.cat); }
      if (P.get("price")) { state.price = P.get("price"); pressGroup("tprice", state.price); }
      if (P.get("ar") === "1") { state.ar = "1"; pressGroup("tflags", "ar"); }
      if (P.get("api") === "1") { state.api = "1"; pressGroup("tflags", "api"); }
      if (P.get("sort") && sortSel) sortSel.value = P.get("sort");
      if (P.get("t")) state.page = Math.max(1, parseInt(P.get("t"), 10) || 1);
    }
    function renderPager(pages) {
      if (!pagerEl) return;
      pagerEl.innerHTML = "";
      if (pages <= 1) return;
      function mk(label, pg, cur) {
        var b = document.createElement("button");
        b.type = "button";
        b.textContent = label;
        if (cur) b.className = "on";
        b.onclick = function () {
          state.page = pg;
          render();
          var top = toolsRoot.getBoundingClientRect().top + window.pageYOffset - 90;
          window.scrollTo({ top: top < 0 ? 0 : top, behavior: "auto" });
        };
        pagerEl.appendChild(b);
      }
      mk("السابق", Math.max(1, state.page - 1), false);
      for (var i = 1; i <= pages; i++) {
        if (pages > 9 && Math.abs(i - state.page) > 2 && i !== 1 && i !== pages) continue;
        mk(String(i), i, i === state.page);
      }
      mk("التالي", Math.min(pages, state.page + 1), false);
    }
    function render() {
      var vis = [];
      rows.forEach(function (r) {
        var ok = true;
        if (state.q && r.dataset.search.indexOf(state.q) === -1) ok = false;
        if (ok && state.type && r.dataset.type !== state.type) ok = false;
        if (ok && state.cat && r.dataset.cat !== state.cat) ok = false;
        if (ok && state.price && r.dataset.price !== state.price) ok = false;
        if (ok && state.ar && r.dataset.ar !== "1") ok = false;
        if (ok && state.api && r.dataset.api !== "1") ok = false;
        if (ok) vis.push(r);
      });
      var pages = Math.max(1, Math.ceil(vis.length / PER));
      if (state.page > pages) state.page = pages;
      if (state.page < 1) state.page = 1;
      var start = (state.page - 1) * PER, end = start + PER;
      rows.forEach(function (r) { r.hidden = vis.indexOf(r) === -1; });
      vis.forEach(function (r, i) { r.hidden = !(i >= start && i < end); });
      if (countEl) {
        if (!vis.length) countEl.textContent = "0 أداة";
        else countEl.textContent = "عرض " + (start + 1) + "–" + Math.min(end, vis.length) + " من " + vis.length + " أداة" +
          (vis.length !== rows.length ? " (مفلتر من " + rows.length + ")" : "") +
          (pages > 1 ? " — صفحة " + state.page + " من " + pages : "");
      }
      if (emptyEl) emptyEl.hidden = vis.length !== 0;
      renderPager(pages);
      writeHash();
    }
    function resetPage() { state.page = 1; render(); }
    function applySortOrder() {
      if (!sortSel) return;
      var v = sortSel.value;
      var host = document.getElementById("tbody");
      var arr = rows.slice();
      if (v === "az") arr.sort(function (a, b) { return (a.dataset.name || "").localeCompare(b.dataset.name || "", "ar"); });
      else if (v === "new") arr.sort(function (a, b) { return (b.dataset.added || "").localeCompare(a.dataset.added || ""); });
      else if (v === "free") arr.sort(function (a, b) { return (a.dataset.price === "free" ? -1 : 1) - (b.dataset.price === "free" ? -1 : 1); });
      else arr.sort(function (a, b) { return (+a.dataset.order) - (+b.dataset.order); });
      arr.forEach(function (r) { host.appendChild(r); });
    }
    if (q) q.addEventListener("input", function () { state.q = norm(q.value); resetPage(); });
    chipGroup(document.getElementById("ttype"), function (v) { state.type = v; resetPage(); });
    chipGroup(document.getElementById("tcat"), function (v) { state.cat = v; resetPage(); });
    chipGroup(document.getElementById("tprice"), function (v) { state.price = v; resetPage(); });
    chipGroup(document.getElementById("tflags"), function (v) { state.ar = ""; state.api = ""; if (v === "ar") state.ar = "1"; if (v === "api") state.api = "1"; resetPage(); });
    if (sortSel) sortSel.addEventListener("change", function () { applySortOrder(); resetPage(); });
    var reset = document.getElementById("treset");
    if (reset) reset.addEventListener("click", function () {
      state = { q: "", type: "", cat: "", price: "", ar: "", api: "", page: 1 };
      if (q) q.value = "";
      Array.prototype.forEach.call(document.querySelectorAll("#ttype .chip,#tcat .chip,#tprice .chip,#tflags .chip"), function (x) {
        x.setAttribute("aria-pressed", x.dataset.value === "" ? "true" : "false");
      });
      if (sortSel) sortSel.value = "def";
      applySortOrder();
      render();
    });
    readHash();
    if (sortSel && sortSel.value !== "def") applySortOrder();
    booting = false;
    render();
    Array.prototype.forEach.call(document.querySelectorAll(".stabs button[data-tab]"), function (b) {
      b.addEventListener("click", function () {
        setTimeout(function () {
          if (b.dataset.tab === "table") {
            readHash();
            if (sortSel && sortSel.value !== "def") applySortOrder();
            render();
          }
        }, 0);
      });
    });
    window.addEventListener("hashchange", function () {
      if ((location.hash || "").indexOf("#table") === 0) {
        readHash();
        if (sortSel && sortSel.value !== "def") applySortOrder();
        render();
      }
    });
  }

  /* ---------- 2FA catalog ---------- */
  var catRoot = document.getElementById("catalogApp");
  if (catRoot) {
    var dataUrl = catRoot.dataset.src;
    var listEl = document.getElementById("catList");
    var countEl2 = document.getElementById("catCount");
    var moreBtn = document.getElementById("catMore");
    var cq = document.getElementById("cq");
    var TYPE_LABEL = { totp: "تطبيق رموز", sms: "رسالة نصية", call: "مكالمة", email: "إيميل", u2f: "مفتاح أمان", hardware: "جهاز فيزيائي", "custom-software": "تطبيق خاص", "custom-hardware": "جهاز خاص" };
    var all = [], shown = 60, filter = "", query = "";

    function letter(name) { return (name || "?").trim().charAt(0).toUpperCase(); }
    function rowHTML(s) {
      var logo = s.logo
        ? '<span class="logo"><img src="' + catRoot.dataset.assets + "logos/" + s.logo + '" alt="" loading="lazy" width="26" height="26"></span>'
        : '<span class="logo fallback" aria-hidden="true">' + letter(s.n) + "</span>";
      var types = (s.t || []).slice(0, 2).map(function (t) {
        return '<span class="tag neutral">' + (TYPE_LABEL[t] || t) + "</span>";
      }).join("");
      return '<div class="cat-row">' + logo +
        '<div style="min-width:0"><div class="c-name">' + s.n + '</div><div class="c-dom">' + (s.d || "") + "</div></div>" +
        '<div class="c-types">' + types + "</div>" +
        '<a class="go" href="' + s.u + '" target="_blank" rel="noopener noreferrer" aria-label="دليل التفعيل الرسمي لـ ' + s.n + '">' +
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17l9.2-9.2M17 17V7H7"/></svg></a></div>';
    }
    function render2() {
      var out = all.filter(function (s) {
        if (filter && (s.t || []).indexOf(filter) === -1) return false;
        if (query && (s._q || "").indexOf(query) === -1) return false;
        return true;
      });
      listEl.innerHTML = out.slice(0, shown).map(rowHTML).join("") || '<div class="empty">مفيش خدمة مطابقة. جرّب كلمة أقصر.</div>';
      if (countEl2) countEl2.textContent = "بيظهر " + Math.min(shown, out.length) + " من " + out.length + " خدمة";
      if (moreBtn) moreBtn.hidden = out.length <= shown;
    }
    fetch(dataUrl).then(function (r) { return r.json(); }).then(function (json) {
      all = json.map(function (s) {
        s._q = norm(s.n + " " + (s.d || ""));
        return s;
      });
      render2();
    }).catch(function () {
      listEl.innerHTML = '<div class="empty">تعذّر تحميل الكتالوج. جرّب تحديث الصفحة.</div>';
    });
    if (cq) cq.addEventListener("input", function () { query = norm(cq.value); shown = 60; render2(); });
    if (moreBtn) moreBtn.addEventListener("click", function () { shown += 120; render2(); });
    chipGroup(document.getElementById("catFilters"), function (v) { filter = v; shown = 60; render2(); });
  }

  /* ---------- checklist ---------- */
  var checkRoot = document.getElementById("checkApp");
  if (checkRoot) {
    var CK = "etg-2fa-check-v1";
    var boxes = Array.prototype.slice.call(checkRoot.querySelectorAll("input[type=checkbox]"));
    var bar = document.getElementById("checkBar");
    var lbl = document.getElementById("checkCount");
    function read() { try { return JSON.parse(localStorage.getItem(CK) || "[]"); } catch (e) { return []; } }
    function save(v) { try { localStorage.setItem(CK, JSON.stringify(v)); } catch (e) {} }
    function paint() {
      var done = boxes.filter(function (b) { return b.checked; }).length;
      var pct = Math.round((done / boxes.length) * 100);
      if (bar) bar.style.width = pct + "%";
      if (lbl) lbl.textContent = done + " من " + boxes.length + " (" + pct + "٪)";
    }
    var saved = read();
    boxes.forEach(function (b, i) {
      b.checked = saved.indexOf(i) !== -1;
      b.addEventListener("change", function () {
        var cur = read(), at = cur.indexOf(i);
        if (b.checked && at === -1) cur.push(i);
        if (!b.checked && at !== -1) cur.splice(at, 1);
        save(cur); paint();
      });
    });
    paint();
    var resetBtn = document.getElementById("checkReset");
    if (resetBtn) resetBtn.addEventListener("click", function () {
      boxes.forEach(function (b) { b.checked = false; });
      save([]); paint();
    });
  }
})();
