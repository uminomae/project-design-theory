/* 概念ページ「負債とは」（reader/debt.html）の、会計と金融でいう負債の図（<figure data-cd-debt-3d>）に「3Dで見る」を付ける。
   平らな図（SVG）はそのまま残し、押したときだけ cd-debt-3d.js（three.js）を読み込む。
   読み込めない・WebGL が使えないときは、平らな図のまま断りを出す。 */
(function () {
  'use strict';
  // 英語版（<html lang="en">）のときだけ、英語の字を出す
  var EN = document.documentElement.lang === 'en';
  function tr(ja, en) { return EN ? en : ja; }
  var SCRIPT = document.currentScript;
  var VIEW_URL = new URL('./cd-debt-3d.js', SCRIPT ? SCRIPT.src : location.href).href;

  function setup(fig) {
    var bar = document.createElement('div');
    bar.className = 'cdd-bar';
    bar.innerHTML = '<button type="button" class="cdd-bar__toggle" aria-pressed="false">' + tr('3Dで見る', 'View in 3D') + '</button>' +
      '<p class="cdd-bar__status" role="status" hidden></p>';
    fig.insertBefore(bar, fig.firstChild);
    var toggle = bar.querySelector('.cdd-bar__toggle'), status = bar.querySelector('.cdd-bar__status');
    var view = null;
    function show(on) {
      toggle.textContent = on ? tr('2Dに戻す', 'Back to 2D') : tr('3Dで見る', 'View in 3D');
      toggle.setAttribute('aria-pressed', on ? 'true' : 'false');
    }
    toggle.addEventListener('click', function () {
      if (view) { show(view.toggle()); return; }
      toggle.disabled = true;
      status.hidden = false;
      status.textContent = tr('3D表示を準備しています。', 'Preparing the 3D view.');
      import(VIEW_URL).then(function (m) {
        view = m.createView(fig);
        status.hidden = true;
        show(view.toggle());
      }).catch(function () {
        status.textContent = tr('3Dを表示できないため、平らな図を表示しています。', 'The 3D view cannot be shown, so the flat figure is shown.');
      }).then(function () { toggle.disabled = false; });
    });
  }

  function init() {
    Array.prototype.forEach.call(document.querySelectorAll('figure[data-cd-debt-3d]:not([data-cdd-ready])'), function (fig) {
      fig.setAttribute('data-cdd-ready', '1');
      setup(fig);
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
