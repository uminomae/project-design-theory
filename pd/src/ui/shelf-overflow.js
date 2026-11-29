// HOME のモジュールの木（棚）が 10 件を超えたら、先頭の 10 件だけを出し、残りは「その他（N 件）」からモーダルで開く
// （pjdhiro 2026-11-29・付箋 i20261129204000xx3）。
// 件数は木の行（li）を上から数える。親の下の子も一件。並びの順は変えない。
// 隠すのは JavaScript が動いたときだけ。HTML には全件が入ったままなので、noscript・機械向けの読み取りでは全件が読める。

export const SHELF_LIMIT = 10;

const HIDDEN = 'shelf-overflow';
const EMPTY = 'shelf-overflow-empty';

function groupKeyOf(list, index) {
    const head = list.parentElement?.querySelector(':scope > .shelf-group__title a, :scope > .card-sub__title a');
    const href = head?.getAttribute('href') || '';
    const base = href.split('/').pop().replace(/\.html$/, '');
    return base || `shelf-${index + 1}`;
}

function groupTitleOf(list) {
    const head = list.parentElement?.querySelector(':scope > .shelf-group__title, :scope > .card-sub__title');
    return head ? head.textContent.trim() : '';
}

export function createShelfOverflow({ modalElement, translate, limit = SHELF_LIMIT }) {
    const groups = new Map();
    const titleEl = modalElement?.querySelector('#shelf-more-modal-title');
    const countEl = modalElement?.querySelector('#shelf-more-modal-count');
    const bodyEl = modalElement?.querySelector('#shelf-more-body');
    let activeKey = null;

    const lists = Array.from(document.querySelectorAll('main ul.shelf-group__list'));
    lists.forEach((list, index) => {
        const rows = Array.from(list.querySelectorAll('li'));
        if (rows.length <= limit) return;

        // li は上から（深さ優先で）並ぶので、limit 番より後ろの行を隠すと、隠した親の子もみな後ろにある
        rows.forEach((row, i) => {
            if (i >= limit) row.classList.add(HIDDEN);
        });
        // 親が見えていて、子がみな隠れたら、子の枠（左の線）も隠す
        list.querySelectorAll('ul.shelf-group__children').forEach((ul) => {
            const kids = Array.from(ul.children);
            if (kids.length && kids.every((li) => li.classList.contains(HIDDEN))) ul.classList.add(EMPTY);
        });

        const key = groupKeyOf(list, index);
        const wrap = document.createElement('p');
        wrap.className = 'shelf-more-wrap';
        const button = document.createElement('button');
        button.type = 'button';
        button.className = 'log-more shelf-more';
        button.dataset.shelfMore = key;
        button.setAttribute('aria-haspopup', 'dialog');
        button.setAttribute('aria-controls', 'shelf-more-modal');
        wrap.appendChild(button);
        list.insertAdjacentElement('afterend', wrap);

        groups.set(key, { list, button, rest: rows.length - limit });
    });

    function countLabel(n) {
        return translate('shelf.moreCount').replace('{n}', String(n));
    }

    function refreshButtons() {
        for (const { button, rest } of groups.values()) {
            button.textContent = translate('shelf.more').replace('{n}', String(rest));
        }
    }

    // 残りの行だけを写す。残りの行の親（先頭の 10 件に入った親）は、つながりが分かるよう薄く残す
    function buildRest(list) {
        const clone = list.cloneNode(true);
        clone.querySelectorAll('li').forEach((li) => {
            const isRest = li.classList.contains(HIDDEN);
            const hasRest = li.querySelector(`li.${HIDDEN}`);
            if (!isRest && !hasRest) {
                li.remove();
            } else if (!isRest) {
                li.classList.add('shelf-more__context');
            }
        });
        clone.querySelectorAll(`.${HIDDEN}`).forEach((el) => el.classList.remove(HIDDEN));
        clone.querySelectorAll(`.${EMPTY}`).forEach((el) => el.classList.remove(EMPTY));
        return clone;
    }

    function render(key) {
        const group = groups.get(key);
        if (!group || !bodyEl) return false;
        if (titleEl) titleEl.textContent = groupTitleOf(group.list);
        if (countEl) countEl.textContent = countLabel(group.rest);
        bodyEl.replaceChildren(buildRest(group.list));
        return true;
    }

    refreshButtons();

    return {
        has: (key) => groups.has(key),
        keys: () => Array.from(groups.keys()),
        buttonFor: (key) => groups.get(key)?.button || null,
        render(key) {
            const ok = render(key);
            if (ok) activeKey = key;
            return ok;
        },
        clear() {
            activeKey = null;
        },
        activeKey: () => activeKey,
        refresh() {
            refreshButtons();
            if (activeKey) render(activeKey);
        },
    };
}
