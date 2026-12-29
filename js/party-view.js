/* Игра на телефонах: общие части экрана для ведущего и гостя — шкала с ручкой, мини-кассеты, списки. */
(function () {
  'use strict';
  var C = window.HSParty;
  var COL = ['#b8323a', '#1f6d6b', '#c77a12', '#3a4c8f', '#8a3f7a', '#5d7a2c', '#a34a00', '#2f6f9a'];
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function color(code) { var h = 0; code = String(code); for (var i = 0; i < code.length; i++) h = (h * 31 + code.charCodeAt(i)) >>> 0; return COL[h % COL.length]; }
  function yy(y) { return ('0' + (y % 100)).slice(-2); }
  /* мини-кассета 34×28 с годом; kind: '' | 'new' | 'gold' */
  function mini(y, col, kind, n) {
    return (kind ? '<rect x="-3" y="-3" width="40" height="34" rx="6" fill="' + (kind === 'gold' ? '#ffd34d' : '#a6e36e') + '"/>' : '') +
      '<rect width="34" height="28" rx="4" fill="' + col + '"/><rect x="3" y="3" width="28" height="16" rx="2" fill="#f3ecdc"/><text x="17" y="16.300" text-anchor="middle" font-size="15.500" font-weight="700" fill="#2a1d14">' + yy(y) + '</text>' +
      (n > 1 ? '<text x="17" y="27" text-anchor="middle" font-size="9.500" font-weight="700" fill="#fff">× ' + n + '</text>' : '<circle cx="11" cy="23.500" r="2.200" fill="#f3ecdc"/><circle cx="23" cy="23.500" r="2.200" fill="#f3ecdc"/>');
  }
  /* карты одного года складываются стопкой */
  function stacks(cards) {
    var m = {}, o = [];
    cards.forEach(function (c) { var s = m[c.y]; if (!s) { s = m[c.y] = { y: c.y, c: c.c, n: 0, g: 0 }; o.push(s); } s.n++; if (c.g) s.g = 1; });
    return o.sort(function (a, b) { return a.y - b.y; });
  }
  var PX = 13;
  /* полоса шкалы целиком; окно двигает её под неподвижной стрелкой */
  function strip(range, cards, hot) {
    var a = range[0], b = range[1], pad = 200, w = (b - a) * PX + pad * 2, rows = [-99, -99, -99], used = 0, s = '', o = '';
    function px(y) { return pad + (y - a) * PX; }
    for (var y = a; y <= b; y++) {
      var big = y % 5 === 0, x = px(y);
      s += '<path d="M' + x + ' ' + (big ? 34 : 45) + 'V60" stroke="' + (big ? '#ffe9b8' : '#b89a5c') + '" stroke-width="' + (big ? 2.2 : 1.3) + '"/>';
      if (big) s += '<text x="' + x + '" y="24" text-anchor="middle" fill="#ffe9b8" font-size="18" font-weight="700">' + y + '</text>';
    }
    stacks(cards).forEach(function (c) {
      var x = px(c.y), r = 0; while (r < 2 && x - rows[r] < 38) r++; rows[r] = x; used = Math.max(used, r + 1);
      var t = 72 + r * 32, k = c.c === hot ? (c.g ? 'gold' : 'new') : c.g ? 'gold' : '';
      s += '<path d="M' + x + ' 60V' + t + '" stroke="' + (k === 'gold' ? '#ffd34d' : k ? '#a6e36e' : '#e9dcc0') + '" stroke-width="2"/>';
      o += '<g transform="translate(' + (x - 17) + ' ' + t + ')">' + mini(c.y, color(c.c), k, c.n) + '</g>';
    });
    var h = 78 + Math.max(1, used) * 32;
    return { html: s + o, w: w, h: h, px: px };
  }
  /* шкала: o = { range, cards, year, hot, still }. still — только смотреть */
  function scale(box, o) {
    var st = strip(o.range, o.cards, o.hot), a = o.range[0], b = o.range[1], wide = b - a > 22, year = o.year, pos = o.year, W = 0, anim = 0;
    var years = o.cards.map(function (c) { return c.y; });
    box.innerHTML = '<div class="pt-scale' + (o.still ? ' still' : '') + '" style="height:' + st.h + 'px"' + (o.still ? '' : ' role="slider" tabindex="0" aria-label="Год" aria-valuemin="' + a + '" aria-valuemax="' + b + '"') + '>' +
      '<svg class="st" width="' + st.w + '" height="' + st.h + '" viewBox="0 0 ' + st.w + ' ' + st.h + '" aria-hidden="true"><rect class="gap" y="30" height="32" rx="3" fill="#ffd34d" fill-opacity=".26"/>' + st.html + '</svg>' + (o.still && o.year == null ? '' : '<i class="nd"></i>') + '</div>' +
      (wide ? '<svg class="pt-over" width="100%" height="26" aria-hidden="true"></svg>' : '');
    var el = box.querySelector('.pt-scale'), svg = box.querySelector('.st'), gap = box.querySelector('.gap'), ov = box.querySelector('.pt-over');
    function width() { return W || (W = el.clientWidth || 314); }
    function drawOver() {
      if (!ov) return; var w = width(), p = 10, k = (w - p * 2) / (b - a), half = w / 2 / PX, s = '<rect x="' + p + '" y="12" width="' + (w - 2 * p) + '" height="2" fill="#7a6236"/>';
      var x0 = Math.max(p, p + (pos - half - a) * k), x1 = Math.min(w - p, p + (pos + half - a) * k);
      s += '<rect x="' + x0 + '" y="3" width="' + (x1 - x0) + '" height="20" rx="4" fill="#ffe9b8" fill-opacity=".16" stroke="#b89a5c" stroke-width="1"/>';
      stacks(o.cards).forEach(function (c) { s += '<circle cx="' + (p + (c.y - a) * k) + '" cy="13" r="4" fill="' + (c.g ? '#ffd34d' : '#f3ecdc') + '"/>'; });
      ov.innerHTML = s + '<rect x="' + (p + (pos - a) * k - 1.5) + '" y="1" width="3" height="24" rx="1.500" fill="#ff4a36"/>';
    }
    function put() { svg.style.transform = 'translateX(' + (width() / 2 - st.px(pos)).toFixed(2) + 'px)'; drawOver(); }
    function light() {
      if (o.still || years.indexOf(year) >= 0 || !years.length) { gap.setAttribute('width', 0); return; }
      var lo = a - 14, hi = b + 14; years.forEach(function (c) { if (c < year && c > lo) lo = c; if (c > year && c < hi) hi = c; });
      gap.setAttribute('x', st.px(lo)); gap.setAttribute('width', st.px(hi) - st.px(lo));
    }
    function clamp(v) { return Math.max(a, Math.min(b, v)); }
    function report(y) { if (y === year) return; year = y; el.setAttribute('aria-valuenow', y); light(); if (navigator.vibrate) try { navigator.vibrate(4); } catch (e) {} if (o.onyear) o.onyear(y); }
    function glide(to, ms) {
      cancelAnimationFrame(anim); var from = pos, t0 = performance.now(); ms = ms || 160;
      (function step(n) { var k = Math.min(1, (n - t0) / ms); pos = from + (to - from) * (1 - Math.pow(1 - k, 3)); put(); if (k < 1) anim = requestAnimationFrame(step); })(t0);
    }
    function set(y, ms) { y = clamp(Math.round(y)); report(y); glide(y, ms); }
    if (!o.still) {
      var d = null;
      el.addEventListener('pointerdown', function (e) { cancelAnimationFrame(anim); d = { x: e.clientX, p: pos, k: el.getBoundingClientRect().width / width() || 1, moved: false }; try { el.setPointerCapture(e.pointerId); } catch (x) {} });
      el.addEventListener('pointermove', function (e) { if (!d) return; var dx = (e.clientX - d.x) / d.k; if (Math.abs(dx) > 4) d.moved = true; if (!d.moved) return; pos = clamp(d.p - dx / PX); put(); report(Math.round(pos)); });
      var up = function (e) {
        if (!d) return; var q = d; d = null;
        if (q.moved) { glide(year); return; }
        if (e.type === 'pointerup') { var r = el.getBoundingClientRect(); set(pos + ((e.clientX - r.left) / q.k - width() / 2) / PX, 220); }   /* касание шкалы — прыжок к этому году */
      };
      el.addEventListener('pointerup', up); el.addEventListener('pointercancel', up);
      el.addEventListener('keydown', function (e) { var k = { ArrowLeft: -1, ArrowDown: -1, ArrowRight: 1, ArrowUp: 1, PageDown: -10, PageUp: 10 }[e.key]; if (k) { e.preventDefault(); set(year + k); } });
      if (ov) {
        var od = false, jump = function (e, ms) { var r = ov.getBoundingClientRect(), k = r.width / width(); set(a + ((e.clientX - r.left) / k - 10) / (width() - 20) * (b - a), ms); };
        ov.addEventListener('pointerdown', function (e) { od = true; try { ov.setPointerCapture(e.pointerId); } catch (x) {} jump(e, 260); });
        ov.addEventListener('pointermove', function (e) { if (od) jump(e, 60); });
        ['pointerup', 'pointercancel'].forEach(function (t) { ov.addEventListener(t, function () { od = false; }); });
      }
    }
    el.setAttribute('aria-valuenow', year); light(); put();
    return { get: function () { return year; }, set: set, move: function (n) { set(year + n); } };
  }
  /* ручка: один год — 15 градусов */
  function knob(box, onstep) {
    var t = ''; for (var i = 0; i < 360; i += 8) t += '<path d="M0 -86V-74" stroke="#77736c" stroke-width="5" transform="rotate(' + i + ')"/>';
    box.innerHTML = '<svg class="pt-knob" viewBox="-95 -95 190 190" aria-hidden="true"><circle r="93" fill="#0d0c0b"/><g class="r">' + t + '<circle r="73" fill="#c2beb6"/><circle r="66" fill="#d6d2ca"/><circle r="50" fill="#bcb8b0"/><circle cx="26" cy="-34" r="9" fill="#5b5751"/></g></svg>';
    var el = box.querySelector('svg'), g = box.querySelector('.r'), ang = 0, acc = 0, last = null;
    function at(e) { var r = el.getBoundingClientRect(); return Math.atan2(e.clientY - r.top - r.height / 2, e.clientX - r.left - r.width / 2) * 180 / Math.PI; }
    el.addEventListener('pointerdown', function (e) { last = at(e); acc = 0; try { el.setPointerCapture(e.pointerId); } catch (x) {} });
    el.addEventListener('pointermove', function (e) {
      if (last == null) return; var n = at(e), dd = n - last; if (dd > 180) dd -= 360; if (dd < -180) dd += 360; last = n; ang += dd; acc += dd;
      g.setAttribute('transform', 'rotate(' + ang.toFixed(1) + ')');
      var k = acc > 0 ? Math.floor(acc / 15) : Math.ceil(acc / 15); if (k) { acc -= k * 15; onstep(k); }
    });
    ['pointerup', 'pointercancel'].forEach(function (x) { el.addEventListener(x, function () { last = null; }); });
    return { turn: function (n) { ang += n * 15; g.setAttribute('transform', 'rotate(' + ang.toFixed(1) + ')'); } };
  }
  /* клавиша с повтором при удержании */
  function hold(b, fn) {
    var t = null, n = 0; function stop() { clearTimeout(t); t = null; }
    b.addEventListener('pointerdown', function (e) { if (e.button) return; e.preventDefault(); n = 0; fn(); (function rep() { t = setTimeout(function () { n++; fn(); rep(); }, n ? 80 : 420); })(); });
    ['pointerup', 'pointerleave', 'pointercancel'].forEach(function (x) { b.addEventListener(x, stop); });
    b.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); fn(); } });
  }
  /* экран ответа целиком. o = { name, pts, target, range, cards, year, onanswer(y), onback } */
  function dial(box, o) {
    var years = o.cards.map(function (c) { return c.y; });
    box.innerHTML = '<div class="pt-head">' + (o.onback ? '<button type="button" class="pt-back" aria-label="Назад">‹</button>' : '') + '<b class="nm">' + esc(o.name) + '</b><span class="cnt">' + o.pts + ' из ' + o.target + '</span></div>' +
      '<h1 class="pt-h c">Какой это год?</h1><div class="pt-lcd big"><small>Твой ответ</small><span class="y"></span></div><div class="pt-sc"></div><div class="pt-place"></div><div class="pt-kn"></div>' +
      '<div class="pt-hint">Точно в год: золотая карта, она считается за две</div>' +
      '<div class="pt-keys d"><button type="button" class="pt-key m" aria-label="На год раньше">−1</button><button type="button" class="pt-key y go">Ответить</button><button type="button" class="pt-key p" aria-label="На год позже">+1</button></div>';
    var y = box.querySelector('.y'), pl = box.querySelector('.pt-place');
    function show(v) { y.textContent = v; pl.textContent = C.place(years, v); }
    var kn, sc = scale(box.querySelector('.pt-sc'), { range: o.range, cards: o.cards, year: o.year, onyear: show });
    kn = knob(box.querySelector('.pt-kn'), function (n) { sc.move(n); });
    hold(box.querySelector('.m'), function () { sc.move(-1); kn.turn(-1); }); hold(box.querySelector('.p'), function () { sc.move(1); kn.turn(1); });
    box.querySelector('.go').addEventListener('click', function () { o.onanswer(sc.get()); });
    if (o.onback) box.querySelector('.pt-back').addEventListener('click', o.onback);
    show(o.year);
    return sc;
  }
  function cells(pts, target, add, gold) {
    var s = ''; pts = Math.min(pts, target);
    for (var i = 0; i < target; i++) s += '<i class="' + (i < pts ? (add && i >= pts - add ? (gold ? 'g' : 'n') : 'f') : '') + '"></i>';
    return '<span class="pt-cells' + (target > 10 ? ' s' : '') + '" aria-hidden="true">' + s + '</span>';
  }
  function row(c, hot) {
    return '<div class="pt-song' + (hot ? ' hot' : '') + (c.g ? ' gold' : '') + '"><b style="background:' + color(c.c) + '">' + c.y + '</b><span><strong>' + esc(c.a) + '</strong> «' + esc(c.t) + '»</span></div>';
  }
  /* собранные карты победителя: ряды мини-кассет */
  function wall(cards) {
    return '<div class="pt-wall">' + cards.map(function (c) { return '<svg width="42" height="36" viewBox="-4 -4 42 36" role="img" aria-label="' + c.y + (c.g ? ', золотая' : '') + '">' + mini(c.y, color(c.c), c.g ? 'gold' : '') + '</svg>'; }).join('') + '</div>';
  }
  var RES = { gold: 'золотая', card: 'карта', miss: 'мимо', none: 'нет ответа' };
  function middle(range) { return Math.round((range[0] + range[1]) / 2); }
  window.HSView = { esc: esc, color: color, scale: scale, dial: dial, cells: cells, row: row, wall: wall, RES: RES, middle: middle, stacks: stacks };
})();
