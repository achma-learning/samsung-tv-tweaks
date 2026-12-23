/* This month's calendar, top left. Monday first. */
(function () {
  'use strict';
  var root = document.getElementById('calendar'), shown = '';
  var M = ['Janvier', 'Février', 'Mars', 'Avril', 'Mai', 'Juin', 'Juillet', 'Août', 'Septembre', 'Octobre', 'Novembre', 'Décembre'];
  function add(p, cls, text) { var e = document.createElement('div'); e.className = cls; e.textContent = text; p.appendChild(e); return e; }
  function draw() {
    var n = new Date(), y = n.getFullYear(), m = n.getMonth(), key = y + '-' + m + '-' + n.getDate();
    if (key === shown) return;
    shown = key;
    root.textContent = '';
    add(root, 'cal-title', M[m] + ' ' + y);
    var g = add(root, 'cal-grid', '');
    ['L', 'M', 'M', 'J', 'V', 'S', 'D'].forEach(function (d) { add(g, 'cal-head', d); });
    var first = (new Date(y, m, 1).getDay() + 6) % 7, days = new Date(y, m + 1, 0).getDate(), i;
    for (i = 0; i < first; i++) add(g, 'cal-day', '');
    for (i = 1; i <= days; i++) add(g, 'cal-day' + (i === n.getDate() ? ' today' : '') + ((first + i - 1) % 7 > 4 ? ' weekend' : ''), String(i));
  }
  draw();
  setInterval(draw, 30000);
  document.addEventListener('visibilitychange', function () { if (!document.hidden) draw(); });
}());
