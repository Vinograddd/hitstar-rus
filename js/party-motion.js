/* Движение на телевизоре: катушки с плёнкой, лампочка в кассете, стрелка уровня.
   Звук чужого плеера (RUTUBE, YouTube) страница прочитать не может, поэтому уровни не измеряются, а разыгрываются в ритме. */
(function () {
  'use strict';
  function radius(p) { return Math.sqrt(441 + (3364 - 441) * p); }   /* как в app.js */
  function pack(g, cx, r) {
    g.setAttribute('transform', 'translate(' + cx + ',26)'); g.querySelector('.z').setAttribute('r', r.toFixed(2));
    [].forEach.call(g.querySelectorAll('.n'), function (c, i) { c.setAttribute('r', (19 + (r - 19) * (i + 1) / 8.5).toFixed(2)); });
    var x = r * 0.5, y = r * 0.87, f = function (n) { return n.toFixed(1); };
    g.querySelector('.s').setAttribute('d', 'M0 0L' + f(x - r * 0.22) + ' ' + f(-y - r * 0.05) + 'L' + f(x + r * 0.12) + ' ' + f(-y + r * 0.1) + 'ZM0 0L' + f(-x + r * 0.22) + ' ' + f(y + r * 0.05) + 'L' + f(-x - r * 0.12) + ' ' + f(y - r * 0.1) + 'Z');
  }
  /* d — .deck внутри теневого дерева */
  function reels(d) {
    var q = function (s) { return d.querySelector(s); }, rL = q('#reelL'), rR = q('#reelR'), pL = q('#packL'), pR = q('#packR'), c = q('#cassette'), v = 0, aL = 0, aR = 0, beat = 0, shown = -1;
    function lay(pos) { if (Math.abs(pos - shown) < 0.001) return; shown = pos; pack(pL, 26, radius(1 - pos)); pack(pR, 150, radius(pos)); }
    lay(0);
    return { lay: lay, step: function (dt, run, pos, lite) {
      v += ((run ? 1 : 0) - v) * Math.min(1, dt * (run ? 3 : 2.5)); if (!run && v < 0.01) v = 0; lay(pos);
      aL = (aL + dt * v * 5400 / radius(1 - pos)) % 360; aR = (aR + dt * v * 5400 / radius(pos)) % 360;
      rL.style.transform = 'rotate(' + aL.toFixed(1) + 'deg)'; rR.style.transform = 'rotate(' + aR.toFixed(1) + 'deg)';
      if (!lite) { beat = (beat + dt / 0.46) % 2; c.style.transform = v ? 'translate(' + (0.35 * v * Math.sin(beat * Math.PI)).toFixed(2) + 'px,' + (0.8 * v * Math.max(0, Math.sin(beat * 2 * Math.PI))).toFixed(2) + 'px)' : ''; } else c.style.transform = '';
      return v;
    } };
  }
  /* разыгранная музыка: бочка, малый, хай-хэт и бас на 112 ударов. f — полоса 0…1, t — секунды */
  function level(f, t) {
    var b = t * 112 / 60, h = function (x, k) { x = x - Math.floor(x); return Math.exp(-x * k); }, n = function (s) { return Math.sin(t * s * 1.7 + s * 9) * 0.5 + Math.sin(t * s * 2.9 + s * 4) * 0.5; };
    var bar = Math.floor(b / 4), low = h(b, 4.2) * (1 - f) * (1 - f), mid = h((b + 1) / 2, 7) * Math.exp(-Math.pow((f - 0.42) * 3.4, 2)), hi = h(b * 2, 5) * f * 0.62;
    var tune = Math.exp(-Math.pow((f - 0.3 - 0.16 * Math.sin(bar * 2.3 + Math.floor(b * 2) * 1.1)) * 5, 2)) * 0.45;
    return Math.max(0.04, Math.min(1, 0.2 + 0.1 * n(1.3 + f * 5) + low * 0.86 + mid * 0.74 + hi * 0.95 + tune));
  }
  /* стрелочный индикатор слева от таймера */
  function vu(box) {
    var s = '', i, a, X = 130, Y = 142, R = 98, L = ['20', '', '10', '', '5', '', '', '0', '', '', '+3'], p = function (r, a) { return (X + r * Math.sin(a)).toFixed(1) + ' ' + (Y - r * Math.cos(a)).toFixed(1); }, rad = function (i) { return (i * 9.4 - 47) * Math.PI / 180; };
    for (i = 0; i <= 10; i++) { a = rad(i); var c = i > 6 ? '#b3261a' : '#2a1a04'; s += '<path d="M' + p(R, a) + 'L' + p(R + (L[i] ? 11 : 7), a) + '" stroke="' + c + '" stroke-width="' + (L[i] ? 3.5 : 2) + '"/>'; if (L[i]) s += '<text x="' + (X + (R + 23) * Math.sin(a)).toFixed(1) + '" y="' + (Y + 7 - (R + 23) * Math.cos(a)).toFixed(1) + '" fill="' + c + '">' + L[i] + '</text>'; }
    box.className = 'vu'; box.innerHTML = '<svg viewBox="0 0 260 88" aria-hidden="true"><path d="M' + p(R, rad(0)) + 'A' + R + ' ' + R + ' 0 0 1 ' + p(R, rad(7)) + '" fill="none" stroke="#2a1a04" stroke-width="2.5"/><path d="M' + p(R - 2, rad(7)) + 'A' + (R - 2) + ' ' + (R - 2) + ' 0 0 1 ' + p(R - 2, rad(10)) + '" fill="none" stroke="#b3261a" stroke-width="7"/>' + s + '<text x="130" y="80" class="v">VU</text></svg><div class="nd"></div>';
    var n = box.lastChild, y = 0, v = 0;
    return { step: function (dt, run, t) {
      var g = run ? 0.28 + 0.6 * level(0.08, t) + 0.12 * level(0.5, t) : 0;
      for (var k = 0; k < 3; k++) { var h = dt / 3; v += ((g - y) * 190 - v * 17) * h; y += v * h; }
      if (y < 0) { y = 0; v = 0; } n.style.transform = 'rotate(' + (Math.min(1.03, y) * 94 - 47).toFixed(1) + 'deg)'; return y > 0.004 || Math.abs(v) > 0.02;
    } };
  }
  window.HSMotion = { reels: reels, vu: vu };
})();
