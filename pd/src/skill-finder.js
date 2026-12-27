/* skill-finder.js — スキルから読むページを引く表（reader/wef-2027-skills.html・-en.html）の、カードの一覧と絞り込み（2026-12-27）。
   正本の表（.wf-skills。スキル｜読むページ｜まだ無いもの）だけから作る：読むページの一行（<br> 区切り）が一枚のカード。行を足しても、ここに登録する所は無い。
   同じ行き先が二つのスキルに当たるときは、一枚のカードに札を二つ付ける。JS が無くても、表はそのまま読める。
   スキルのボタンの順位と棒は、.wf-skills の data-rise・data-core（id:報告の 34 の中の順位:数）から作る。
   操作の見た目は article-cards.css の .ac-*、札は entry-filter.css の .ef-tag、カードは skill-finder.css。
   状態は URL のクエリに載せ、その状態のままリンクを貼れるようにする（entry-filter.js と同じ形）：
     skill … 報告の英語の名前から作る id（例 ai-literacy。日英で同じ）。無ければすべて
     judge … yes（確か）・near（候補）・case（事例）
     view  … table なら、表で見る（既定はカード）
     sort  … core なら、2027 年の中核の順（既定は、2032 年までに伸びる順）
     q     … 語。空白で区切った語の全部を含むものだけ */
