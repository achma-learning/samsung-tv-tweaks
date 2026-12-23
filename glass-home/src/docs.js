/* "Documentaires": your chosen YouTube channels, each showing its latest video.
 * OK opens TizenTube (it cannot jump to the video).
 * YouTube is only contacted while this screen is opened. */
(function () {
  'use strict';
  var GH = window.GH, cfg = GH.config, html = document.documentElement;
  var root = document.getElementById('docs');
  var KEY = 'gh.docs.v1', FRESH = 30 * 60 * 1000, COLS = 3;
  var ID = /^[\w-]{11}$/;
  var M = ['janv.', 'févr.', 'mars', 'avr.', 'mai', 'juin', 'juil.', 'août', 'sept.', 'oct.', 'nov.', 'déc.'];
  var cards = [], focus = 0, say = function () {}, cache = {};
  try { cache = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) { cache = {}; }

  function isOpen() { return root.classList.contains('open'); }
  function el(tag, cls, parent) { var e = document.createElement(tag); if (cls) e.className = cls; parent.appendChild(e); return e; }

  function build() {
    el('div', 'docs-title', root).textContent = 'Documentaires';
    var grid = el('div', 'docs-grid', root);
    (cfg.channels || []).forEach(function (ch) {
      var c = el('div', 'doc', grid), pic = el('div', 'doc-pic', c);
      var img = el('img', 'doc-thumb', pic), date = el('div', 'doc-date', pic), row = el('div', 'doc-row', c);
      el('img', 'doc-logo', row).src = 'img/ch-' + ch.key + '.jpg';
      var txt = el('div', 'doc-text', row);
      el('div', 'doc-name', txt).textContent = ch.name;
      var title = el('div', 'doc-title', txt);
      title.dir = 'auto';
      img.onerror = function () { img.style.visibility = 'hidden'; };
      img.onload = function () { img.style.visibility = ''; };
      cards.push({ ch: ch, box: c, img: img, date: date, title: title });
    });
  }
  function show(card) {
    var v = cache[card.ch.key], id = v ? v.id : card.ch.video;
    var src = 'https://i.ytimg.com/vi/' + id + '/hqdefault.jpg';
    if (card.img.getAttribute('src') !== src || card.img.style.visibility === 'hidden') card.img.src = src;
    card.title.textContent = v ? v.title : 'Dernières vidéos';
    var d = v ? new Date(v.date) : null;
    card.date.textContent = d && !isNaN(d) ? d.getDate() + ' ' + M[d.getMonth()] + ' ' + d.getFullYear() : '';
  }
  function refresh(card) {
    var old = cache[card.ch.key];
    if (old && Math.abs(Date.now() - old.at) < FRESH) return;
    var x = new XMLHttpRequest();
    x.open('GET', 'https://www.youtube.com/feeds/videos.xml?playlist_id=' + card.ch.list);
    x.timeout = 15000;
    x.onload = function () {
      if (x.status !== 200) return;
      try {
        var e = new DOMParser().parseFromString(x.responseText, 'text/xml').getElementsByTagName('entry')[0];
        var get = function (n) { return e.getElementsByTagName(n)[0].textContent; };
        var id = get('yt:videoId');
        if (!ID.test(id)) return;
        cache[card.ch.key] = { id: id, title: get('title').normalize('NFKC').slice(0, 200), date: get('published'), at: Date.now() };
        try { localStorage.setItem(KEY, JSON.stringify(cache)); } catch (err) { /* ignore */ }
        show(card);
      } catch (err) { /* keep what is shown */ }
    };
    x.send();
  }
  function setFocus(i) {
    if (i < 0 || i >= cards.length) return;
    focus = i;
    cards.forEach(function (c, n) { c.box.classList.toggle('focused', n === i); });
  }
  function open() { if (!cards.length) build(); cards.forEach(function (c) { show(c); refresh(c); }); setFocus(focus); root.classList.add('open'); }
  function close() { root.classList.remove('open'); }
  // TizenTube ignores video links on this TV, so OK simply opens it.
  function play() {
    GH.platform.launchApp(cfg.apps[0].ids[0]).catch(function () { say('Impossible d’ouvrir TizenTube', 6000); });
  }
  // stopPropagation (not Immediate): the screensaver, also on window, still sees the key.
  function onKey(e) {
    if (!isOpen() || html.classList.contains('ambient')) return;
    e.stopPropagation(); e.preventDefault();
    if (e.type !== 'keydown') return;
    var k = e.keyCode, col = focus % COLS;
    if (k === 10009 || k === 27) { if (!e.repeat) close(); }
    else if (k === 13) { if (!e.repeat) play(cards[focus]); }
    else if (k === 37 && col > 0) setFocus(focus - 1);
    else if (k === 39 && col < COLS - 1) setFocus(focus + 1);
    else if (k === 38) setFocus(focus - COLS);
    else if (k === 40) setFocus(focus + COLS);
  }
  window.addEventListener('keydown', onKey, true);
  window.addEventListener('keyup', onKey, true);

  GH.docs = { open: open, close: close, isOpen: isOpen, init: function (toast) { say = toast; } };
  // Back on the home screen: leave the app, which shows Samsung's own screen.
  GH.leave = function () {
    if (typeof window.tizen === 'undefined') { say('Retour : quitter Glass Home'); return; }
    try { window.tizen.application.getCurrentApplication().exit(); } catch (e) { /* ignore */ }
  };
}());
