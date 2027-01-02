/* Игра на телефонах: экран гостя. Показывает то, что прислал ведущий, и отправляет ему год. */
(function () {
  'use strict';
  var C = window.HSParty, V = window.HSView, N = window.HSNet, esc = V.esc;
  var app = document.getElementById('app'), bar = document.getElementById('net'), stage = document.getElementById('stage');
  var KEY = 'hs-guest', MIN_H = 730, me = {}, conn = null, view = null, shown = '', hostOn = true, noroom = 0, lastYear = null, dial = null, sent = null, end = null, cd = null, wake = null;
  try { me = JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) {}
  if (!me.id) me.id = N.id();
  function save() { try { localStorage.setItem(KEY, JSON.stringify(me)); } catch (e) {} }

  var typing = false;
  function fit() {
    if (typing) return;   /* клавиатура на экране: размер не трогаем */
    var cs = getComputedStyle(document.body), w = document.body.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight), h = document.body.clientHeight - parseFloat(cs.paddingTop) - parseFloat(cs.paddingBottom);
    var s = Math.min(w / 390, h / MIN_H); stage.style.height = Math.max(MIN_H, h / s) + 'px'; stage.style.transform = 'scale(' + s + ')';
  }
  window.addEventListener('resize', fit); fit();
  document.addEventListener('focusin', function (e) { if (e.target.tagName === 'INPUT') typing = true; });
  document.addEventListener('focusout', function () { typing = false; setTimeout(function () { window.scrollTo(0, 0); fit(); }, 60); });

  var BADGE = '<div class="badge"><b>HITSTAR RUS</b><span>by Igor Ales</span></div>', DOTS = '<div class="wait" aria-hidden="true"><i></i><i></i><i></i></div>';
  function cover() { return '<img class="cas" src="../assets/covers/' + esc((view && view.look) || 'classic') + '.webp?v=5" alt="" width="300" height="188">'; }
  /* за что дают пункты: показываем до начала игры */
  var HOW = '<section class="pt-how"><h2>За что дают пункты</h2><p><b class="c2">2</b>Точный год</p><p><b class="c1">1</b>Год неточный, но место между твоими картами верное</p><p><b class="c0">0</b>Промах</p></section>';
  function $(s) { return app.querySelector(s); }
  function put(k, html) { if (shown === k) return false; shown = k; dial = null; cd = null; app.className = ''; var old = app.parentNode.querySelector('.pt-pop'); if (old) { old.remove(); app.parentNode.classList.remove('popping'); } app.innerHTML = html; return true; }

  var room = (location.search.match(/^\?(\d{4})\b/) || location.search.match(/[?&]g=(\d{4})\b/) || [])[1] || null;

  function askCode(msg) {
    shown = ''; put('code', BADGE + '<h1 class="pt-h c" style="margin-top:14px">Код игры</h1><p class="pt-sub">' + esc(msg || 'Четыре цифры с экрана ведущего') + '</p>' +
      '<form style="display:contents"><input class="pt-in c" inputmode="numeric" autocomplete="off" maxlength="4" aria-label="Код игры" style="font-size:40px;height:76px;letter-spacing:12px"><div class="sp"></div><div class="pt-keys"><button class="pt-key y">Дальше</button></div></form>');
    var i = $('input'); i.addEventListener('input', function () { i.value = i.value.replace(/\D/g, ''); });
    $('form').addEventListener('submit', function (e) { e.preventDefault(); if (i.value.length !== 4) { i.focus(); return; } room = i.value; i.blur(); try { history.replaceState(null, '', '?' + room); } catch (x) {} askName(); });
  }
  function askName() {
    put('name', BADGE + cover() + '<h1 class="pt-h c" style="font-size:32px">Как тебя зовут?</h1><form style="display:contents"><label class="pt-lab" for="nm">Уже в игре? Напиши то же имя, пункты сохранятся</label><input class="pt-in" id="nm" autocomplete="given-name" autocapitalize="words" maxlength="' + C.NAME_MAX + '" value="' + esc(me.name || '') + '"><div class="sp"></div><div class="pt-keys"><button class="pt-key y">Войти в игру</button></div></form>');
    $('form').addEventListener('submit', function (e) {
      e.preventDefault(); var n = C.cleanName($('#nm').value); if (!n) { $('#nm').focus(); return; }
      $('#nm').blur(); me.name = n; me.room = room; save(); join(); awake();
    });
  }
  function waiting(t, s) { put('wait' + t, BADGE + '<div class="sp"></div><h1 class="pt-h c">' + esc(t) + '</h1>' + (s ? '<p class="pt-sub">' + esc(s) + '</p>' : '') + DOTS + '<div class="sp"></div>'); }
  function ended(t, s, again) {
    if (conn) { conn.stop(); conn = null; } bar.hidden = true; view = null; clearInterval(retry);
    put('end' + t, BADGE + '<div class="sp"></div><h1 class="pt-h c">' + esc(t) + '</h1><p class="pt-sub">' + esc(s) + '</p><div class="sp"></div><div class="pt-keys"><button type="button" class="pt-key y">' + esc(again) + '</button></div>');
    $('button').addEventListener('click', function () { if (again === 'Ввести код') { room = null; askCode(); } else join(); });
  }

  var retry = null;
  function hi() { return { a: 'hi', name: me.name }; }
  function join() {
    noroom = 0; clearInterval(retry); if (conn) conn.stop();
    waiting('Подключаемся…', 'Если сервер спал, это займёт до минуты');
    conn = N.connect({
      hello: function () { return { t: 'join', room: room, id: me.id, name: me.name }; },
      state: function (s, why) {
        if (s === 'closed') {
          if (why === 'kick') ended('Ты вне игры', 'Ведущий убрал тебя из списка. Можно войти снова.', 'Войти снова');
          else if (why === 'end') ended('Игра закончена', 'Ведущий закрыл игру.', 'Ввести код');
          else if (why === 'other') ended('Игра открыта в другом окне', 'На этом телефоне игра уже открыта в другой вкладке.', 'Играть здесь');
          else ended('Не получилось войти', 'Попробуй ещё раз.', 'Войти снова');
          return;
        }
        note();
      },
      on: function (m) {
        if (m.t === 'noroom') { noroom++; clearTimeout(retry); if (!view && noroom > 3) waiting('Ждём ведущего', 'Комнаты ' + room + ' пока нет. Проверь код на его экране.'); note(); retry = setTimeout(function () { if (conn) conn.send({ t: 'join', room: room, id: me.id, name: me.name }); }, 1500); return; }
        if (m.t === 'full') { ended('Мест нет', 'В этой игре уже ' + C.MAX_PLAYERS + ' игроков.', 'Ввести код'); return; }
        if (m.t === 'joined') { noroom = 0; hostOn = m.host; note(); if (!view) waiting('Почти готово', ''); return; }
        if (m.t === 'host') { hostOn = m.on; if (m.on) conn.send({ t: 'msg', d: hi() }); note(); return; }
        if (m.t === 'msg' && m.d) got(m.d);
      }
    });
  }
  function note() {
    var t = !conn ? '' : !conn.isOpen() || noroom ? (view ? 'Связь пропала, подключаемся снова…' : '') : !hostOn && view ? 'Ждём ведущего: он отошёл от игры' : '';
    bar.textContent = t; bar.hidden = !t;
  }
  function awake() { try { if ('wakeLock' in navigator && document.visibilityState === 'visible') navigator.wakeLock.request('screen').then(function (l) { wake = l; }).catch(function () {}); } catch (e) {} }
  document.addEventListener('visibilitychange', function () { if (conn && document.visibilityState === 'visible') awake(); });

  function got(v) {
    if (v.phase === 'full') { ended('Мест нет', 'В этой игре уже ' + C.MAX_PLAYERS + ' игроков.', 'Ввести код'); return; }
    if (!view || view.r !== v.r || view.phase !== v.phase) sent = null;
    view = v; if (v.me && v.me.name) me.now = v.me.name;
    /* связь пропала в момент ответа: ведущий его не получил — отправляем ещё раз */
    if (v.phase === 'song' && sent != null && v.me.ans == null) conn.send({ t: 'msg', d: { a: 'answer', y: sent, r: v.r } });
    render();
  }
  function lamps(ps, done) {
    return ps.map(function (p) { return '<div class="pt-lamp' + ((done ? p.done : p.on) ? ' on' : '') + (p.on ? '' : ' off') + '"><span><i class="l"></i><em>' + esc(p.name) + '</em></span></div>'; }).join('');
  }
  function answer(y) { if (sent != null) return; lastYear = y; sent = y; conn.send({ t: 'msg', d: { a: 'answer', y: y, r: view.r } }); render(); }
  function firstYear(v) { return lastYear == null ? V.middle(v.range) : Math.max(v.range[0], Math.min(v.range[1], lastYear)); }
  /* таймер ведущего: время вышло — засчитываем год, который стоит на колесе */
  function clockTick() {
    if (!dial || !view || view.phase !== 'song' || view.me.ans != null || sent != null) return;
    if (end == null) { dial.time(null); return; }
    var ms = end - performance.now(); dial.time(ms, view.timer * 1000);
    if (ms <= 0 && view.timer) answer(dial.get());
  }
  setInterval(clockTick, 250);
  /* все ответили: ведущий прислал отсчёт до ответа */
  function countTick() { if (dial) dial.count(cd == null ? null : Math.max(1, Math.min(3, Math.ceil((cd - performance.now()) / 1000)))); }
  setInterval(countTick, 100);
  function headline() { return V.head({ name: view.me.name, pts: view.me.pts, target: view.target }); }

  /* Ответ. Кассета колоды крупно переворачивается посередине, потом уезжает наверх, и появляется результат.
     Счёт до переворота старый, чтобы не выдать результат раньше времени. */
  var CALM = window.matchMedia && matchMedia('(prefers-reduced-motion:reduce)').matches;
  function result(v, live) {
    var s = v.song, m = v.me, T = { gold: '+2 пункта', card: '+1 пункт', miss: 'Нет пункта', none: 'Нет ответа' }, won = m.res === 'gold' || m.res === 'card', need = v.target - m.pts, key = 'ans' + v.r;
    var why = m.res ? C.why(m.cards.filter(function (c) { return !won || c.c !== s.c; }).map(function (c) { return c.y; }), m.ans, s.y, m.res) : 'Песня вышла в ' + s.y + ' году', far = function (p) { return p.ans == null ? 9999 : Math.abs(p.ans - s.y); };
    var tape = HSCassette.make({ look: v.look, y: s.y, a: s.a, t: s.t, p: s.p });
    var first = live; live = live && !CALM && !!tape;
    var now = headline(); if (live && won) { m.pts -= m.res === 'gold' ? 2 : 1; var before = headline(); m.pts += m.res === 'gold' ? 2 : 1; }
    put(key, '<div class="pt-top">' + (before || now) + '</div>' +
      '<h1 class="pt-big fd ' + (m.res || 'none') + '">' + (T[m.res] || 'Ответ') + '</h1><p class="pt-sub fd">' + esc(why) + '</p>' +
      '<div class="pt-ax' + (m.res === 'gold' ? ' gold' : '') + '"><div class="bay fd"><i></i></div><b class="pt-its" aria-hidden="true">Это же…</b><div class="cs"></div></div>' +
      '<section class="pt-wa fd"><h2>Кто что ответил</h2><div class="pt-wg">' + v.players.slice().sort(function (a, b) { return far(a) - far(b); }).map(function (p) { return '<div class="' + (p.res || 'none') + (p.me ? ' me' : '') + '"><em>' + esc(p.name) + '</em><b>' + (p.ans == null ? '—' : p.ans) + '</b></div>'; }).join('') + '</div><p class="pt-why">Точно в год: 2 пункта. Верное место между своими картами: 1 пункт</p></section>' +
      '<section class="pt-wa fd"><h2>Твои карты</h2>' + V.wall(m.cards, won ? s.c : null) + '</section><div class="sp"></div>' +
      '<p class="pt-sub fd" style="font-weight:700">' + (m.win ? 'У тебя ' + C.pts(m.pts) + '!' : need > 0 ? 'До победы ещё ' + C.pts(need) : '') + '</p>');
    var ax = $('.pt-ax'), cs = $('.cs'), z = 1.13, wall = $('.pt-wall');
    if (tape) cs.appendChild(tape.el); else { ax.classList.add('txt'); cs.innerHTML = V.row(s, false); HSCassette.load().then(function () { if (shown === key) { shown = ''; result(v, false); } }, function () {}); }
    /* много игроков или карт, низкий экран: сначала ужимаем кассету, потом строки */
    function over() { return app.scrollHeight > app.clientHeight + 1; }
    function size() { ax.style.setProperty('--z', z.toFixed(3)); }
    size(); if (over()) app.classList.add('tight'); while (tape && over() && z > 0.62) { z -= 0.04; size(); if (z < 0.95) app.classList.add('s1'); if (z < 0.85) app.classList.add('s2'); } if (over()) { wall.style.maxHeight = '52px'; wall.style.overflow = 'auto'; wall.scrollTop = 9999; }
    if (!live) { if (tape) tape.open(true); if (first && m.res) V.pop(app.parentNode, { res: m.res, why: why }); return; }
    /* кассета ждёт посередине экрана */
    var a = app.getBoundingClientRect(), c = ax.getBoundingClientRect(), k = a.height / app.offsetHeight;
    ax.style.setProperty('--dy', ((a.top + a.height * 0.5 - c.top - c.height / 2) / k).toFixed(1) + 'px'); app.classList.add('pre');
    function later(f, ms) { setTimeout(function () { if (shown === key) f(); }, ms); }
    tape.ready(700).then(function () { later(function () { tape.open(); }, 500); later(function () {
      /* сначала на весь экран пункты и причина, под ними экран уже раскладывается; монета долетает, и счёт растёт */
      if (m.res) V.pop(app.parentNode, { res: m.res, why: why, to: function () { return $('.cnt b'); }, onland: function () { if (shown !== key) return; $('.pt-top').innerHTML = now; if (won) $('.pt-top').classList.add('up'); } }); else $('.pt-top').innerHTML = now;
      later(function () { app.classList.add('go'); app.classList.remove('pre'); }, 260);
    }, 1900); });
  }

  function render() {
    var v = view, m = v.me;
    HSCassette.load().catch(function () {});
    if (v.phase === 'out') { ended('Ты вне игры', 'Ведущий убрал тебя из списка. Можно войти снова.', 'Войти снова'); return; }
    if (v.phase === 'lobby') {
      put('lobby', BADGE + cover() + '<h1 class="pt-h c">Ты в игре!</h1><p class="pt-sub">Колода «' + esc(v.deck) + '», победа на ' + v.target + ' пунктах</p><div class="pt-lamps"></div><div class="sp"></div>' + HOW + '<div class="sp"></div><p class="pt-sub">Ждём, когда ведущий начнёт</p>' + DOTS);
      $('.pt-sub').textContent = 'Колода «' + v.deck + '», победа на ' + v.target + ' пунктах'; $('.pt-lamps').innerHTML = lamps(v.players, false); $('.cas').hidden = v.players.length > 6; return;
    }
    if (v.phase === 'song') {
      var a = m.ans != null ? m.ans : sent;
      if (shown !== 'dial' + v.r) {
        var was = shown; put('dial' + v.r, '');
        dial = V.dial(app, { name: m.name, n: v.n, seen: m.seen, hit: m.hit, pts: m.pts, target: v.target, range: v.range, cards: m.cards, year: a != null ? a : firstYear(v), onanswer: answer });
        if (a == null && /^(lobby|ans|win)/.test(was)) { dial.flash(); V.chime(); }   /* новая песня */
      }
      end = v.left == null ? null : performance.now() + v.left;
      if (a != null) dial.lock(a, v.players); else clockTick();
      cd = v.cd == null ? null : performance.now() + v.cd; countTick();
      return;
    }
    if (v.phase === 'answer') { if (shown !== 'ans' + v.r) result(v, /^dial/.test(shown)); return; }
    if (v.phase === 'win') {
      var w = v.players.filter(function (p) { return p.win; }).map(function (p) { return p.name; });
      var fresh = /^ans/.test(shown);   /* после перезагрузки праздник не повторяем */
      put('win' + v.n, headline() + '<h1 class="pt-big gold">' + (m.win ? 'Победа!' : esc((w.length > 1 ? 'Побеждают ' : 'Побеждает ') + w.join(' и ') + '!')) + '</h1><p class="pt-sub">Твои карты</p>' + V.wall(m.cards) + V.board(v.players, v.target) + '<div class="sp"></div><p class="pt-sub">Ведущий может начать ещё одну игру</p>');
      app.className = 's1';   /* карты помельче: место нужно для фактов об игроках */
      if (fresh && m.win) V.victory(app.parentNode, m.name);
    }
  }

  /* вернулся в ту же игру — заходим сразу, имя не спрашиваем */
  if (!room) askCode(); else if (me.name && me.room === room) { join(); awake(); } else askName();
})();