(function () {
    "use strict";
    var box = document.querySelector(".reader-article .wf-skills");
    var table = box && box.querySelector("table");
    if (!table) return;
    var en = document.documentElement.lang === "en";
    var T = en ? {
        find: "Search", ph: "e.g. estimate", skill: "Skill", judge: "Judgment", view: "View", all: "All", sort: "Order", rise: "Growth by 2032", core: "Core in 2027",
        riseHow: "The number is the share of employers who expect the use of the skill to increase by 2032, minus the share who expect it to decrease. The rank is among the 34 skills of the report. A missing rank is a skill not on this page.",
        coreHow: "The number is the share of employers who consider the skill core in 2027. The rank is among the 34 skills of the report. A missing rank is a skill not on this page.",
        rank: "No. {n}", rest: "Show the other {n} skills", fold: "Back to the top {n}", less: "Back to the first {n}",
        yes: "Yes", near: "Candidate", "case": "Case", cards: "Cards", table: "Table",
        count: "{n} of {all}", reset: "Clear", copy: "Copy the link to this view", copied: "Copied",
        empty: "No page matches.", label: "Narrow down the pages", missing: "Not here yet: ", more: "Show the other {n}", open: " (", close: ")"
    } : {
        find: "語で探す", ph: "例：見積もり", skill: "スキル", judge: "判定", view: "見え方", all: "すべて", sort: "並び", rise: "2032 年までに伸びる順", core: "2027 年の中核の順",
        riseHow: "数は、2032 年までに使われ方が増えると見込む雇用主の割合から、減ると見込む割合を引いた差です。順位は報告の 34 のスキルの中のもので、抜けている順位は、このページに載せていないスキルです。",
        coreHow: "数は、2027 年に中核と考える雇用主の割合です。順位は報告の 34 のスキルの中のもので、抜けている順位は、このページに載せていないスキルです。",
        rank: "{n} 位", rest: "残りの {n} のスキルも見る", fold: "上位の {n} つに戻す", less: "はじめの {n} 件に戻す",
        yes: "確か", near: "候補", "case": "事例", cards: "カード", table: "表",
        count: "{all} 件のうち {n} 件", reset: "絞り込みを外す", copy: "この状態のリンクをコピー", copied: "コピーしました",
        empty: "当てはまるページがありません。", label: "読むページを絞り込む", missing: "まだ無いもの：", more: "残りの {n} 件を見る", open: "（", close: "）"
    };
    var FIRST = 12; // 絞り込む前に出す枚数
    var MARK = /\s*[（(](候補|事例|Candidate|Case)[）)]$/;
    var JUDGE = { "確か": "yes", "候補": "near", "事例": "case", Yes: "yes", Candidate: "near", Case: "case" };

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

    // 順位と数（報告の図 3.6・3.3）
    function ranks(name) {
        var out = {};
        (box.dataset[name] || "").split(" ").forEach(function (t) {
            var a = t.split(":");
            if (a[2]) out[a[0]] = { rank: +a[1], value: +a[2] };
        });
        return out;
    }
    var RANK = { rise: ranks("rise"), core: ranks("core") };

    // 表を読む
    var skills = [], cards = [], byHref = {};
    Array.prototype.forEach.call(table.tBodies[0].rows, function (tr) {
        var name = tr.cells[0].firstChild.textContent.trim();
        var m = name.match(/^(.*)（([^（）]*)）$/);
        var full = m ? m[2] : name;
        var strong = tr.cells[0].querySelector("strong");
        var skill = {
            id: full.toLowerCase().replace(/[^a-z0-9]+/g, "-"), label: m ? m[1] : name, name: name, tr: tr,
            judge: JUDGE[strong ? strong.textContent.trim() : ""] || "yes", text: norm(tr.textContent),
            place: tr.cells[0].textContent.trim().slice(name.length), judges: {}
        };
        skills.push(skill);
        Array.prototype.forEach.call(tr.cells[1].querySelectorAll("a[href]"), function (a) {
            if (a.previousSibling && a.previousSibling.nodeName !== "BR") return;
            var text = "";
            for (var n = a.nextSibling; n && n.nodeName !== "BR"; n = n.nextSibling) text += n.textContent;
            var cut = text.search(/[:：]/);
            var desc = text.slice(cut + 1).trim();
            var mark = desc.match(MARK);
            var judge = mark ? JUDGE[mark[1]] : skill.judge;
            skill.judges[judge] = true;
            var href = a.getAttribute("href");
            var card = byHref[href];
            if (!card) {
                card = byHref[href] = { a: a, note: text.slice(0, cut), hits: [] };
                cards.push(card);
            }
            card.hits.push({ skill: skill, judge: judge, desc: desc.replace(MARK, "") });
        });
    });
    if (!cards.length) return;

    // 操作
    var form = el("form", "ac-controls sf-controls");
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
    var chips = [];
    function chipRow(key, label, list) {
        var row = el("div", "ac-cats");
        row.setAttribute("role", "group");
        row.setAttribute("aria-label", label);
        row.appendChild(el("span", "ac-label", label));
        list.forEach(function (it) {
            var b = button("ac-chip", it[1], function () { var p = {}; p[key] = it[0]; set(p, true); });
            chips.push({ b: b, key: key, value: it[0] });
            row.appendChild(b);
        });
        form.appendChild(row);
    }
    chipRow("sort", T.sort, [["", T.rise], ["core", T.core]]);
    chipRow("skill", T.skill, [["", T.all]]);
    form.lastChild.classList.add("sf-skill-chips");
    var ranking = el("div", "sf-ranks");
    form.lastChild.appendChild(ranking);
    skills.forEach(function (s) {
        var b = button("ac-chip sf-rank", "", function () { set({ skill: s.id }, true); });
        s.rankEl = el("span", "sf-rank__no");
        s.valueEl = el("span", "sf-rank__num");
        s.barEl = el("span", "sf-rank__bar");
        s.barEl.setAttribute("aria-hidden", "true");
        [s.rankEl, el("span", "sf-rank__name", s.label), s.valueEl, s.barEl].forEach(function (n) { b.appendChild(n); });
        s.chip = b;
        chips.push({ b: b, key: "skill", value: s.id });
    });
    // 狭い幅では、16 のボタンが画面を埋めるので、上位の五つと選んだものだけを出し、残りはこのボタンで開き、もう一度押すと戻る（出し分けは CSS）
    var TOP = 5;
    var rest = button("ac-textbtn sf-ranks-more", "", function () {
        var folded = ranking.classList.contains("is-folded");
        fold(!folded);
        if (folded) ranking.children[TOP].focus({ preventScroll: true });
        else form.scrollIntoView({ block: "start" });
    });
    function fold(on) {
        ranking.classList.toggle("is-folded", on);
        rest.setAttribute("aria-expanded", String(!on));
        rest.textContent = on ? T.rest.replace("{n}", skills.length - TOP) : T.fold.replace("{n}", TOP);
    }
    fold(true);
    ranking.after(rest);
    var how = el("p", "sf-how");
    form.appendChild(how);
    chipRow("judge", T.judge, [["", T.all], ["yes", T.yes], ["near", T.near], ["case", T["case"]]]);
    chipRow("view", T.view, [["", T.cards], ["table", T.table]]);
    var status = el("p", "ac-status");
    var count = el("span");
    count.setAttribute("role", "status");
    var reset = button("ac-textbtn", T.reset, function () { set({ skill: "", judge: "", q: "" }, true); });
    var copy = button("ac-textbtn", T.copy, function () {
        var link = location.origin + url(state).split("#")[0];
        var done = function () {
            copy.textContent = T.copied;
            setTimeout(function () { copy.textContent = T.copy; }, 1600);
        };
        if (navigator.clipboard) navigator.clipboard.writeText(link).then(done, function () { prompt("URL", link); });
        else prompt("URL", link);
    });
    [count, reset, copy].forEach(function (n) { status.appendChild(n); });
    form.appendChild(status);

    // カード
    var about = el("div", "sf-about");
    var list = el("ul", "ac-cards sf-cards");
    cards.forEach(function (c) {
        var li = el("li", "ac-item sf-card");
        var tags = el("p", "ef-tags sf-tags");
        tags.setAttribute("aria-label", T.skill);
        c.hits.forEach(function (h) {
            var odd = h.judge !== h.skill.judge || h.judge !== "yes";
            tags.appendChild(button("ac-card__cat ef-tag", h.skill.label + (odd ? T.open + T[h.judge] + T.close : ""), function () {
                set({ skill: h.skill.id }, true);
                form.scrollIntoView({ block: "start" });
            }));
        });
        var title = el("p", "ac-card__title");
        title.appendChild(c.a.cloneNode(true));
        if (c.note) title.appendChild(el("span", "sf-note", c.note));
        c.li = li;
        c.desc = el("p", "sf-desc");
        [tags, title, c.desc].forEach(function (n) { li.appendChild(n); });
        list.appendChild(li);
    });
    var expanded = false;
    var more = button("ac-textbtn sf-more", "", function () {
        expanded = !expanded;
        render();
        if (!expanded) { form.scrollIntoView({ block: "start" }); return; }
        var next = cards[FIRST] && cards[FIRST].li.querySelector("a");
        if (next) next.focus({ preventScroll: true });
    });
    var empty = el("p", "ac-empty", T.empty);
    [form, about, list, more, empty].forEach(function (n) { box.before(n); });

    // 並びを、選んだ順位にそろえる（ボタン・カード・表）
    var sorted = null;
    function arrange() {
        var key = state.sort || "rise";
        if (sorted === key) return;
        sorted = key;
        var data = RANK[key], seen = [];
        skills.sort(function (a, b) { return data[a.id].rank - data[b.id].rank; });
        skills.forEach(function (s) {
            var d = data[s.id], value = key === "core" ? d.value + "%" : "+" + d.value, rank = T.rank.replace("{n}", d.rank);
            s.rankEl.textContent = rank;
            s.valueEl.textContent = value;
            s.barEl.style.width = d.value + "%";
            s.chip.classList.toggle("is-first", d.rank === 1);
            ranking.appendChild(s.chip);
            table.tBodies[0].appendChild(s.tr);
            cards.forEach(function (c) {
                if (seen.indexOf(c) < 0 && c.hits.some(function (h) { return h.skill === s; })) seen.push(c);
            });
        });
        cards = seen;
        cards.forEach(function (c) { list.appendChild(c.li); });
        how.textContent = T[key + "How"];
    }

    function pick(value, ok) { return ok.indexOf(value) >= 0 ? value : ""; }
    function read() {
        var p = new URLSearchParams(location.search);
        return {
            skill: pick(p.get("skill"), skills.map(function (s) { return s.id; })),
            judge: pick(p.get("judge"), ["yes", "near", "case"]),
            view: pick(p.get("view"), ["table"]), sort: pick(p.get("sort"), ["core"]), q: p.get("q") || ""
        };
    }
    var state = read();

    function url(s) {
        var p = new URLSearchParams(location.search);
        ["skill", "judge", "view", "sort", "q"].forEach(function (k) {
            p.delete(k);
            if (s[k].trim()) p.set(k, s[k].trim());
        });
        var qs = p.toString();
        return location.pathname + (qs ? "?" + qs : "") + location.hash;
    }

    function render() {
        arrange();
        var words = norm(state.q).split(/\s+/).filter(Boolean);
        var has = function (text) { return words.every(function (w) { return text.indexOf(w) >= 0; }); };
        var active = !!(state.skill || state.judge || words.length);
        var asTable = state.view === "table";
        var n = 0, held = 0, total = asTable ? skills.length : cards.length;
        skills.forEach(function (s) {
            var ok = (!state.skill || s.id === state.skill) && (!state.judge || s.judges[state.judge]) && has(s.text);
            s.tr.hidden = !ok;
            if (asTable && ok) n += 1;
        });
        cards.forEach(function (c) {
            var hits = c.hits.filter(function (h) {
                return (!state.skill || h.skill.id === state.skill) && (!state.judge || h.judge === state.judge) &&
                    has(norm([h.skill.name, c.a.textContent, h.desc].join(" ")));
            });
            c.li.hidden = !hits.length;
            if (!hits.length || asTable) return;
            c.desc.textContent = hits.map(function (h) { return h.desc; }).filter(function (d, i, all) { return all.indexOf(d) === i; }).join(en ? " / " : "／");
            n += 1;
            if (!active && !expanded && n > FIRST) { c.li.hidden = true; held += 1; }
        });
        var one = skills.filter(function (s) { return s.id === state.skill; })[0];
        about.textContent = "";
        if (one && !asTable) {
            about.appendChild(el("p", "sf-about__name", one.name));
            about.appendChild(el("p", "sf-about__place", one.place));
            var miss = el("p", "sf-about__missing", T.missing);
            Array.prototype.forEach.call(one.tr.cells[2].childNodes, function (k) { miss.appendChild(k.cloneNode(true)); });
            about.appendChild(miss);
        }
        about.hidden = !one || asTable;
        list.hidden = asTable || !n;
        box.hidden = !asTable || !n;
        var back = expanded && !active && !asTable && n > FIRST;
        more.hidden = !held && !back;
        more.setAttribute("aria-expanded", String(back));
        more.textContent = back ? T.less.replace("{n}", FIRST) : T.more.replace("{n}", held);
        empty.hidden = n > 0;
        chips.forEach(function (c) { c.b.setAttribute("aria-pressed", String(state[c.key] === c.value)); });
        if (q.value !== state.q) q.value = state.q;
        count.textContent = T.count.replace("{n}", n).replace("{all}", total);
        reset.hidden = !active;
    }

    function set(patch, push) {
        Object.keys(patch).forEach(function (k) { state[k] = patch[k]; });
        var u = url(state);
        if (u !== location.pathname + location.search + location.hash) history[push ? "pushState" : "replaceState"](null, "", u);
        render();
    }

    q.addEventListener("input", function () { set({ q: q.value }, false); });
    form.addEventListener("submit", function (ev) { ev.preventDefault(); });
    window.addEventListener("popstate", function () { state = read(); render(); });
    render();
})();
