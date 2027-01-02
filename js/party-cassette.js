/* Игра на телефонах: настоящая кассета колоды на экране гостя.
   Разметка берётся из index.html, вид — из css/style.css, поэтому новая колода подхватывается сама.
   Стили плеера живут в отдельном теневом дереве и не задевают страницу гостя. */
(function () {
  'use strict';
  var me = document.currentScript.src, root = new URL('../', me).href, ver = (me.match(/\?v=(\d+)/) || [])[1] || '', wait = null, parts = null;
  function get(p) { return fetch(root + p + '?v=' + ver).then(function (r) { if (!r.ok) throw new Error(r.status); return r.text(); }); }
  /* телевизоры 2020–2021 годов не знают свойства inset — раскладываем его на четыре */
  function old(css) {
    if (window.CSS && CSS.supports && CSS.supports('inset', '0')) return css;
    return css.replace(/([;{\s])inset:([^;}]+)/g, function (m, b, v) { v = v.trim().split(/\s+/); return b + 'top:' + v[0] + ';right:' + (v[1] || v[0]) + ';bottom:' + (v[2] || v[0]) + ';left:' + (v[3] || v[1] || v[0]); });
  }
  function load() {
    return wait || (wait = Promise.all([get('index.html'), get('css/style.css')]).then(function (a) {
      var el = new DOMParser().parseFromString(a[0], 'text/html').getElementById('cassette');
      var css = old(a[1]).replace(/url\((["']?)\.\.\//g, 'url($1' + root), fonts = css.match(/@font-face\s*\{[^}]*\}/g) || [];
      var st = document.createElement('style'); st.textContent = fonts.join('\n'); document.head.appendChild(st);   /* шрифты из теневого дерева браузер не читает */
      parts = { html: el.outerHTML, css: css + '\n:host{display:block;width:286px;height:180px;perspective:900px}.deck{display:block;width:286px;height:180px;background:none;overflow:visible}.cassette{left:0;right:0;top:0}.flip{transition:transform 1s cubic-bezier(.45,.05,.25,1)}.deck.now .flip{transition:none}@keyframes hsSpin{to{transform:rotate(1turn)}}#reelL,#reelR{animation:hsSpin 2.6s linear infinite paused}.deck.run #reelL,.deck.run #reelR{animation-play-state:running}.deck.lite #reelL,.deck.lite #reelR{animation-timing-function:steps(26)}.deck.own #reelL,.deck.own #reelR{animation:none}' };
      return parts;
    }, function (e) { wait = null; throw e; }));
  }
  /* s = { look, y, a, t, p } — p: название без кавычек */
  function make(s) {
    if (!parts) return null;
    var host = document.createElement('div'), sh = host.attachShadow({ mode: 'open' });
    sh.innerHTML = '<style></style><div class="deck"></div>'; sh.firstChild.textContent = parts.css;
    var d = sh.lastChild; d.className = 'deck ' + (s.look || 'classic'); d.innerHTML = parts.html;
    d.setAttribute('data-era', s.y < 1950 ? 0 : s.y < 1970 ? 1 : s.y < 1980 ? 2 : s.y < 1990 ? 3 : s.y <= 2000 ? 4 : s.y <= 2010 ? 5 : 6);   /* как в app.js */
    d.setAttribute('data-dec', Math.max(0, Math.min(10, Math.floor((s.y - 1920) / 10))));
    d.querySelector('#ansYear').textContent = s.y; d.querySelector('#ansArtist').textContent = s.a;
    d.querySelector('#ansTitle').textContent = s.p ? s.t : '«' + s.t + '»';
    d.querySelector('#ansWho').classList.toggle('long', (s.a + s.t).length > 34);
    var reels = window.HSMotion ? HSMotion.reels(d) : null;   /* раскладывает мотки плёнки на катушки */
    return {
      el: host,
      /* движение кадр за кадром вместо простого вращения: так крутится кассета на экране песни */
      drive: function (dt, on, pos, lite) { if (!reels) return 0; d.classList.add('own'); return reels.step(dt, on, pos, lite); },
      /* ждём картинки обеих сторон, но не дольше ms */
      ready: function (ms) {
        var u = [].map.call(d.querySelectorAll('.label'), function (l) { return (getComputedStyle(l).backgroundImage.match(/url\("(https?:[^"]+)"\)/) || [])[1]; }).filter(Boolean);
        return Promise.race([new Promise(function (r) { setTimeout(r, ms); }), Promise.all(u.map(function (x) { return new Promise(function (r) { var i = new Image(); i.onload = i.onerror = r; i.src = x; }); }))]);
      },
      run: function (on, lite) { d.classList.toggle('run', !!on); d.classList.toggle('lit', !!on); d.classList.toggle('lite', !!lite); },
      open: function (now) { d.classList.toggle('now', !!now); d.classList.add('revealed'); }
    };
  }
  window.HSCassette = { load: load, make: make };
})();
