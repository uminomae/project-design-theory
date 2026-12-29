/* article-cards.js — 記事を束ねる目次（ai-collab/shelf-ai-collab.html・-en.html・joushiki/shelf-joushiki.html）の、カードの絞り込み・並べ替え・語の検索。
   カードと操作の部品は pd/scripts/article_cards_markup.py が静的な HTML に組む。JS が無くても、カードは静的なリンクとして読める。
   状態は URL のクエリに載せ、その状態のままリンクを貼れるようにする（pjdhiro 2026-12-13）：
     cat  … カテゴリの id（例 ai-kabeuchi）。無ければすべて
     sort … updated（更新の新しい順・既定。ノートは書き直し続けるため）・new（公開の新しい順）・old（公開の古い順）・title（題の順）
     q    … 語。空白で区切った語の全部を、題・説明・たどれるページの名に含むカードだけを出す
   data-ac-fulltext のある目次（joushiki）は、本文も見る。検索欄に触れたとき（か q 付きで開いたとき）に、並べた記事の HTML を
   一度だけ読む。索引を別に持たないので、記事を直しても古くならない。本文だけで当たったカードには、当たった所の前後を出す。
   例：shelf-ai-collab.html?cat=ai-kabeuchi&sort=old */
(function () {
    "use strict";
    var shelf = document.querySelector("[data-ac-shelf]");
    if (!shelf) return;
    var form = shelf.querySelector("[data-ac-controls]");
    var list = shelf.querySelector("[data-ac-cards]");
    var empty = shelf.querySelector("[data-ac-empty]");
    var count = shelf.querySelector("[data-ac-count]");
    var qInput = shelf.querySelector("[data-ac-q]");
    var sortSel = shelf.querySelector("[data-ac-sort]");
    var chips = Array.prototype.slice.call(shelf.querySelectorAll("[data-ac-cat]"));
    var items = Array.prototype.slice.call(list.querySelectorAll(".ac-item"));
    var SORTS = ["new", "old", "updated", "title"];
    var cats = chips.map(function (b) { return b.getAttribute("data-ac-cat"); }).filter(Boolean);
    var collator = new Intl.Collator(document.documentElement.lang || "ja");

    function norm(s) {
        return (s || "").normalize("NFKC").toLowerCase();
    }
    items.forEach(function (li) {
        li._title = li.querySelector(".ac-card__title").textContent;
        var trail = li.querySelector(".ac-card__trail");
        li._text = norm(li._title + " " + li.querySelector(".ac-card__desc").textContent + " " + (trail ? trail.textContent : ""));
        li._cats = (li.getAttribute("data-cats") || "").split(/\s+/);
    });

    function read() {
        var p = new URLSearchParams(location.search);
        var cat = p.get("cat") || "";
        var sort = p.get("sort") || "updated";
        return {
            cat: cats.indexOf(cat) >= 0 ? cat : "",
            sort: SORTS.indexOf(sort) >= 0 ? sort : "updated",
            q: p.get("q") || ""
        };
    }

    var state = read();

    // 本文の検索：記事の HTML を読んで、章の文だけを取り出す（枠の部品・図・前後の記事へのリンクは除く）
    var bodies = null;
    function loadBodies() {
        if (bodies || !shelf.hasAttribute("data-ac-fulltext")) return;
        bodies = items.map(function (li) {
            var a = li.querySelector("a.ac-card");
            if (!a) return null;
            return fetch(a.href).then(function (r) {
                if (!r.ok) throw new Error(r.status);
                return r.text();
            }).then(function (t) {
                var art = new DOMParser().parseFromString(t, "text/html").querySelector(".reader-article");
                if (!art) return;
                art.querySelectorAll("script, style, svg, nav, .jo-role").forEach(function (n) { n.remove(); });
                art.querySelectorAll("p, li, h2, h3, h4, td, th, dt, dd, summary, figcaption, blockquote, div").forEach(function (n) { n.append(" "); });
                li._body = art.textContent.normalize("NFKC").replace(/\s+/g, " ").trim();
                li._bodyKey = li._body.toLowerCase();
                render();
            }).catch(function () { /* 読めなければ、題・説明・たどれるページだけで探す */ });
        });
    }

    function has(li, w) {
        return li._text.indexOf(w) >= 0 || (li._bodyKey || "").indexOf(w) >= 0;
    }

    function showHit(li, words) {
        var old = li.querySelector(".ac-card__hit");
        if (old) old.remove();
        var w = words.filter(function (x) { return li._text.indexOf(x) < 0; })[0];
        var at = w && li._bodyKey ? li._bodyKey.indexOf(w) : -1;
        if (at < 0) return;
        var from = Math.max(0, at - 18), to = at + w.length + 26;
        var hit = document.createElement("span"), label = document.createElement("b"), mark = document.createElement("mark");
        hit.className = "ac-card__hit";
        label.textContent = document.documentElement.lang === "en" ? "In the text" : "本文";
        mark.textContent = li._body.slice(at, at + w.length);
        hit.append(label, (from ? "…" : "") + li._body.slice(from, at), mark, li._body.slice(at + w.length, to) + (to < li._body.length ? "…" : ""));
        li.querySelector(".ac-card__desc").after(hit);
    }

    function url(s) {
        var p = new URLSearchParams(location.search);
        ["cat", "sort", "q"].forEach(function (k) { p.delete(k); });
        if (s.cat) p.set("cat", s.cat);
        if (s.sort !== "updated") p.set("sort", s.sort);
        if (s.q.trim()) p.set("q", s.q.trim());
        var qs = p.toString();
        return location.pathname + (qs ? "?" + qs : "") + location.hash;
    }

    function render() {
        chips.forEach(function (b) {
            b.setAttribute("aria-pressed", String(b.getAttribute("data-ac-cat") === state.cat));
        });
        if (qInput.value !== state.q) qInput.value = state.q;
        sortSel.value = state.sort;
        var words = norm(state.q).split(/\s+/).filter(Boolean);
        var shown = items.filter(function (li) {
            var ok = (!state.cat || li._cats.indexOf(state.cat) >= 0) &&
                words.every(function (w) { return has(li, w); });
            li.hidden = !ok;
            showHit(li, ok ? words : []);
            return ok;
        });
        var sorted = items.slice().sort(function (a, b) {
            var pa = a.getAttribute("data-published"), pb = b.getAttribute("data-published");
            var ma = a.getAttribute("data-modified"), mb = b.getAttribute("data-modified");
            var byTitle = collator.compare(a._title, b._title);
            if (state.sort === "title") return byTitle;
            // 日付の無いもの（これから書く問い）は、どの日付の順でも終わりに、正本の並びのまま置く
            if (!pa || !pb) return pa ? -1 : pb ? 1 : 0;
            if (state.sort === "old") return pa < pb ? -1 : pa > pb ? 1 : byTitle;
            // 更新は日付だけなので、同じ日なら公開の新しい順、それも同じなら題の順（2026-12-19）
            if (state.sort === "updated") return ma < mb ? 1 : ma > mb ? -1 : pa < pb ? 1 : pa > pb ? -1 : byTitle;
            return pa < pb ? 1 : pa > pb ? -1 : byTitle;
        });
        sorted.forEach(function (li) { list.appendChild(li); });
        empty.hidden = shown.length > 0;
        count.textContent = count.getAttribute("data-ac-count-tpl").replace("{n}", shown.length);
    }

    function set(patch, push) {
        Object.keys(patch).forEach(function (k) { state[k] = patch[k]; });
        var u = url(state);
        if (u !== location.pathname + location.search + location.hash) {
            history[push ? "pushState" : "replaceState"](null, "", u);
        }
        render();
    }

    chips.forEach(function (b) {
        b.addEventListener("click", function () { set({ cat: b.getAttribute("data-ac-cat") }, true); });
    });
    sortSel.addEventListener("change", function () { set({ sort: sortSel.value }, true); });
    qInput.addEventListener("input", function () { set({ q: qInput.value }, false); });
    qInput.addEventListener("focus", loadBodies);
    form.addEventListener("submit", function (ev) { ev.preventDefault(); });
    shelf.querySelector("[data-ac-reset]").addEventListener("click", function () {
        set({ cat: "", sort: "updated", q: "" }, true);
    });
    var copyBtn = shelf.querySelector("[data-ac-copy]");
    var copyLabel = copyBtn.textContent;
    copyBtn.addEventListener("click", function () {
        var link = location.origin + url(state).replace(location.hash, "");
        var done = function () {
            copyBtn.textContent = document.documentElement.lang === "en" ? "Copied" : "コピーしました";
            setTimeout(function () { copyBtn.textContent = copyLabel; }, 1600);
        };
        if (navigator.clipboard) navigator.clipboard.writeText(link).then(done, function () { prompt("URL", link); });
        else prompt("URL", link);
    });
    window.addEventListener("popstate", function () { state = read(); if (state.q) loadBodies(); render(); });

    form.hidden = false;
    render();
    if (state.q) loadBodies();
})();
