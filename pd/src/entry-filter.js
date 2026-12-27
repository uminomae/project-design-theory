/* entry-filter.js — 項目を並べたページ（reader/influences.html・-en.html）の、項目のカードと絞り込み。
   正本の見出しだけから作る：章「## 分野：細かい分野」がボタンとタグ、項目「### 名前 — 論・本」が一枚のカード。項目を足しても、ここに登録する所は無い。
   JS が無くても、見出しと本文はそのまま読める。操作の見た目は article-cards.css の .ac-*、カードは entry-filter.css。
   状態は URL のクエリに載せ、その状態のままリンクを貼れるようにする（article-cards.js と同じ形）：
     cat  … 分野か細かい分野（例 心理学・精神分析）。無ければすべて
     said … 1 なら、pjdhiro の言葉がある項目だけ
     q    … 語。空白で区切った語の全部を含む項目だけ
   項目へのリンク（#見出し）で開いたとき、その項目が絞り込みで隠れていれば、絞り込みを外して見せる。 */
(function () {
    "use strict";
    var article = document.querySelector(".reader-article");
    if (!article) return;
    var en = document.documentElement.lang === "en";
    var T = en ? {
        find: "Search", ph: "e.g. Jung, unconscious", field: "Field", all: "All", said: "With pjdhiro's words",
        count: "{n} of {all}", reset: "Clear", copy: "Copy the link to this view", copied: "Copied",
        empty: "No entry matches.", label: "Narrow down the entries", tags: "Fields"
    } : {
        find: "語で探す", ph: "例：ユング 無意識", field: "分野", all: "すべて", said: "pjdhiro の言葉がある",
        count: "{all} 件のうち {n} 件", reset: "絞り込みを外す", copy: "この状態のリンクをコピー", copied: "コピーしました",
        empty: "当てはまる項目がありません。", label: "項目を絞り込む", tags: "分野"
    };

    function el(tag, cls, text) {
        var n = document.createElement(tag);
        if (cls) n.className = cls;
        if (text) n.textContent = text;
        return n;
    }
    function button(cls, text, onClick) {
        var b = el("button", cls, text);
        b.type = "button";
        b.addEventListener("click", onClick);
        return b;
    }
    function norm(s) { return (s || "").normalize("NFKC").toLowerCase(); }

    var groups = [], items = [], fields = [], cats = [];
    article.querySelectorAll("details.sec").forEach(function (sec) {
        var heads = Array.prototype.slice.call(sec.querySelectorAll(".secbody > h3"));
        if (!heads.length) return;
        var names = sec.querySelector("h2").textContent.trim().split(/[：:]\s*/);
        if (fields.indexOf(names[0]) < 0) fields.push(names[0]);
        names.forEach(function (n) { if (cats.indexOf(n) < 0) cats.push(n); });
        var group = { sec: sec, items: [] };
        heads.forEach(function (h) {
            var box = el("section", "ef-entry");
            h.parentNode.insertBefore(box, h);
            var node = h;
            do {
                var next = node.nextSibling;
                box.appendChild(node);
                node = next;
            } while (node && !(node.nodeType === 1 && node.tagName === "H3"));
            var item = {
                box: box, cats: names, text: norm(names.join(" ") + " " + box.textContent),
                said: !!box.querySelector(".reader-callout")
            };
            var tags = el("p", "ef-tags");
            tags.setAttribute("aria-label", T.tags);
            names.forEach(function (n) {
                tags.appendChild(button("ac-card__cat ef-tag", n, function () { set({ cat: n }, true); form.scrollIntoView({ block: "center" }); }));
            });
            h.insertAdjacentElement("afterend", tags);
            group.items.push(item);
            items.push(item);
        });
        groups.push(group);
    });
    if (!items.length) return;

    // 操作
    var form = el("form", "ac-controls ef-controls");
    form.setAttribute("role", "search");
    form.setAttribute("aria-label", T.label);
    var search = el("label", "ac-search");
    search.appendChild(el("span", "ac-label", T.find));
    var q = el("input");
    q.type = "search";
    q.maxLength = 200;
    q.placeholder = T.ph;
    search.appendChild(q);
    form.appendChild(search);
    var row = el("div", "ac-cats");
    row.setAttribute("role", "group");
    row.setAttribute("aria-label", T.field);
    row.appendChild(el("span", "ac-label", T.field));
    var chips = [""].concat(fields).map(function (name) {
        var b = button("ac-chip", name || T.all, function () { set({ cat: name }, true); });
        b._cat = name;
        row.appendChild(b);
        return b;
    });
    form.appendChild(row);
    var said = button("ac-chip", T.said, function () { set({ said: !state.said }, true); });
    var saidRow = el("div", "ac-cats");
    saidRow.appendChild(said);
    form.appendChild(saidRow);
    var status = el("p", "ac-status");
    var count = el("span");
    count.setAttribute("role", "status");
    var reset = button("ac-textbtn", T.reset, function () { set({ cat: "", said: false, q: "" }, true); });
    // 鎖の印と、写した後のチェックの印。形は小窓の「リンクをコピー」（reader-peek.js の ICON_LINK・ICON_DONE）と同じ
    var ICON = '<svg class="ef-copy__icon" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">';
    var ICON_LINK = ICON + '<path d="M10 13a5 5 0 0 0 7.07 0l3-3a5 5 0 0 0-7.07-7.07l-1.5 1.5"/><path d="M14 11a5 5 0 0 0-7.07 0l-3 3a5 5 0 0 0 7.07 7.07l1.5-1.5"/></svg>';
    var ICON_DONE = ICON + '<path d="M5 12.5l4.5 4.5L19 7.5"/></svg>';
    function copyFace(done) {
        copy.innerHTML = done ? ICON_DONE : ICON_LINK;
        copy.appendChild(el("span", "", done ? T.copied : T.copy));
    }
    var copy = button("ac-textbtn ef-copy", "", function () {
        var link = location.origin + url(state).split("#")[0];
        var done = function () {
            copyFace(true);
            setTimeout(function () { copyFace(false); }, 1600);
        };
        if (navigator.clipboard) navigator.clipboard.writeText(link).then(done, function () { prompt("URL", link); });
        else prompt("URL", link);
    });
    copyFace(false);
    [count, reset, copy].forEach(function (n) { status.appendChild(n); });
    form.appendChild(status);
    var empty = el("p", "ac-empty", T.empty);
    groups[0].sec.before(form, empty);

    function read() {
        var p = new URLSearchParams(location.search);
        var cat = p.get("cat") || "";
        return { cat: cats.indexOf(cat) >= 0 ? cat : "", said: p.get("said") === "1", q: p.get("q") || "" };
    }
    var state = read();

    function url(s) {
        var p = new URLSearchParams(location.search);
        ["cat", "said", "q"].forEach(function (k) { p.delete(k); });
        if (s.cat) p.set("cat", s.cat);
        if (s.said) p.set("said", "1");
        if (s.q.trim()) p.set("q", s.q.trim());
        var qs = p.toString();
        return location.pathname + (qs ? "?" + qs : "") + location.hash;
    }

    function render() {
        var active = !!(state.cat || state.said || state.q.trim());
        var words = norm(state.q).split(/\s+/).filter(Boolean);
        var n = 0;
        groups.forEach(function (g) {
            var shown = 0;
            g.items.forEach(function (it) {
                var ok = (!state.cat || it.cats.indexOf(state.cat) >= 0) && (!state.said || it.said) &&
                    words.every(function (w) { return it.text.indexOf(w) >= 0; });
                it.box.hidden = !ok;
                if (ok) shown += 1;
            });
            g.sec.hidden = !shown;
            if (active && shown) g.sec.open = true;
            n += shown;
        });
        chips.forEach(function (b) {
            // 細かい分野で絞ったときは、その親の分野のボタンも押した形にする
            var on = b._cat === state.cat || (!!b._cat && items.some(function (it) { return it.cats[0] === b._cat && it.cats[1] === state.cat; }));
            b.setAttribute("aria-pressed", String(on));
        });
        said.setAttribute("aria-pressed", String(state.said));
        if (q.value !== state.q) q.value = state.q;
        count.textContent = (state.cat && fields.indexOf(state.cat) < 0 ? state.cat + (en ? ": " : "：") : "") +
            T.count.replace("{n}", n).replace("{all}", items.length);
        reset.hidden = !active;
        empty.hidden = n > 0;
    }

    function set(patch, push) {
        Object.keys(patch).forEach(function (k) { state[k] = patch[k]; });
        var u = url(state);
        if (u !== location.pathname + location.search + location.hash) history[push ? "pushState" : "replaceState"](null, "", u);
        render();
    }

    function reveal() {
        var id = "";
        try { id = decodeURIComponent(location.hash.slice(1)); } catch (e) { return; }
        var target = id && document.getElementById(id);
        if (!target || !target.closest("[hidden]") || !article.contains(target)) return;
        set({ cat: "", said: false, q: "" }, false);
        target.scrollIntoView();
    }

    q.addEventListener("input", function () { set({ q: q.value }, false); });
    form.addEventListener("submit", function (ev) { ev.preventDefault(); });
    window.addEventListener("popstate", function () { state = read(); render(); });
    window.addEventListener("hashchange", reveal);
    render();
    reveal();
})();
