/* «Машина времени»: радио, которое ловит не станции, а годы.
   Радио включается табличкой, как раньше. Пока оно играет, нажатие на экранчик открывает шкалу и колесо,
   второе нажатие возвращает обычное радио. Шкала и колесо — те же, что в игре на телефонах (party-view.js). */
(function () {
  'use strict';
  var R = window.HSRadio, V = window.HSView, box = document.getElementById('ry'), lcd = document.getElementById('lcd'), hintEl = document.getElementById('lcdYr'), deck = document.getElementById('deck');
  if (!R || !V || !V.wheel || !box || !lcd) return;
  var MIN_SONGS = 4, MAX_WIDE = 6, SLOTS = 4, esc = V.esc;
  var on = false, ui = null, by = null, range = null, year = 1986, found = null, tuneT = null, hintT = null, hintOff = null, keysBox = null;
  try { var y0 = +localStorage.getItem('hs-year'); if (y0) year = y0; } catch (e) {}

  /* ---------- песни по годам: из всех колод, без повторов ---------- */
  function index() {
    if (by) return; by = {}; var seen = {};
    R.songs().forEach(function (s) {
      var k = (s.artist + '|' + s.title).toLowerCase(); if (!s.year || seen[k]) return; seen[k] = 1; (by[s.year] = by[s.year] || []).push(s);
    });
    var ys = Object.keys(by).map(Number); range = [Math.min.apply(0, ys), Math.max.apply(0, ys)];
    year = Math.max(range[0], Math.min(range[1], year));
  }
  /* если на год песен мало, радио берёт и соседние годы */
  function around(y) {
    var a = y, b = y, l = (by[y] || []).slice();
    while (l.length < MIN_SONGS && b - y < MAX_WIDE) { a--; b++; l = l.concat(by[a] || [], by[b] || []); }
    a = Math.max(a, range[0]); b = Math.min(b, range[1]);
    return { y: y, a: a, b: b, list: l, wide: a !== b };
  }
  function count(n) { var d = n % 10, h = n % 100; return n + (d === 1 && h !== 11 ? ' песня' : d > 1 && d < 5 && (h < 12 || h > 14) ? ' песни' : ' песен'); }

  /* ---------- шипение эфира, пока крутят колесо ---------- */
  var ac = null, hiss = null;
  function hissOn() {
    if (hiss) { clearTimeout(hiss.end); hiss.end = null; hiss.g.gain.cancelScheduledValues(ac.currentTime); hiss.g.gain.setTargetAtTime(0.16, ac.currentTime, 0.04); return; }
    try {
      var A = window.AudioContext || window.webkitAudioContext; ac = ac || new A(); if (ac.state !== 'running') ac.resume();
      var n = ac.sampleRate * 2, b = ac.createBuffer(1, n, ac.sampleRate), d = b.getChannelData(0), i, crack = 0;
      for (i = 0; i < n; i++) { if (Math.random() < 0.0004) crack = 1; crack *= 0.985; d[i] = (Math.random() * 2 - 1) * (0.45 + 0.2 * Math.sin(i / 5200)) + (Math.random() * 2 - 1) * crack; }
      var s = ac.createBufferSource(), f = ac.createBiquadFilter(), g = ac.createGain(), o = ac.createOscillator(), og = ac.createGain();
      s.buffer = b; s.loop = true; f.type = 'bandpass'; f.frequency.value = 1500; f.Q.value = 0.6; g.gain.value = 0.0001;
      o.type = 'sine'; o.frequency.value = 700; og.gain.value = 0.05;   /* далёкий свист станции */
      s.connect(f); f.connect(g); o.connect(og); og.connect(g); g.connect(ac.destination); s.start(); o.start();
      g.gain.setTargetAtTime(0.16, ac.currentTime, 0.04); hiss = { s: s, o: o, g: g, f: f, end: null };
    } catch (e) { hiss = null; }
  }
  function hissAt(p) { if (!hiss) return; var q = Math.abs(p - Math.round(p)); hiss.f.frequency.setTargetAtTime(900 + 1500 * Math.abs(Math.sin(p * 1.7)), ac.currentTime, 0.05); hiss.o.frequency.setTargetAtTime(350 + 1900 * q, ac.currentTime, 0.03); }
  function hissOff(ms) {
    if (!hiss || hiss.end) return; var h = hiss; h.g.gain.setTargetAtTime(0.0001, ac.currentTime, ms / 3000);
    h.end = setTimeout(function () { try { h.s.stop(); h.o.stop(); } catch (e) {} if (hiss === h) hiss = null; }, ms + 100);
  }

  /* ---------- закреплённые годы ---------- */
  function load() { try { var l = JSON.parse(localStorage.getItem('hs-years')); if (Array.isArray(l)) return l.filter(function (x) { return x && x.y; }).slice(0, SLOTS); } catch (e) {} return []; }
  function store(l) { try { localStorage.setItem('hs-years', JSON.stringify(l)); } catch (e) {} drawKeys(); }
  function drawKeys() {
    if (!keysBox) return; var l = load(), s = '', shownPlus = false;
    for (var i = 0; i < SLOTS; i++) {
      var k = l[i];
      if (k) s += '<button type="button" data-i="' + i + '" class="' + (k.y === year ? 'on' : '') + '" aria-label="' + esc((k.n || 'Мой год') + ', ' + k.y) + '">' + (k.n ? '<i class="tp" style="font-size:' + (k.n.length > 10 ? 12.5 : k.n.length > 8 ? 15 : k.n.length > 6 ? 18 : 21) + 'px">' + esc(k.n) + '</i>' : '') + '<b class="' + (k.n ? '' : 'big') + '">' + k.y + '</b></button>';
      else { s += '<button type="button" data-i="-1" class="add" aria-label="Закрепить ' + year + ' год">+' + (shownPlus ? '' : '<small>закрепить</small>') + '</button>'; shownPlus = true; }
    }
    keysBox.innerHTML = s;
  }
  function ask(i) {
    var l = load(), k = l[i], y = k ? k.y : year, panel = deck.querySelector('.panel'), d = document.createElement('div');
    d.className = 'pt-dim';
    d.innerHTML = '<div class="pt-dlg ry-dlg" role="dialog" aria-modal="true"><h2>' + y + ' год</h2><p>Что это за год для вас?</p><input class="pt-in" maxlength="12" autocomplete="off" aria-label="Подпись" placeholder="Подпись" value="' + esc(k ? k.n : '') + '">' +
      '<div class="ry-ch">' + ['Выпускной', 'Свадьба', 'Армия', 'Юность', 'Дочка', 'Сын'].map(function (t) { return '<button type="button" class="w">' + t + '</button>'; }).join('') + '</div>' +
      '<div class="bt">' + (k ? '<button type="button" class="r" data-a="del">Убрать</button>' : '<button type="button" class="w" data-a="no">Отмена</button>') + '<button type="button" data-a="ok">Готово</button></div></div>';
    panel.appendChild(d); var inp = d.querySelector('input');
    function shut() { d.remove(); }
    function ok() { var n = inp.value.trim(); if (k) k.n = n; else l.push({ y: y, n: n }); shut(); store(l); if (window.hsCount && !k) hsCount('radio-moy-god', 'Закреплён год в радио'); }
    d.addEventListener('click', function (e) {
      if (e.target === d) { shut(); return; } var b = e.target.closest('button'); if (!b) return;
      if (b.dataset.a === 'ok') ok(); else if (b.dataset.a === 'no') shut(); else if (b.dataset.a === 'del') { l.splice(i, 1); shut(); store(l); } else { inp.value = b.textContent; }
    });
    inp.addEventListener('keydown', function (e) { if (e.key === 'Enter') ok(); else if (e.key === 'Escape') shut(); });
  }

  /* ---------- панель ---------- */
  function build() {
    box.innerHTML = '<div class="pt-face"><i class="sc a"></i><i class="sc b"></i><i class="sc c1"></i><i class="sc d"></i><div class="pt-glass"><div class="pt-lcd big"><div class="lt"><span class="l"></span><span class="r"></span></div><b class="y"></b></div><div class="pt-sc"></div><div class="ry-now" aria-live="polite"></div></div><div class="pt-kn"></div><div class="ry-keys"></div></div>';
    function q(x) { return box.querySelector(x); }
    ui = { y: q('.pt-lcd .y'), l: q('.lt .l'), r: q('.lt .r'), now: q('.ry-now') }; keysBox = q('.ry-keys');
    ui.w = V.wheel(q('.pt-kn'));
    ui.s = V.scale(q('.pt-sc'), { range: range, cards: [], year: year, onyear: function (y) { ui.y.textContent = y; }, onpos: function (p, user) { ui.w.turn(p); if (user && on) turning(p); } });
    ui.w.bind(ui.s); ui.y.textContent = year;
    keysBox.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return; var i = +b.dataset.i;
      if (i < 0) { ask(-1); return; }
      var k = load()[i]; if (!k) return;
      if (k.y === ui.s.get()) ask(i); else ui.s.set(k.y, 700);   /* свой год: шкала доезжает сама; повторное нажатие — изменить подпись */
    });
  }
  var spinning = false;
  function turning(p) {
    if (!spinning) { spinning = true; R.hush(); box.classList.add('tune'); ui.l.textContent = 'Настройка…'; ui.r.textContent = ''; ui.now.textContent = 'ш-ш-ш… ш-ш-ш…'; }
    hissOn(); hissAt(p); clearTimeout(tuneT); tuneT = setTimeout(caught, 480);
  }
  function caught() {
    var p = ui.s.pos(); if (Math.abs(p - Math.round(p)) > 0.02) { tuneT = setTimeout(caught, 160); return; }
    spinning = false; tune(ui.s.get());
  }
  function label() {
    var m = load().filter(function (k) { return k.y === year && k.n; })[0];
    ui.l.textContent = found.wide ? found.a + '–' + found.b : m ? m.n : 'Песни года'; ui.r.textContent = count(found.list.length);
  }
  function tune(y) { year = y; found = around(y); try { localStorage.setItem('hs-year', y); } catch (e) {} label(); drawKeys(); R.next(); }

  var hooks = {
    songs: function () { return found.list; },
    tuning: function () { hissOn(); hissOff(900); box.classList.add('tune'); ui.now.textContent = 'Ловлю волну…'; },
    song: function (s) { box.classList.remove('tune'); ui.now.innerHTML = '<b>' + esc(s.artist) + '</b><span>«' + esc(s.title) + '»' + (found.wide ? ' · ' + s.year : '') + '</span>'; },
    close: function () { shut(); R.forget(); }
  };
  function open() {
    index(); on = true; deck.classList.add('year-on'); box.hidden = false; V.unlock();
    if (!ui) build(); else if (ui.s.get() !== year) ui.s.set(year);
    R.state.year = hooks; tune(year); hint();
    if (window.hsCount) hsCount('radio-gody', 'Машина времени');
  }
  function shut() { on = false; spinning = false; clearTimeout(tuneT); hissOff(120); R.state.year = null; deck.classList.remove('year-on'); box.hidden = true; var d = deck.querySelector('.ry-dlg'); if (d) d.parentNode.remove(); }

  /* ---------- подсказка на экранчике ---------- */
  function hint() {
    clearInterval(hintT); clearTimeout(hintOff); lcd.classList.remove('yr');
    if (!R.state.on) return;
    hintEl.textContent = on ? '‹ Назад' : 'Год ›';
    function blink() { lcd.classList.add('yr'); hintOff = setTimeout(function () { lcd.classList.remove('yr'); }, 2600); }
    hintOff = setTimeout(blink, on ? 4000 : 1300); hintT = setInterval(blink, 9000);
  }
  function press() { if (!R.state.on || !R.songs().length) return; if (on) { hooks.close(); hint(); R.next(); } else open(); }
  lcd.addEventListener('click', press);
  lcd.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); press(); } });
  window.HSYears = {
    radio: function (v) {
      lcd.classList.toggle('tap', v);
      if (v) { lcd.setAttribute('role', 'button'); lcd.tabIndex = 0; lcd.setAttribute('aria-label', 'Выбрать год'); }
      else { lcd.removeAttribute('role'); lcd.removeAttribute('tabindex'); lcd.removeAttribute('aria-label'); }
      hint();
    }
  };
})();
