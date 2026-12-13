/* article-cards.js — 記事を束ねるガイドページ（reader/shelf-ai-collab.html・-en.html）の、カードの絞り込み・並べ替え・語の検索。
   カードと操作の部品は pd/scripts/article_cards_markup.py が静的な HTML に組む。JS が無くても、カードは静的なリンクとして読める。
   状態は URL のクエリに載せ、その状態のままリンクを貼れるようにする（pjdhiro 2026-12-13）：
     cat  … カテゴリの id（例 ai-kabeuchi）。無ければすべて
     sort … new（新しい順・既定）・old（古い順）・updated（更新の新しい順）・title（題の順）
     q    … 語。空白で区切った語の全部を、題と説明に含むカードだけを出す
   例：shelf-ai-collab.html?cat=ai-kabeuchi&sort=new */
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
        li._text = norm(li._title + " " + li.querySelector(".ac-card__desc").textContent);
        li._cats = (li.getAttribute("data-cats") || "").split(/\s+/);
    });

    function read() {
        var p = new URLSearchParams(location.search);
        var cat = p.get("cat") || "";
        var sort = p.get("sort") || "new";
        return {
            cat: cats.indexOf(cat) >= 0 ? cat : "",
            sort: SORTS.indexOf(sort) >= 0 ? sort : "new",
            q: p.get("q") || ""
        };
    }

    var state = read();

    function url(s) {
        var p = new URLSearchParams(location.search);
        ["cat", "sort", "q"].forEach(function (k) { p.delete(k); });
        if (s.cat) p.set("cat", s.cat);
        if (s.sort !== "new") p.set("sort", s.sort);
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
                words.every(function (w) { return li._text.indexOf(w) >= 0; });
            li.hidden = !ok;
            return ok;
        });
        var sorted = items.slice().sort(function (a, b) {
            var pa = a.getAttribute("data-published"), pb = b.getAttribute("data-published");
            var ma = a.getAttribute("data-modified"), mb = b.getAttribute("data-modified");
            var byTitle = collator.compare(a._title, b._title);
            if (state.sort === "title") return byTitle;
            if (state.sort === "old") return pa < pb ? -1 : pa > pb ? 1 : byTitle;
            if (state.sort === "updated") return ma < mb ? 1 : ma > mb ? -1 : byTitle;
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
    form.addEventListener("submit", function (ev) { ev.preventDefault(); });
    shelf.querySelector("[data-ac-reset]").addEventListener("click", function () {
        set({ cat: "", sort: "new", q: "" }, true);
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
    // カテゴリの一覧のリンク（?cat=…）は、ページを読み直さずに絞り、カードの所へ戻す
    Array.prototype.forEach.call(document.querySelectorAll("[data-ac-catlink]"), function (a) {
        a.addEventListener("click", function (ev) {
            if (ev.metaKey || ev.ctrlKey || ev.shiftKey || ev.button) return;
            ev.preventDefault();
            set({ cat: a.getAttribute("data-ac-catlink") }, true);
            shelf.scrollIntoView({ behavior: "smooth", block: "start" });
        });
    });
    window.addEventListener("popstate", function () { state = read(); render(); });

    form.hidden = false;
    render();
})();
