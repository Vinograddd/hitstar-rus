/* Телефон играет музыку для телевизора: открывается по QR-коду с экрана (?zvuk=комната.слово).
   Песни играет обычный плеер сайта (HSPlayer), команды присылает телевизор (party-tv.js). */
(function () {
  'use strict';
  var q = location.search.match(/[?&]zvuk=(\d{4})\.([A-Za-z0-9]{8,32})/), H = window.HSPlayer, N = window.HSNet; if (!q || !H || !N) return;
  var deck = document.getElementById('deck'), bay = deck.querySelector('.bay'), keys = deck.querySelector('.keys');
  var tapped = false, song = null, r = null, failed = false, ended = false, conn = null, last = '', gone = '', host = true, held = false, wasOn = false;
  H.enter(); deck.classList.add('party'); deck.dataset.scr = 'sound';
  var main = document.createElement('div'); main.className = 'pt-main'; bay.insertAdjacentElement('afterend', main);
  main.innerHTML = '<h1 class="pt-h c">Звук для телевизора</h1><p class="pt-sub" role="status"></p>';
  var go = document.createElement('button'); go.type = 'button'; go.className = 'pt-key y pt-only'; keys.appendChild(go);
  var S = H.state, P = main.querySelector('p');

  function call() { return !tapped || (!!song && !held && !failed && !ended && S.callme); }
  function report() {
    if (!conn || !conn.isOpen()) return; if (S.progress) wasOn = true;
    var d = { a: 'st', r: r, playing: !!S.playing, prog: !!S.progress, ad: !!S.ad && !S.progress, call: call(), fail: failed, end: ended }, s = JSON.stringify(d); if (s === last || r == null) return; last = s; conn.send({ t: 'msg', d: d });
  }
  function draw() {
    var c = call(), t = gone || (!host ? 'Ждём телевизор…' : !tapped ? 'Нажмите кнопку, и музыка пойдёт с этого телефона' : c ? 'Нажмите «Включить», чтобы песня зазвучала' : failed ? 'Эта песня не играет, выберите другую на телевизоре' : S.playing && S.progress ? 'Играет. Не закрывайте страницу и сделайте погромче' : held ? 'Пауза' : song ? 'Песня загружается…' : 'Готово! Ждём песню. Сделайте погромче');
    if (P.textContent !== t) P.textContent = t;
    var b = gone ? 'На главную' : c ? (tapped ? 'Включить' : 'Включить звук') : S.playing ? 'Играет' : 'Готово'; if (go.textContent !== b) go.textContent = b;
    go.disabled = !gone && !c; go.classList.toggle('pulse', c && !gone); deck.classList.toggle('pt-play', !!S.playing); report();
  }
  H.party.fail = function () { failed = true; draw(); }; H.party.change = draw; setInterval(function () {
    if (song && wasOn && !held && !ended && !S.playing && !S.callme && !S.ad && !failed) { ended = true; }   /* две минуты прошли или песня кончилась */
    draw();
  }, 400);
  go.addEventListener('click', function () {
    if (gone) { location.href = location.pathname; return; }
    if (!tapped) { tapped = true; H.unlock(); H.awake(true); if (song) start(true); } else if (song) H.start();
    draw();
  });
  function start(auto) { failed = ended = held = wasOn = false; H.party.n = 0; H.play(song, auto); draw(); }

  function got(d) {
    if (d.a === 'who') { conn.send({ t: 'msg', d: { a: 'hi', r: r, playing: !!S.playing, prog: !!S.progress } }); last = ''; draw(); return; }
    if (d.a === 'play') H.loaded.then(function () { var s = H.find(d.c); r = d.r; last = ''; if (!s) { failed = true; draw(); return; } song = s; start(tapped); });
    else if (d.a === 'pause') { held = true; if (S.playing) H.pause(); }
    else if (d.a === 'go') { if (ended && song) start(true); else { held = false; H.start(); } }
    else if (d.a === 'alt' && song) { failed = ended = held = wasOn = false; H.state.progress = false; H.alt(); H.start(); }
    else if (d.a === 'stop') { song = null; H.stop(); }
    else if (d.a === 'bye') over('Теперь музыка играет с телевизора');
    draw();
  }
  function over(t) { gone = t; song = null; H.stop(); H.awake(false); if (conn) { conn.stop(); conn = null; } draw(); }
  var again = null;
  conn = N.connect({
    hello: function () { return { t: 'sound', room: q[1], sk: q[2] }; },
    state: function (s, why) { if (s === 'closed') over(why === 'other' ? 'Звук включили на другом телефоне' : 'Игра на телевизоре закончена'); else if (s === 'lost') { host = false; draw(); } },
    on: function (m) {
      if (m.t === 'noroom') { clearTimeout(again); again = setTimeout(function () { if (conn) conn.send({ t: 'sound', room: q[1], sk: q[2] }); }, 2500); host = false; }
      else if (m.t === 'joined') { host = m.host; }
      else if (m.t === 'host') host = m.on;
      else if (m.t === 'msg' && m.d) got(m.d);
      draw();
    }
  });
  draw();
})();
