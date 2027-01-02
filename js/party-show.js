/* Телевизор: шкала с ответами всех игроков и финал с пьедесталом.
   Всё на transform и opacity: это тянут и слабые приставки. */
(function () {
  'use strict';
  var V = window.HSView, esc = V.esc, W = 1068;
  function el(c, h) { var d = document.createElement('div'); d.className = c; if (h) d.innerHTML = h; return d; }

  /* ---------- шкала ---------- */
  /* ps = [{ name, ans, res }], y — верный год. still — без движения (после перезагрузки) */
  function scale(box, ps, y, still) {
    var list = ps.filter(function (p) { return p.ans != null; }), ys = list.map(function (p) { return p.ans; }).concat(y), a = Math.min.apply(0, ys), b = Math.max.apply(0, ys), add = Math.max(3, (24 - (b - a)) / 2);
    a = Math.floor(a - add); b = Math.ceil(b + add); var now = new Date().getFullYear(); if (b > now + 3) { a -= b - now - 3; b = now + 3; }
    var K = (W - 80) / (b - a), px = function (v) { return 40 + (v - a) * K; }, step = b - a > 62 ? 10 : 5, s = '', i;
    for (i = a; i <= b; i++) { var big = i % step === 0; if (big || b - a <= 62) s += '<path d="M' + px(i).toFixed(1) + ' ' + (big ? 166 : 166) + 'V' + (big ? 190 : 177) + '"/>'; if (big && px(i) > 42 && px(i) < W - 42) s += '<text x="' + px(i).toFixed(1) + '" y="217">' + i + '</text>'; }
    box.className = 'sc' + (still ? ' lit still' : ''); box.innerHTML = '<div class="ax"></div><svg width="1068" height="228" aria-hidden="true">' + s + '<g class="ln"></g></svg><div class="beam" style="left:' + px(y).toFixed(1) + 'px"></div><div class="yr" style="left:' + Math.max(56, Math.min(W - 56, px(y))).toFixed(1) + 'px"><b>' + y + '</b></div>';
    /* имена: до трёх рядов, не наезжают друг на друга, от каждого линия к своему году */
    var T = list.slice().sort(function (p, q) { return p.ans - q.ans; }).map(function (p) { var d = el('tg ' + p.res, '<b>' + esc(p.name) + '</b>'); box.appendChild(d); return { p: p, d: d, w: d.offsetWidth, x: px(p.ans) }; }), R = [[], [], []], G = 12;
    if (T.length > 9) box.classList.add('many'), T.forEach(function (t) { t.w = t.d.offsetWidth; });
    T.forEach(function (t) {
      var best = 0, bd = 1e9; R.forEach(function (r, n) { var l = r[r.length - 1], want = Math.max(0, Math.min(W - t.w, t.x - t.w / 2)), at = Math.max(want, l ? l.l + l.w + G : 0), c = at - want + n * 14 + Math.max(0, at + t.w - W) * 2; if (c < bd) { bd = c; best = n; t.l = at; } });
      t.r = best; R[best].push(t);
    });
    R.forEach(function (r) { var lim = W; for (var n = r.length - 1; n >= 0; n--) { r[n].l = Math.min(r[n].l, lim - r[n].w); lim = r[n].l - G; } });
    var order = T.slice().sort(function (p, q) { return Math.abs(q.p.ans - y) - Math.abs(p.p.ans - y); }), ln = '';
    order.forEach(function (t, n) {
      var top = 96 - t.r * 48, bx = Math.max(t.l + 16, Math.min(t.l + t.w - 16, t.x)); t.d.style.left = t.l.toFixed(1) + 'px'; t.d.style.top = top + 'px'; t.d.style.animationDelay = (0.15 + n * 0.22).toFixed(2) + 's';
      ln += '<g style="animation-delay:' + (0.15 + n * 0.22).toFixed(2) + 's"><path d="M' + bx.toFixed(1) + ' ' + (top + 40) + 'L' + t.x.toFixed(1) + ' 166"/><circle cx="' + t.x.toFixed(1) + '" cy="166" r="7"/></g>';
    });
    box.querySelector('.ln').innerHTML = ln;
    return { time: 500 + T.length * 220, light: function () { box.classList.add('lit'); } };
  }

  /* ---------- финал ---------- */
  var COL = ['#ffd34d', '#a6e36e', '#ff7a6b', '#6fc7ff', '#f3ecdc', '#c58cff'];
  function confetti(box, n) {
    var h = '', i, r = Math.random; for (i = 0; i < n; i++) h += '<i style="left:' + (r() * 100).toFixed(1) + '%;width:' + (12 + r() * 14).toFixed(0) + 'px;height:' + (20 + r() * 18).toFixed(0) + 'px;background:' + COL[i % 6] + ';animation-duration:' + (2.6 + r() * 2.4).toFixed(2) + 's;animation-delay:' + (r() * 2.6).toFixed(2) + 's"></i>';
    box.appendChild(el('cf', h));
  }
  /* places = [[имена, пункты], …] — первое место первым. snd(что) — звуки */
  function podium(box, places, o) {
    var T = [], over = false, N = places.length, at = { 3: 1500, 2: N > 2 ? 3100 : 1600, 1: N > 2 ? 5300 : N > 1 ? 3800 : 1800 }, name = function (l) { return esc(l.length > 4 ? l.slice(0, 3).join(', ') + ' и ещё ' + (l.length - 3) : l.length > 2 ? l.join(', ') : l.join(' и ')); };
    function later(f, ms) { T.push(setTimeout(function () { if (!over) f(); }, ms)); }
    box.innerHTML = '<div class="ry"></div><h1><span>Кто победил?</span><b>Победа!</b></h1><div class="pd">' + [2, 1, 3].map(function (n) {
      var p = places[n - 1]; return '<div class="st s' + n + (p ? '' : ' no') + '">' + (p ? '<div class="who2"><em>' + name(p[0]) + '</em><span class="pt2">' + p[1] + '</span></div>' : '') + '<div class="bl"><b>' + n + '</b></div></div>'; }).join('') + '</div>';
    [].forEach.call(box.querySelectorAll('.who2 em'), function (e) { var f = parseInt(getComputedStyle(e).fontSize, 10); while (e.scrollWidth > e.clientWidth + 1 && f > 30) { f -= 4; e.style.fontSize = f + 'px'; } });
    o.snd('roll', (at[1] + 100) / 1000);
    [3, 2].forEach(function (n) { if (places[n - 1]) later(function () { box.querySelector('.s' + n).classList.add('in'); o.snd('thud'); }, at[n]); });
    later(function () { box.classList.add('dark'); }, at[1] - 1100);
    later(function () { box.classList.remove('dark'); box.classList.add('won'); box.querySelector('.s1').classList.add('in'); confetti(box, o.lite ? 26 : 80); o.snd('win'); }, at[1]);
    later(function () { over = true; o.end(); }, at[1] + 6500);
    return { stop: function () { over = true; T.forEach(clearTimeout); }, time: at[1] + 6500 };
  }
  /* барабанная дробь и удар: собираются из шума, файлы не нужны */
  function sound(ac, k, dur) {
    if (!ac) return; try {
      var t0 = ac.currentTime + 0.03, hit = function (t, v, f) { var n = Math.floor(ac.sampleRate * 0.12), b = ac.createBuffer(1, n, ac.sampleRate), d = b.getChannelData(0), s = ac.createBufferSource(), p = ac.createBiquadFilter(), g = ac.createGain(); for (var i = 0; i < n; i++) d[i] = (Math.random() * 2 - 1) * Math.exp(-i / (n * 0.16)); p.type = 'bandpass'; p.frequency.value = f; p.Q.value = 0.7; g.gain.value = v; s.buffer = b; s.connect(p); p.connect(g); g.connect(ac.destination); s.start(t); };
      if (k === 'roll') { for (var x = 0, i = 0; x < dur - 0.12; x += 0.046, i++) hit(t0 + x, (0.1 + 0.34 * x / dur) * (i % 2 ? 0.75 : 1), 1500); }
      else { var o = ac.createOscillator(), g = ac.createGain(); o.frequency.setValueAtTime(150, t0); o.frequency.exponentialRampToValueAtTime(45, t0 + 0.25); g.gain.setValueAtTime(0.7, t0); g.gain.exponentialRampToValueAtTime(0.001, t0 + 0.45); o.connect(g); g.connect(ac.destination); o.start(t0); o.stop(t0 + 0.5); hit(t0, 0.5, 900); }
    } catch (e) {}
  }
  window.HSShow = { scale: scale, podium: podium, sound: sound };
})();
