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
  /* тихий щелчок колеса на каждом годе. iPhone разрешает звук только после касания, поэтому готовим его при любом нажатии */
  var ac = null, snap = null, lastTick = 0;
  function unlock() {
    try {
      if (!ac) {
        var A = window.AudioContext || window.webkitAudioContext; if (!A) return; ac = new A();
        var n = Math.floor(ac.sampleRate * 0.006), d, i; snap = ac.createBuffer(1, n, ac.sampleRate); d = snap.getChannelData(0);
        for (i = 0; i < n; i++) d[i] = (Math.random() * 2 - 1) * Math.exp(-i / (n * 0.11));
      }
      if (ac.state !== 'running') ac.resume();
    } catch (e) {}
  }
  function tick() {
    var t = performance.now(); if (!ac || ac.state !== 'running' || t - lastTick < 28) return; lastTick = t;
    try { var b = ac.createBufferSource(), f = ac.createBiquadFilter(), g = ac.createGain(); f.type = 'bandpass'; f.frequency.value = 2600; g.gain.value = 0.35; b.buffer = snap; b.connect(f); f.connect(g); g.connect(ac.destination); b.start(); } catch (e) {}
  }
  /* сигнал новой песни: две короткие ноты и дрожь телефона */
  function chime() {
    if (navigator.vibrate) try { navigator.vibrate([90, 60, 90]); } catch (e) {}
    if (!ac || ac.state !== 'running') return;
    try {
      [[660, 0], [880, 0.13]].forEach(function (n) {
        var o = ac.createOscillator(), g = ac.createGain(), t = ac.currentTime + n[1]; o.type = 'triangle'; o.frequency.value = n[0];
        g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(0.22, t + 0.015); g.gain.exponentialRampToValueAtTime(0.0001, t + 0.28); o.connect(g); g.connect(ac.destination); o.start(t); o.stop(t + 0.3);
      });
    } catch (e) {}
  }
  /* победа: фанфара (свои ноты, собрана из осцилляторов), кубок с лучами и конфетти. Видит и слышит только победитель */
  function fanfare(ctx) { play(ctx && ctx.destination ? ctx : ac); }
  function play(ac) {
    if (navigator.vibrate) try { navigator.vibrate([80, 60, 80, 60, 80, 60, 500]); } catch (e) {}
    if (!ac) return; if (ac.state !== 'running') { ac.resume(); }
    try {
      var out = ac.createGain(), lp = ac.createBiquadFilter(), t0 = ac.currentTime + 0.08; out.gain.value = 0.5; lp.type = 'lowpass'; lp.frequency.value = 3200; lp.connect(out); out.connect(ac.destination);
      [[392, 0, .13], [392, .15, .13], [523.25, .3, .2], [659.25, .52, .2], [783.99, .74, .34], [659.25, 1.12, .14], [783.99, 1.28, 1.5], [523.25, 1.28, 1.5], [659.25, 1.28, 1.5], [1046.5, 1.28, 1.5], [261.63, 1.28, 1.5], [196, .3, .4], [261.63, .74, .4]].forEach(function (n) {
        [0, 5].forEach(function (cent) {
          var o = ac.createOscillator(), g = ac.createGain(), t = t0 + n[1]; o.type = 'sawtooth'; o.frequency.value = n[0]; o.detune.value = cent;
          g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(0.13, t + 0.025); g.gain.setValueAtTime(0.13, t + n[2] * 0.6); g.gain.exponentialRampToValueAtTime(0.0001, t + n[2] + 0.12); o.connect(g); g.connect(lp); o.start(t); o.stop(t + n[2] + 0.15);
        });
      });
      var len = Math.floor(ac.sampleRate * 1.6), b = ac.createBuffer(1, len, ac.sampleRate), d = b.getChannelData(0), s = ac.createBufferSource(), hp = ac.createBiquadFilter(), cg = ac.createGain();
      for (var i = 0; i < len; i++) d[i] = (Math.random() * 2 - 1) * Math.exp(-i / (len * 0.22)); hp.type = 'highpass'; hp.frequency.value = 6000; cg.gain.value = 0.22; s.buffer = b; s.connect(hp); hp.connect(cg); cg.connect(out); s.start(t0 + 1.28);
    } catch (e) {}
  }
  function confetti(box, ms) {
    var c = document.createElement('canvas'), w = box.offsetWidth, h = box.offsetHeight, x = c.getContext('2d'), P = [], t0 = 0, last = 0, cl = ['#ffd34d', '#a6e36e', '#ff7a6b', '#6fc7ff', '#f3ecdc', '#c58cff']; if (!x) return;
    c.className = 'pt-conf'; c.width = w * 2; c.height = h * 2; x.scale(2, 2); box.appendChild(c);
    for (var i = 0; i < 130; i++) P.push({ x: Math.random() * w, y: -20 - Math.random() * h * 1.1, v: 150 + Math.random() * 170, s: 7 + Math.random() * 8, a: Math.random() * 7, r: (Math.random() - 0.5) * 9, k: Math.random() * 7, c: cl[i % cl.length] });
    requestAnimationFrame(function f(t) {
      if (!c.parentNode) return; if (!t0) t0 = last = t; var dt = Math.min(0.05, (t - last) / 1000), left = ms - (t - t0); last = t; x.clearRect(0, 0, w, h); if (left <= 0) { c.remove(); return; } x.globalAlpha = Math.min(1, left / 900);
      P.forEach(function (p) { p.y += p.v * dt; p.a += p.r * dt; p.k += 5 * dt; if (p.y > h + 20 && left > 2200) { p.y = -20; p.x = Math.random() * w; } x.save(); x.translate(p.x + Math.sin(p.k) * 14, p.y); x.rotate(p.a); x.scale(1, Math.cos(p.k * 1.4)); x.fillStyle = p.c; x.fillRect(-p.s / 2, -p.s / 3, p.s, p.s * 0.66); x.restore(); });
      requestAnimationFrame(f);
    });
  }
  function victory(box, name) {
    fanfare(); var calm = window.matchMedia && matchMedia('(prefers-reduced-motion:reduce)').matches, el = document.createElement('div'); el.className = 'pt-vic'; el.setAttribute('role', 'status');
    el.innerHTML = '<i aria-hidden="true"></i><svg viewBox="0 0 120 120" aria-hidden="true"><defs><linearGradient id="ptcg" x1="0" x2="1"><stop offset="0" stop-color="#b9780f"/><stop offset=".3" stop-color="#fff0a8"/><stop offset=".6" stop-color="#ffc02e"/><stop offset="1" stop-color="#a5650a"/></linearGradient></defs><path d="M32 22H14c0 22 8 34 25 37M88 22h18c0 22-8 34-25 37" fill="none" stroke="url(#ptcg)" stroke-width="7"/><path d="M30 12h60c0 34-8 56-30 56S30 46 30 12z" fill="url(#ptcg)"/><path d="M54 66h12v18H54z" fill="#c98410"/><path d="M42 84h36l6 14H36z" fill="url(#ptcg)"/><rect x="30" y="98" width="60" height="12" rx="3" fill="#5a3410"/><path d="M60 22l5 10.500 11.500 1.500-8.400 8 2.100 11.500L60 48l-10.200 5.500L51.900 42l-8.400-8L55 32.500z" fill="#8a5205"/></svg><b>Победа!</b><span>' + esc(name) + '</span>';
    box.appendChild(el); if (!calm) confetti(box, 7500);
    function close() { if (el.classList.contains('out')) return; el.classList.add('out'); setTimeout(function () { el.remove(); }, 520); }
    el.addEventListener('click', close); setTimeout(close, 4200);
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
      s += '<rect x="' + x0 + '" y="3" width="' + Math.max(0, x1 - x0) + '" height="20" rx="4" fill="#ffe9b8" fill-opacity=".16" stroke="#b89a5c" stroke-width="1"/>';
      stacks(o.cards).forEach(function (c) { s += '<circle cx="' + (p + (c.y - a) * k) + '" cy="13" r="4" fill="' + (c.g ? '#ffd34d' : '#f3ecdc') + '"/>'; });
      ov.innerHTML = s + '<rect x="' + (p + (pos - a) * k - 1.5) + '" y="1" width="3" height="24" rx="1.500" fill="#ff4a36"/>';
    }
    function put(user) { svg.style.transform = 'translateX(' + (width() / 2 - st.px(pos)).toFixed(2) + 'px)'; drawOver(); if (o.onpos) o.onpos(pos, user); }
    function light() {
      if (o.still || years.indexOf(year) >= 0 || !years.length) { gap.setAttribute('width', 0); return; }
      var lo = a - 14, hi = b + 14; years.forEach(function (c) { if (c < year && c > lo) lo = c; if (c > year && c < hi) hi = c; });
      gap.setAttribute('x', st.px(lo)); gap.setAttribute('width', st.px(hi) - st.px(lo));
    }
    function clamp(v) { return Math.max(a, Math.min(b, v)); }
    function report(y) { if (y === year) return; year = y; el.setAttribute('aria-valuenow', y); light(); tick(); if (navigator.vibrate) try { navigator.vibrate(4); } catch (e) {} if (o.onyear) o.onyear(y); }
    function glide(to, ms) {
      cancelAnimationFrame(anim); var from = pos, t0 = performance.now(); ms = ms || 160;
      (function step(n) { var k = Math.max(0, Math.min(1, (n - t0) / ms)); pos = from + (to - from) * (1 - Math.pow(1 - k, 3)); put(true); if (k < 1) anim = requestAnimationFrame(step); })(t0);
    }
    function set(y, ms) { y = clamp(Math.round(y)); report(y); glide(y, ms); }
    if (!o.still) {
      var d = null;
      el.addEventListener('pointerdown', function (e) { cancelAnimationFrame(anim); d = { x: e.clientX, p: pos, k: el.getBoundingClientRect().width / width() || 1, moved: false }; try { el.setPointerCapture(e.pointerId); } catch (x) {} });
      el.addEventListener('pointermove', function (e) { if (!d) return; var dx = (e.clientX - d.x) / d.k; if (Math.abs(dx) > 4) d.moved = true; if (!d.moved) return; pos = clamp(d.p - dx / PX); put(true); report(Math.round(pos)); });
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
    if (window.ResizeObserver) new ResizeObserver(function () { if (el.clientWidth && el.clientWidth !== W) { W = 0; put(); } }).observe(el);
    /* колесо ведёт шкалу напрямую: дробное положение, на краях — небольшой упор */
    function roll(v) { cancelAnimationFrame(anim); pos = Math.max(a - 0.6, Math.min(b + 0.6, v)); put(true); report(clamp(Math.round(pos))); return pos; }
    return { get: function () { return year; }, set: set, move: function (n) { set(year + n); }, roll: roll, pos: function () { return pos; }, range: [a, b] };
  }
  /* Колесо настройки, как у старых ресиверов: ребристое, лежит в прорези, крутится вбок, с разгоном.
     Один год — 24 точки хода. Касание левой или правой половины — на один год. sc — шкала, которую оно ведёт. */
  function wheel(box) {
    var GO = 24, STEP = Math.PI / 46, calm = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
    box.innerHTML = '<canvas class="pt-wheel" aria-hidden="true"></canvas>';
    var cv = box.querySelector('canvas'), x = cv.getContext('2d'), W = 0, HH = 0, sc = null, p = 0, d = null, v = 0, raf = 0, last = 0;
    function rr(a, b, w, h, r) { x.beginPath(); if (x.roundRect) x.roundRect(a, b, w, h, r); else x.rect(a, b, w, h); }
    function lin(x0, y0, x1, y1, st) { var g = x.createLinearGradient(x0, y0, x1, y1); st.forEach(function (q) { g.addColorStop(q[0], q[1]); }); return g; }
    function size() {
      var w = box.clientWidth, h = Math.min(box.clientHeight - 20, 268), k = Math.min(3, window.devicePixelRatio || 1) * 1.15; if (!w || !h) return;
      W = w; HH = h; cv.style.width = w + 'px'; cv.style.height = h + 'px'; cv.width = Math.round(w * k); cv.height = Math.round(h * k); x.setTransform(cv.width / w, 0, 0, cv.height / h, 0, 0); draw();
    }
    function draw() {
      if (!W) return; x.clearRect(0, 0, W, HH);
      var lab = HH > 128 ? 24 : 0, m = 11, a = m, b = m, w = W - 2 * m, h = HH - 2 * m - lab, R = w * 0.535, c = a + w / 2, rot = -p * GO / R, rim = h * 0.15, k, t;
      /* латунная рамка, как табличка HITSTAR RUS */
      rr(a - 9, b - 9, w + 18, h + 18, 13); x.fillStyle = lin(0, b - 9, W, b + h, [[0, '#e7c77e'], [0.3, '#a67d33'], [0.48, '#f0d793'], [0.66, '#9c7430'], [1, '#d9b868']]); x.fill();
      rr(a - 5, b - 5, w + 10, h + 10, 10); x.fillStyle = '#080605'; x.fill();
      x.save(); rr(a, b, w, h, 7); x.clip();
      x.fillStyle = lin(a, 0, a + w, 0, [[0, '#0a0a0b'], [0.08, '#2b2a2b'], [0.22, '#7b7976'], [0.36, '#d2cec7'], [0.43, '#fffdf8'], [0.5, '#cbc6bd'], [0.64, '#8d8983'], [0.78, '#aeaaa3'], [0.9, '#3a3836'], [1, '#0a0a0b']]); x.fillRect(a, b, w, h);
      for (k = Math.ceil((-Math.PI / 2 - rot) / STEP); (t = k * STEP + rot) < Math.PI / 2; k++) {
        var X = c + R * Math.sin(t), cs = Math.cos(t), q = R * STEP * cs, red = ((k % 23) + 23) % 23 === 0; if (q < 0.7) continue;
        x.fillStyle = 'rgba(0,0,0,.8)'; x.fillRect(X, b + rim, q * 0.42, h - 2 * rim);
        x.fillStyle = 'rgba(255,255,255,' + (0.55 * cs).toFixed(2) + ')'; x.fillRect(X + q * 0.42, b + rim, Math.max(0.6, q * 0.12), h - 2 * rim);
        if (red) { x.fillStyle = lin(0, b + rim, 0, b + h - rim, [[0, '#ff6a50'], [0.5, '#ff4a36'], [1, '#b32718']]); x.fillRect(X + q * 0.42, b + rim, q * 0.58, h - 2 * rim); }
      }
      /* полированные ободья: сверху — тёплый отсвет шкалы */
      x.fillStyle = lin(0, b, 0, b + rim, [[0, 'rgba(0,0,0,.65)'], [0.45, 'rgba(255,190,90,.4)'], [0.8, 'rgba(255,240,210,.35)'], [1, 'rgba(0,0,0,.75)']]); x.fillRect(a, b, w, rim);
      x.fillStyle = lin(0, b + h - rim, 0, b + h, [[0, 'rgba(0,0,0,.7)'], [0.2, 'rgba(255,255,255,.4)'], [0.55, 'rgba(255,255,255,.08)'], [1, 'rgba(0,0,0,.75)']]); x.fillRect(a, b + h - rim, w, rim);
      /* тень прорези и свет лампы на середине */
      x.fillStyle = lin(0, b, 0, b + h * 0.26, [[0, 'rgba(0,0,0,.7)'], [1, 'rgba(0,0,0,0)']]); x.fillRect(a, b, w, h * 0.26);
      x.fillStyle = lin(0, b + h * 0.8, 0, b + h, [[0, 'rgba(0,0,0,0)'], [1, 'rgba(0,0,0,.6)']]); x.fillRect(a, b + h * 0.8, w, h * 0.2);
      var g = x.createRadialGradient(c - w * 0.07, b, 4, c - w * 0.07, b, w * 0.42); g.addColorStop(0, 'rgba(255,196,96,.3)'); g.addColorStop(1, 'rgba(255,196,96,0)'); x.fillStyle = g; x.fillRect(a, b, w, h);
      x.restore();
      if (lab) {
        x.font = "700 16px 'PT Sans Narrow',sans-serif"; x.textBaseline = 'middle'; x.fillStyle = '#d2b06a'; var y = HH - 9;
        x.textAlign = 'left'; x.fillText('раньше', 6, y); x.textAlign = 'right'; x.fillText('позже', W - 6, y);
      }
    }
    function loop(n) {
      raf = 0; var dt = Math.min(40, n - last || 16); last = n; if (d) return;
      if (Math.abs(v) > 0.0045) { var was = p; sc.roll(p + v * dt); v *= Math.exp(-dt / 260); if (p === was) v = 0; if (p < sc.range[0] || p > sc.range[1]) v *= 0.5; raf = requestAnimationFrame(loop); }
      else { v = 0; sc.set(sc.pos(), 180); }   /* доводка до целого года */
    }
    function at(e) { var r = cv.getBoundingClientRect(); return (e.clientX - r.left) * W / (r.width || 1); }
    cv.addEventListener('pointerdown', function (e) { cancelAnimationFrame(raf); raf = 0; v = 0; var a = at(e); d = { x0: a, x: a, m: 0, h: [], p: sc.pos() }; try { cv.setPointerCapture(e.pointerId); } catch (z) {} });
    cv.addEventListener('pointermove', function (e) {
      if (!d) return; var a = at(e); d.m = Math.max(d.m, Math.abs(a - d.x0)); if (d.m < 4) return; d.p -= (a - d.x) / GO;   /* колесо и шкала едут в одну сторону, за пальцем */ d.x = a; d.p = Math.max(sc.range[0] - 0.6, Math.min(sc.range[1] + 0.6, d.p));
      sc.roll(d.p); d.h.push([e.timeStamp, d.p]); while (d.h.length > 2 && e.timeStamp - d.h[0][0] > 90) d.h.shift();
    });
    function up(e) {
      if (!d) return; var q = d, h = q.h; d = null;
      if (q.m < 7) { if (e.type === 'pointerup') sc.move(q.x0 > W / 2 ? 1 : -1); else sc.set(sc.get()); return; }
      if (!calm && h.length > 1 && e.timeStamp - h[h.length - 1][0] < 70) { var t = h[h.length - 1][0] - h[0][0]; if (t > 0) v = Math.max(-0.075, Math.min(0.075, (h[h.length - 1][1] - h[0][1]) / t)); }
      last = performance.now(); raf = requestAnimationFrame(loop);
    }
    cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', up);
    if (window.ResizeObserver) new ResizeObserver(size).observe(box);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(draw);
    return { bind: function (s) { sc = s; p = s.pos(); size(); }, turn: function (n) { p = n; draw(); } };
  }
  function clock(ms) { var t = Math.max(0, Math.ceil(ms / 1000)); return Math.floor(t / 60) + ':' + ('0' + t % 60).slice(-2); }
  /* имя и счёт: сколько пунктов из нужных. o = { name, pts, target, onback } */
  function topline(o) {
    return '<div class="pt-head">' + (o.onback ? '<button type="button" class="pt-back" aria-label="Назад">‹</button>' : '') + '<b class="nm">' + esc(o.name) + '</b><span class="cnt"><b>' + Math.min(o.pts, o.target) + '</b> из ' + o.target + ' пунктов</span></div>' + bar(o);
  }
  /* Раскрытие ответа: на весь экран, сколько пунктов получил игрок и за что. Монета потом улетает к счёту.
     o = { res, why, to — куда лететь, onland } */
  function pop(box, o) {
    var n = o.res === 'gold' ? 2 : o.res === 'card' ? 1 : 0, el = document.createElement('div'), calm = window.matchMedia && matchMedia('(prefers-reduced-motion:reduce)').matches, gone = false;
    el.className = 'pt-pop p' + n; el.setAttribute('role', 'status');
    el.innerHTML = '<i class="bg" aria-hidden="true"></i><i class="ry2" aria-hidden="true"></i><div class="coin"><b>' + (n ? '+' + n : '0') + '</b></div><strong>' + (n === 2 ? '2 пункта!' : n ? '1 пункт!' : 'Нет пункта') + '</strong><span>' + esc(o.why) + '</span>';
    box.appendChild(el); box.classList.add('popping');
    if (navigator.vibrate) try { navigator.vibrate(n === 2 ? [60, 50, 60, 50, 160] : n ? [60, 50, 110] : 40); } catch (e) {}
    function close() {
      if (gone) return; gone = true; var c = el.querySelector('.coin'), t = n && !calm && o.to ? o.to() : null;
      if (t) { var a = t.getBoundingClientRect(), b = c.getBoundingClientRect(), k = box.getBoundingClientRect().width / box.offsetWidth || 1; c.style.transform = 'translate(' + ((a.left + a.width / 2 - b.left - b.width / 2) / k).toFixed(1) + 'px,' + ((a.top + a.height / 2 - b.top - b.height / 2) / k).toFixed(1) + 'px) scale(.2)'; }
      el.classList.add(t ? 'fly' : 'out');
      setTimeout(function () { if (o.onland) o.onland(); el.remove(); if (!box.querySelector('.pt-pop')) box.classList.remove('popping'); }, t ? 480 : 300);
    }
    el.addEventListener('click', close); setTimeout(close, 2600);
  }
  function bar(o) { return '<div class="pt-bar">' + cells(o.pts, o.target) + '</div>'; }
  /* Экран ответа — один прибор: окошко, шкала и колесо на общей панели.
     o = { name, n, pts, target, range, cards, year, onanswer(y), onback }
     Кнопка «Ответить» включается только после поворота колеса: изменить ответ потом нельзя. */
  function dial(box, o) {
    if (!dial.ready) { dial.ready = true; ['pointerdown', 'touchend', 'click'].forEach(function (t) { document.addEventListener(t, unlock, { capture: true, passive: true }); }); }
    var years = o.cards.map(function (c) { return c.y; }), touched = false, locked = false, sl = null, wh, sc, left = null, right = '';
    box.innerHTML = topline(o) +
      '<div class="pt-face"><i class="sc a"></i><i class="sc b"></i><i class="sc c1"></i><i class="sc d"></i><div class="pt-glass"><div class="pt-lcd big"><div class="lt"><span class="l"></span><span class="r"></span></div><b class="y"></b><i class="tm" hidden></i></div><div class="pt-sc"></div></div><div class="pt-kn"></div></div>' +
      '<div class="pt-foot"><div class="pt-keys"><button type="button" class="pt-key y go" disabled>Поверни колесо</button></div></div>';
    function q(x) { return box.querySelector(x); }
    var y = q('.pt-lcd .y'), go = q('.go'), face = q('.pt-face'), foot = q('.pt-foot'), L = q('.lt .l'), R = q('.lt .r'), tm = q('.tm');
    function head() { L.textContent = 'Песня ' + o.n + (left != null && !locked ? ' · ' + clock(left) : ''); R.textContent = right; }
    function show(v) { y.textContent = v; if (touched && !locked) go.textContent = 'Ответить: ' + v; if (sl) sl.setAttribute('aria-valuetext', v + '. ' + C.place(years, v)); }
    wh = wheel(q('.pt-kn'));
    sc = scale(q('.pt-sc'), { range: o.range, cards: o.cards, year: o.year, onyear: show, onpos: function (p, user) { wh.turn(p); if (user && !touched && !locked) { touched = true; go.disabled = false; show(sc.get()); } } });
    wh.bind(sc); sl = q('.pt-scale');
    go.addEventListener('click', function () { if (touched && !locked) o.onanswer(sc.get()); });
    if (o.onback) q('.pt-back').addEventListener('click', o.onback);
    show(o.year); head();
    return {
      get: function () { return sc.get(); },
      /* ответ отправлен: колесо гаснет, окошко загорается, внизу видно, кто ещё думает */
      lock: function (v, players) {
        if (!locked) { locked = true; if (sc.get() !== v) sc.set(v); y.textContent = v; face.classList.add('lock'); sl.tabIndex = -1; tm.hidden = true; }
        var wait = players.filter(function (p) { return p.on && !p.done && !p.me; }), list = players.length <= 6 ? players : wait.concat(players.filter(function (p) { return wait.indexOf(p) < 0; })).slice(0, 6);
        L.textContent = 'Ответ принят'; R.textContent = wait.length ? 'Думают ещё: ' + wait.length : 'Ответили все';
        foot.innerHTML = '<div class="pt-who">' + list.map(function (p) { return '<div class="' + (p.done || p.me ? 'on' : '') + '"><i></i><span>' + esc(p.name) + '</span></div>'; }).join('') + '</div>';
      },
      time: function (ms, all) { if (locked) return; left = ms; tm.hidden = ms == null; if (ms != null) { tm.style.transform = 'scaleX(' + Math.max(0, Math.min(1, ms / all)).toFixed(3) + ')'; face.classList.toggle('hurry', ms < 6000); } head(); },
      /* отсчёт перед ответом: цифра на месте колеса */
      count: function (n) {
        var c = q('.pt-cd'); if (n == null) { if (c) c.remove(); face.classList.remove('cd'); return; }
        if (!c) { c = document.createElement('div'); c.className = 'pt-cd'; c.setAttribute('role', 'status'); c.innerHTML = '<b></b><span>Открываем ответ</span>'; c.style.top = q('.pt-kn').offsetTop + 'px'; face.appendChild(c); face.classList.add('cd'); go.disabled = true; }
        var b = c.firstChild; if (b.textContent === String(n)) return;
        b.textContent = n; b.style.animation = 'none'; void b.offsetWidth; b.style.animation = ''; if (navigator.vibrate) try { navigator.vibrate(25); } catch (e) {}
      },
      flash: function () { face.classList.add('fresh'); setTimeout(function () { face.classList.remove('fresh'); }, 1300); }
    };
  }
  /* итоги в конце игры: место, имя, карты и факт о каждом. ps: [{name, pts, win, me, f:{t,v}}] */
  function board(ps, target) {
    var full = ps.length <= 7;
    var my = full ? null : ps.filter(function (p) { return p.me && p.f; })[0];
    return (my ? '<p class="pt-fact"><b>' + esc(my.f.t) + '.</b> ' + esc(my.f.v) + '</p>' : '') + '<div class="pt-board' + (full ? ' f' : '') + '">' + ps.map(function (p, i) { return '<div class="pt-b' + (p.win ? ' w' : '') + (p.me ? ' me' : '') + '"><span>' + (i + 1) + '</span><em>' + esc(p.name) + '</em>' + cells(p.pts, target) + '<span class="p">' + p.pts + '</span>' + (p.f && full ? '<small><b>' + esc(p.f.t) + '.</b> ' + esc(p.f.v) + '</small>' : '') + '</div>'; }).join('') + '</div>';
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
  function wall(cards, hot) {
    return '<div class="pt-wall">' + cards.map(function (c) { return '<svg width="42" height="36" viewBox="-4 -4 42 36" role="img" aria-label="' + c.y + (c.g ? ', золотая' : '') + '">' + mini(c.y, color(c.c), c.g ? 'gold' : c.c === hot ? 'new' : '') + '</svg>'; }).join('') + '</div>';
  }
  var RES = { gold: '+2', card: '+1', miss: '0', none: 'нет ответа' };
  function middle(range) { return Math.round((range[0] + range[1]) / 2); }
  /* первое касание страницы уже готовит звук */
  document.addEventListener('click', unlock, { once: true, passive: true });
  window.HSView = { victory: victory, fanfare: fanfare, wheel: wheel, unlock: unlock, esc: esc, color: color, scale: scale, dial: dial, cells: cells, row: row, wall: wall, board: board, head: topline, pop: pop, bar: bar, clock: clock, chime: chime, RES: RES, middle: middle, stacks: stacks };
})();
