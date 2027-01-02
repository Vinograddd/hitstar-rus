/* Игра на телевизоре: ведущий — сам телевизор, управление пультом (стрелки, ОК, Назад), указкой или мышью.
   Правила — party-core.js, связь — party-net.js, музыка — party-music.js. Игроки входят со своих телефонов.
   Если телевизор не играет музыку, её играет любой телефон: он входит по QR-коду «Звук» (party-sound.js).
   Код простой, чтобы его понимали браузеры телевизоров с 2020 года (Chromium 68). */
(function () {
  'use strict';
  var C = window.HSParty, V = window.HSView, N = window.HSNet, esc = V.esc, VER = (document.currentScript.src.match(/\?v=\d+/) || [''])[0];
  var stage = document.getElementById('stage'), m = document.getElementById('m'), dim = document.getElementById('dim'), bar = document.getElementById('net');
  var STORE = 'hs-tv', OPT = 'hs-tv-opt', KEEP_MS = 6 * 3600 * 1000, CD = 3000;
  var opt = { target: 10, timer: 0, snd: 'tv', deck: null }, decks = [], songsBy = {}, by = {}, P = null, scr = 'decks', shown = '', conn = null, lost = null, sendT = null, paused = false, rest = null, tape = null, flipped = false, ph = 0, show = null, sc = null, sound = { on: false, st: null, hi: false }, soundT = null, failed = false, loadAt = 0;
  try { var o = JSON.parse(localStorage.getItem(OPT)) || {}; Object.keys(opt).forEach(function (k) { if (o[k] != null) opt[k] = o[k]; }); } catch (e) {}
  if (C.TARGETS.indexOf(opt.target) < 0) opt.target = 10; if (C.TIMERS.indexOf(opt.timer) < 0) opt.timer = 0;
  function keep() { try { localStorage.setItem(OPT, JSON.stringify(opt)); } catch (e) {} }

  /* ---------- размер экрана ---------- */
  /* меряем то, что видно на самом деле: innerWidth в браузере Fire TV бывает вдвое больше экрана */
  var seen = '';
  function fit() {
    var d = document.documentElement, v = window.visualViewport, w = Math.min(window.innerWidth, d.clientWidth || 1e5), h = Math.min(window.innerHeight, d.clientHeight || 1e5);
    if (v && v.width > 100 && v.height > 100) { w = Math.min(w, v.width * v.scale); h = Math.min(h, v.height * v.scale); }
    var s = Math.min(w / 1920, h / 1080), k = w + 'x' + h; if (k === seen || !(s > 0)) return; seen = k;
    stage.style.transform = 'translate(' + Math.round((w - 1920 * s) / 2) + 'px,' + Math.round((h - 1080 * s) / 2) + 'px) scale(' + s + ')';
  }
  window.addEventListener('resize', fit); if (window.visualViewport) visualViewport.addEventListener('resize', fit); setInterval(fit, 1000); fit();   /* панель браузера прячется без предупреждения */
  /* во весь экран, без адресной строки: можно только по нажатию */
  function full() {
    var d = document.documentElement, f = d.requestFullscreen || d.webkitRequestFullscreen; if (!f || document.fullscreenElement || document.webkitFullscreenElement) return;
    try { var p = f.call(d); if (p && p.catch) p.catch(function () {}); } catch (e) {}
  }
  function $(s, r) { return (r || m).querySelector(s); }
  function all(s, r) { return [].slice.call((r || m).querySelectorAll(s)); }
  function shrink(el, max, min) { var f = max; el.style.fontSize = f + 'px'; while (el.scrollWidth > el.clientWidth + 1 && f > min) { f -= 4; el.style.fontSize = f + 'px'; } }

  /* ---------- звуки кнопок: через WebAudio, чтобы не мешать песне ---------- */
  var ac = null, snd = {};
  function wakeAudio() {
    try { if (!ac) { var A = window.AudioContext || window.webkitAudioContext; ac = new A(); ['play', 'stop', 'insert'].forEach(function (k) { fetch('../assets/sounds/' + k + '.m4a').then(function (r) { return r.arrayBuffer(); }).then(function (b) { var p = ac.decodeAudioData(b, function (d) { snd[k] = d; }, function () {}); if (p && p.catch) p.catch(function () {}); }).catch(function () {}); }); } if (ac.state === 'suspended') ac.resume(); } catch (e) {}
  }
  function sfx(k) { try { if (!ac || !snd[k]) return; var s = ac.createBufferSource(); s.buffer = snd[k]; s.connect(ac.destination); s.start(); } catch (e) {} }

  /* ---------- не гасить экран ---------- */
  var lock = null, vid = null;
  function awake() {
    try { if ('wakeLock' in navigator) { if (!lock) navigator.wakeLock.request('screen').then(function (l) { lock = l; l.addEventListener('release', function () { lock = null; }); }).catch(function () {}); return; } } catch (e) {}
    if (opt.snd !== 'phone' || vid) return;   /* на старом телевизоре экран не гаснет, пока идёт видео: крутим пустой ролик */
    vid = document.createElement('video'); vid.src = '../media/empty.mp4'; vid.loop = vid.muted = true; vid.setAttribute('playsinline', ''); vid.style.cssText = 'position:absolute;left:0;top:0;width:2px;height:2px;opacity:.01'; stage.appendChild(vid); var p = vid.play(); if (p && p.catch) p.catch(function () {});
  }
  document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'visible' && P) awake(); });

  /* ---------- пульт ---------- */
  var cur = null;
  function scope() { return dim.hidden ? m : dim; }
  function focus(el) { if (cur && cur !== el) cur.classList.remove('fo'); cur = el || null; if (el) { el.classList.add('fo'); try { el.focus({ preventScroll: true }); } catch (e) {} } }
  function start(r) { focus($('[data-d]', r) || $('button:not([disabled])', r)); }
  function alive() { return cur && scope().contains(cur) && !cur.disabled && !cur.hidden; }
  function move(dx, dy) {
    if (!alive()) { start(scope()); return; }
    if (dx && cur.classList.contains('set')) { change(cur, dx); return; }
    var a = cur.getBoundingClientRect(), best = null, bs = 1e9, ax = a.left + a.width / 2, ay = a.top + a.height / 2;
    all('button', scope()).forEach(function (b) {
      if (b === cur || b.disabled || b.hidden) return; var r = b.getBoundingClientRect(), x = r.left + r.width / 2 - ax, y = r.top + r.height / 2 - ay, main = dx ? x * dx : y * dy, side = Math.abs(dx ? y : x);
      if (main < 4 || (dx && side > main * 1.2 && side > r.height)) return;
      var s = main + side * (dx ? 3 : 1.2); if (s < bs) { bs = s; best = b; }
    });
    if (best) focus(best);
  }
  function press(el) { el = el || cur; if (!el || el.disabled) return; el.click(); }
  document.addEventListener('keydown', function (e) {
    var k = e.keyCode, n = e.key; wakeAudio();
    if (skip) { e.preventDefault(); if (!e.repeat && Date.now() - born > 900) skip(); return; }   /* первое нажатие могло остаться от набора адреса */
    if (n === 'ArrowLeft' || k === 37) move(-1, 0); else if (n === 'ArrowRight' || k === 39) move(1, 0);
    else if (n === 'ArrowUp' || k === 38) move(0, -1); else if (n === 'ArrowDown' || k === 40) move(0, 1);
    else if (n === 'Enter' || k === 13 || k === 23 || n === ' ') { if (e.repeat) { e.preventDefault(); return; } if (alive()) press(); else start(scope()); }
    else if (k === 461 || k === 10009 || n === 'Escape' || n === 'Backspace' || n === 'GoBack' || n === 'BrowserBack') { if (!back()) return; }
    else if (n === 'MediaPlayPause' || n === 'MediaPlay' || n === 'MediaPause' || k === 415 || k === 19 || k === 10252 || k === 179) { if (scr === 'song' || scr === 'answer') pause(); }
    else return;
    e.preventDefault();
  });
  /* указка LG, мышь, курсор TV Bro */
  document.addEventListener('mousemove', function (e) { var b = e.target.closest && e.target.closest('button'); if (b && b !== cur && !b.disabled && scope().contains(b)) focus(b); });
  document.addEventListener('pointerdown', wakeAudio, true);
  stage.addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b || b.disabled || !scope().contains(b)) return; wakeAudio();
    if (b.classList.contains('set')) { change(b, e.target.tagName === 'U' && e.target.dataset.x === '-1' ? -1 : 1); return; }
    var f = acts[b.dataset.a]; if (f) f(b);
  });
  /* «Назад» на пульте браузер понимает как шаг по истории: держим в ней запасную запись, пока есть куда возвращаться */
  var guard = false;
  function hold() { if (guard || scr === 'decks') return; guard = true; try { history.pushState({ tv: 1 }, ''); } catch (e) {} }
  window.addEventListener('popstate', function () { if (!guard) return; guard = false; back(); hold(); });
  function back() {
    if (!dim.hidden) { var no = $('[data-a=no]', dim); if (no) press(no); return true; }
    if (scr === 'lobby') { acts.decks(); return true; }
    if (scr === 'song' || scr === 'answer' || scr === 'win' || scr === 'final') { quit(); return true; }
    return false;
  }

  /* ---------- окошко ---------- */
  var dlgKind = null, under = null;
  function dialog(kind, html) { if (dim.hidden) under = cur; dlgKind = kind; dim.innerHTML = '<div class="dlg" role="dialog" aria-modal="true">' + html + '</div>'; dim.hidden = false; start(dim); }
  function shut() { if (dim.hidden) return; dim.hidden = true; dim.innerHTML = ''; dlgKind = null; cur = null; if (under && m.contains(under) && !under.disabled) focus(under); else start(m); under = null; }
  function btn(a, t, y) { return '<button type="button" class="k' + (y ? ' y' : '') + '" data-a="' + a + '"' + (y ? ' data-d' : '') + '>' + t + '</button>'; }

  /* ---------- память ---------- */
  function save() { if (!P) return; P.t = Date.now(); try { localStorage.setItem(STORE, JSON.stringify(P)); } catch (e) {} }
  function drop() { try { localStorage.removeItem(STORE); } catch (e) {} }
  function saved() { try { var s = JSON.parse(localStorage.getItem(STORE)); if (s && s.g && s.g.v === 1 && s.room && s.g.phase !== 'lobby' && Date.now() - s.t < KEEP_MS) return s; } catch (e) {} return null; }

  /* ---------- колоды ---------- */
  function deckOf(id) { return decks.filter(function (d) { return d.id === id; })[0]; }
  function songsFor(id) {
    if (songsBy[id]) return Promise.resolve(songsBy[id]);
    return fetch('../data/songs' + (id === '1' ? '' : '-' + id) + '.json', { cache: 'no-cache' }).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) {
      return (songsBy[id] = d.songs.filter(function (s) { return s.sources && s.sources.some(function (x) { return x.type === 'rutube' || x.type === 'youtube'; }); }));
    });
  }
  function useSongs(l) { by = {}; l.forEach(function (s) { by[s.code] = s; }); }
  function songs() { return Object.keys(by).map(function (k) { return by[k]; }); }
  function choose(d) {
    opt.deck = d.id; keep();
    songsFor(d.id).then(function (l) {
      useSongs(l); var old = P, g = C.create({ deck: d.id, deckName: d.name, look: d.look, target: opt.target, timer: opt.timer, songs: songs() });
      if (old) { g.players = old.g.players.filter(function (p) { return p.on; }).map(function (p) { return { id: p.id, name: p.name, on: p.on, cards: [], ans: null, res: null, seen: 0, hit: 0, gold: 0, err: 0, tries: 0 }; }); old.g = g; }
      else P = { g: g, key: N.id(24), sk: N.id(8), room: null };
      scr = 'lobby'; if (!conn) connect(); changed(); awake(); hold();
    }).catch(function () { note('Колода не загрузилась. Проверьте интернет.', 4000); });
  }
  function resume(s) {
    songsFor(s.g.deck).then(function (l) {
      useSongs(l); var g = s.g;
      if ((g.cur && !by[g.cur]) || g.players.some(function (p) { return p.cards.some(function (c) { return !by[c.c]; }); })) { drop(); render(); return; }   /* колоду с тех пор изменили */
      P = s; g.cd = null; opt.target = g.target; opt.timer = g.timer; scr = g.phase; flipped = scr === 'answer'; ph = flipped ? 4 : 0; paused = false; rest = null;
      connect(); awake(); hold(); render(); if (scr === 'song') { if (g.end) { rest = Math.max(1000, g.end - s.t); g.end = null; } playSong(); } else if (scr === 'answer') paused = true, render();
    }).catch(function () { note('Колода не загрузилась. Проверьте интернет.', 4000); });
  }

  /* ---------- связь ---------- */
  var noteT = null;
  function note(t, ms) { clearTimeout(noteT); bar.textContent = t || ''; bar.hidden = !t; if (t && ms) noteT = setTimeout(function () { bar.hidden = true; }, ms); }
  function connect() {
    conn = N.connect({
      hello: function () { return { t: 'host', key: P.key, room: P.room || undefined, sk: P.sk }; },
      state: function (s, why) {
        clearTimeout(lost);
        if (s === 'open') { note(''); return; }
        if (s === 'lost') { lost = setTimeout(function () { if (P && P.room) note('Связь пропала, подключаемся снова…'); }, 1500); return; }
        conn = null; if (!P) return;
        if (why === 'other') { P = null; music.stop(); scr = 'decks'; shown = ''; render(); note('Игра открыта в другом окне', 6000); }
        else { note('Сервер сейчас занят. Попробуйте ещё раз чуть позже.', 6000); P = null; scr = 'decks'; render(); }
      },
      on: function (d) {
        if (!P) return; var g = P.g, p;
        if (d.t === 'hosted') { var moved = P.room && P.room !== d.room; P.room = d.room; g.players.forEach(function (x) { x.on = d.on.indexOf(x.id) >= 0; }); sound.on = !!d.snd; if (sound.on) toSound({ a: 'who' }); changed(); if (moved && scr !== 'lobby') acts.qr(); return; }
        if (d.t === 'sound') { soundOn(d.on); return; }
        if (d.t === 'snd' && d.d) { fromSound(d.d); return; }
        if (d.t === 'join' || (d.t === 'msg' && d.d && d.d.a === 'hi')) { p = C.join(g, String(d.id), d.t === 'join' ? d.name : d.d.name); if (!p) { conn.send({ t: 'to', id: d.id, d: { phase: 'full' } }); return; } changed(); return; }
        if (d.t === 'off') { p = C.find(g, d.id); if (p) { if (scr === 'lobby') C.leave(g, d.id); else p.on = false; changed(); } return; }
        if (d.t === 'msg' && d.d && d.d.a === 'answer' && C.answer(g, d.id, d.d.y, d.d.r)) changed();
      }
    });
  }
  function changed() { save(); render(); clearTimeout(sendT); sendT = setTimeout(function () { if (!conn || !P) return; P.g.players.forEach(function (p) { if (p.on) conn.send({ t: 'to', id: p.id, d: C.viewFor(P.g, p.id, by) }); }); }, 40); }

  /* ---------- музыка: телевизор или телефон ---------- */
  var box = document.createElement('div'); box.className = 'src'; stage.insertBefore(box, m);   /* под экраном и всегда на одном месте: переставленный плеер загружался бы заново */
  var music = window.HSMusic(box, { change: function () { tick(); }, fail: function () { if (opt.snd === 'tv') trouble(); }, end: function () { paused = true; if (P && P.g.queue.length) music.cue(by[P.g.queue[P.g.queue.length - 1]]); tick(); } });
  function st() { return opt.snd === 'tv' ? music.state : sound.on && sound.st ? sound.st : { playing: false, prog: false }; }
  function toSound(d) { if (conn) conn.send({ t: 'snd', d: d }); }
  function playSong() {
    var g = P.g; paused = false; failed = false; loadAt = Date.now();
    if (opt.snd === 'tv') { music.load(by[g.cur]); tick(); return; }
    music.stop(); sound.st = null; if (sound.on) toSound({ a: 'play', c: g.cur, r: g.r, n: g.n }); else soundDialog(); tick();
  }
  function soundOn(on) {
    clearTimeout(soundT); sound.on = on;
    if (on) { if (opt.snd !== 'phone') { opt.snd = 'phone'; keep(); music.stop(); } note(''); awake(); if (dlgKind === 'sound' || dlgKind === 'fail') shut(); toSound({ a: 'who' }); }
    else { sound.st = null; soundT = setTimeout(function () { if (opt.snd === 'phone' && P) note('Телефон со звуком отключился'); }, 4000); }
    render(); tick();
  }
  function fromSound(d) {
    if (d.a === 'hi') {   /* телефон вошёл: если наша песня на нём уже идёт, не начинаем её заново */
      if ((scr === 'song' || (scr === 'answer' && !paused)) && d.r !== P.g.r) playSong(); else if (scr === 'song' || scr === 'answer') sound.st = { r: d.r, playing: !!d.playing, prog: !!d.prog }; tick(); return;
    }
    if (d.a !== 'st' || d.r !== P.g.r) return;
    sound.st = d; if (d.fail && scr === 'song') trouble(); if (d.end) paused = true; tick();
  }
  function soundUrl() { return location.href.split(/[?#]/)[0].replace(/tv\/(index\.html)?$/, '') + '?zvuk=' + P.room + '.' + P.sk; }
  function guestUrl() { return location.href.split(/[?#]/)[0].replace(/tv\/(index\.html)?$/, '') + 'igra/?' + P.room; }
  function qr(text) {
    var q = window.qrcode(0, 'M'); q.addData(text); q.make(); var n = q.getModuleCount(), d = '';
    for (var r = 0; r < n; r++) for (var c = 0; c < n; c++) if (q.isDark(r, c)) d += 'M' + c + ' ' + r + 'h1v1h-1z';
    return '<div class="qr"><svg viewBox="0 0 ' + n + ' ' + n + '" shape-rendering="crispEdges" role="img" aria-label="QR-код"><path d="' + d + '" fill="#14110d"/></svg></div>';
  }
  function soundDialog() {
    if (!P || !P.room) return;
    dialog('sound', '<h2>Звук на телефоне</h2><p>Наведите на код камеру телефона, который будет играть музыку. Играть на нём тоже можно, но удобнее взять отдельный.</p>' + qr(soundUrl()) + '<div class="ks">' + btn('tvsound', 'Звук с телевизора') + btn('no', 'Готово', 1) + '</div>');
  }
  function trouble() {
    failed = true;
    if (opt.snd === 'phone') dialog('fail', '<h2>Песня не играет</h2><p>Возьмём другую? Эта в счёт не пойдёт.</p><div class="ks">' + btn('retry', 'Ещё раз') + btn('skip', 'Другая песня', 1) + '</div>');
    else dialog('fail', '<h2>Песня не играет</h2><p>Если телевизор совсем не играет музыку, включите звук на телефоне: наведите на код камеру.</p>' + qr(soundUrl()) + '<div class="ks">' + btn('retry', 'Ещё раз') + btn('skip', 'Другая песня', 1) + '</div>');
  }

  /* ---------- ход игры ---------- */
  function begin() { var g = P.g; g.players = g.players.filter(function (p) { return p.on; }); if (!g.players.length) return; g.target = opt.target; g.timer = opt.timer; shut(); C.start(g, C.quiet(songs())); step(); }
  function step() {
    var g = P.g; flipped = false; ph = 0; rest = null; tape = null; shown = '';
    if (g.phase === 'win') { music.stop(); toSound({ a: 'stop' }); scr = 'win'; if (g.players.length > 1) { finale(); return; } changed(); return; }
    scr = 'song'; changed(); sfx('insert'); playSong();
  }
  function reveal() {
    if (P.g.phase !== 'song') return; if (dlgKind === 'wait' || dlgKind === 'fail' || dlgKind === 'other') shut();
    C.reveal(P.g, by); scr = 'answer'; flipped = false; sfx('stop'); changed(); if (tape) tape.open();
        /* 1 — имена падают на шкалу, 2 — загорается верный год и пункты, 3 — счёт растёт, 4 — места меняются */
    var r = P.g.r, go = function (n, ms, f) { setTimeout(function () { if (P && P.g.r === r && scr === 'answer' && ph < n) { ph = n; if (n >= 2) flipped = true; render(); if (f) f(); } }, ms); };
    go(1, 1500, function () { var t = sc ? sc.time : 0; go(2, t); go(3, t + 1300); go(4, t + 2100); });
  }
  function finale() {
    var g = P.g, L = C.board(g), G = []; L.forEach(function (p) { var n = C.points(p), w = g.winners.indexOf(p.id) >= 0, l = G[G.length - 1]; if (l && (w || l[1] === n) && l[2] === w) l[0].push(p.name); else G.push([[p.name], n, w]); });
    scr = 'final'; shown = 'final';   /* телефоны узнают итог вместе с первым местом, чтобы не испортить момент */
    m.innerHTML = '<div class="fin"><div class="sh"></div><button type="button" class="sk" data-a="sum" data-d="1">Итоги</button></div>'; if (dim.hidden) start(m);
    show = HSShow.podium($('.sh'), G.slice(0, 3), { lite: lite, end: function () { acts.sum(); }, snd: function (k, d) { if (k === 'win') { V.fanfare(ac); changed(); } else HSShow.sound(ac, k, d); } });
  }
  function pause() {
    var g = P.g, s = st(), run = !paused && (s.playing || s.prog);
    if (run) { paused = true; if (g.end && !g.cd) { rest = Math.max(1000, g.end - Date.now()); g.end = null; changed(); } if (opt.snd === 'tv') music.pause(); else toSound({ a: 'pause' }); sfx('stop'); }
    else { var fresh = paused; paused = false; if (!fresh || (scr === 'answer' && !s.prog && !(opt.snd === 'tv' && music.state.ended))) playSong(); else if (opt.snd === 'tv') music.play(); else toSound({ a: 'go' }); }
    tick();
  }
  function quit() { dialog('quit', '<h2>Закончить игру?</h2><p>Набранные пункты пропадут.</p><div class="ks">' + btn('end', 'Закончить') + btn('no', 'Играть дальше', 1) + '</div>'); }
  function change(el, d) {
    var k = el.dataset.set, l = k === 'target' ? C.TARGETS : k === 'timer' ? C.TIMERS : ['tv', 'phone'], i = l.indexOf(opt[k]); opt[k] = l[(i + d + l.length) % l.length]; keep(); P.g.target = opt.target; P.g.timer = opt.timer;
    if (k === 'snd') { if (opt.snd === 'phone') { awake(); if (!sound.on) soundDialog(); } else if (sound.on) { conn.send({ t: 'snd', d: { a: 'bye' } }); } }
    changed();
  }
  var acts = {
    deck: function (b) { full(); choose(deckOf(b.dataset.id)); }, cont: function () { full(); var s = saved(); if (s) resume(s); },
    decks: function () { scr = 'decks'; changed(); }, begin: begin, no: shut,
    qr: function () { dialog('qr', '<h2>Вход для игроков</h2><p>Код игры: <b>' + esc(P.room) + '</b></p>' + qr(guestUrl()) + '<div class="ks">' + btn('no', 'Готово', 1) + '</div>'); },
    pause: pause,
    other: function () { dialog('other', '<h2>Другая песня?</h2><p>Эта в счёт не пойдёт, все ответят заново.</p><div class="ks">' + btn('no', 'Назад') + (opt.snd === 'tv' && !music.hasAlt() ? '' : btn('alt', 'Другая запись')) + btn('skip', 'Другая песня', 1) + '</div>'); },
    skip: function () { shut(); C.skip(P.g); step(); },
    retry: function () { shut(); playSong(); },
    alt: function () { shut(); paused = false; P.g.end = null; rest = null; loadAt = Date.now(); if (opt.snd === 'tv') music.alt(); else { sound.st = null; toSound({ a: 'alt' }); } changed(); },
    show: function () {
      var w = C.waiting(P.g); if (!w.length || (P.g.end && Date.now() > P.g.end)) { reveal(); return; }
      dialog('wait', '<h2>Показать ответ?</h2><p>Ещё думают: ' + esc(w.map(function (p) { return p.name; }).join(', ')) + '</p><div class="ks">' + btn('no', 'Подождать') + btn('open', 'Показать', 1) + '</div>');
    },
    open: function () { shut(); reveal(); }, next: function () { C.advance(P.g); step(); },
    sum: function () { if (show) show.stop(); show = null; if (!P || scr !== 'final') return; scr = 'win'; changed(); },
    again: begin, newdeck: function () { scr = 'decks'; music.stop(); toSound({ a: 'stop' }); render(); },
    end: function () { shut(); if (conn) { conn.send({ t: 'close' }); var c = conn; conn = null; setTimeout(function () { c.stop(); }, 150); } music.stop(); drop(); P = null; tape = null; sound = { on: false, st: null }; if (opt.snd === 'phone') { opt.snd = 'tv'; keep(); } scr = 'decks'; shown = ''; render(); },
    tvsound: function () { opt.snd = 'tv'; keep(); shut(); render(); if (scr === 'song') playSong(); }
  };

  /* таймер идёт, когда песня зазвучала; отсчёт 3-2-1 — когда ответили все или вышло время */
  setInterval(function () {
    if (!P || scr !== 'song') return; var g = P.g, now = Date.now(), s = st();
    if (g.timer && !g.end && !paused && s.playing && s.prog) { g.end = now + (rest || g.timer * 1000); rest = null; changed(); }
    var late = !!g.end && now > g.end + 2000, ok = (dim.hidden || dlgKind === 'wait') && (late || (!C.waiting(g).length && g.players.some(function (p) { return p.ans != null; })));
    if (ok !== !!g.cd) { g.cd = ok ? now + CD : null; if (ok && dlgKind === 'wait') shut(); changed(); }
    if (g.cd && now >= g.cd) { reveal(); return; }
    tick();
  }, 100);

  /* ---------- экраны ---------- */
  function put(k, html) { if (shown === k) return false; shown = k; m.innerHTML = html; if (dim.hidden) start(m); return true; }
  function top(r) { return '<div class="top"><div class="bd"><b>HITSTAR RUS</b><span>by Igor Ales</span></div><span>' + esc(P && scr !== 'decks' ? P.g.deckName : '') + '</span><span class="r">' + r + '</span></div>'; }
  function cells(n, target, plus) { var o = ''; for (var i = 0; i < target; i++) o += '<u class="' + (i < n - plus ? 'f' : i < n ? 'new' : '') + '"></u>'; return '<div class="br">' + o + '</div>'; }
  function set(k, name, val) { return '<button type="button" class="set" data-set="' + k + '"><span>' + name + '</span><u data-x="-1">◀</u><b>' + val + '</b><u data-x="1">▶</u></button>'; }
  function html(el, h) { if (el && el._h !== h) { el._h = h; el.innerHTML = h; } }
  function text(el, t) { if (el && el.textContent !== t) el.textContent = t; }

  function render() {
    if (scr === 'decks') {
      var s = P ? null : saved();
      if (put('decks' + decks.length + !!s, '<div class="hello"><div class="bd"><b>HITSTAR RUS</b><span>by Igor Ales</span></div><p>Угадайте, в каком году вышла песня. Музыка здесь, ответы на телефонах</p></div><h1 class="pick">Выберите колоду</h1>' + (s ? '<button type="button" class="cont" data-a="cont">Продолжить игру</button>' : '') + '<div class="grid' + (decks.length > 10 ? ' g6' : '') + '">' + decks.map(function (d) { return '<button type="button" class="dk" data-a="deck" data-id="' + d.id + '"' + (d.id === (opt.deck || decks[0].id) ? ' data-d' : '') + '><img src="../assets/covers/' + esc(d.look || 'classic') + '.webp?v=5" alt="">' + esc(d.name) + '<small>' + esc(d.info) + '</small></button>'; }).join('') + '</div>') && s) focus($('.cont'));
      return;
    }
    var g = P.g, ps = g.players;
    if (scr === 'lobby') {
      if (!P.room) { put('wait', top('') + '<div class="wait"><h1>Создаём игру…</h1><p>Сервер просыпается, это может занять до минуты</p></div>'); return; }
      put('lobby' + P.room + g.deck, top('') + '<div class="row lob"><div class="L"><h1>Кто играет</h1><div class="who"></div><p class="none"></p><div class="bot">' + set('target', 'Пунктов для победы', '') + set('timer', 'Время на ответ', '') + set('snd', 'Музыка играет', '') + '<div class="ks">' + btn('begin', 'Начать игру', 1) + '</div></div></div><div class="R join"><h1>Наведите камеру</h1>' + qr(guestUrl()) + '<div class="code">или введите код<b>' + P.room + '</b></div></div><div class="how"><span>За что дают пункты</span><p><b class="c2">2</b>точный год</p><p><b class="c1">1</b>верное место между своими картами</p><p><b class="c0">0</b>промах</p></div></div>');
      if (opt.snd === 'tv') music.prepare();
      var w = $('.who'), n = ps.length, bt = $('[data-a=begin]'); w.className = 'who' + (n > 9 ? ' many' : ''); html(w, ps.map(function (p) { return '<div class="' + (p.on ? '' : 'off') + '"><i class="' + (p.on ? 'on' : '') + '"></i><em>' + esc(p.name) + '</em></div>'; }).join(''));
      text($('.none'), n ? '' : 'Ждём игроков: они входят со своих телефонов'); text(bt, n ? 'Начать игру' : 'Ждём игроков…');
      text($('[data-set=target] b'), String(opt.target)); text($('[data-set=timer] b'), opt.timer ? opt.timer + ' с' : 'любое'); text($('[data-set=snd] b'), opt.snd === 'tv' ? 'телевизор' : sound.on ? 'телефон ✓' : 'телефон');
      return;
    }
    if (scr === 'final') return;
    if (scr === 'win') {
      var win = ps.filter(function (p) { return g.winners.indexOf(p.id) >= 0; }), cards = win.length === 1 ? C.tape(win[0], by) : [], N = ps.length, F = C.facts(g, by), cols = N <= 3 ? N : N === 4 ? 2 : N <= 6 ? 3 : 4, rows = Math.ceil(N / cols);
      if (put('win' + g.r + P.room, top('Сыграно песен: ' + g.n + (P.room ? ' · код ' + P.room : '')) + '<div class="row win r' + rows + (cols === 4 && rows < 3 ? ' c4' : '') + (cards.length > 14 ? ' lot' : '') + '"><h1>Победа: ' + esc(win.map(function (p) { return p.name; }).join(' и ')) + '!</h1>' + (cards.length && rows < 3 ? V.wall(cards) : '') +
        '<div class="fx" style="grid-template-columns:repeat(' + cols + ',minmax(0,1fr))">' + C.board(g).map(function (p, i) { var n = C.points(p), f = F[p.id]; return '<div class="fc' + (g.winners.indexOf(p.id) >= 0 ? ' w' : '') + '"><div class="nm"><i>' + (i + 1) + '</i><em>' + esc(p.name) + '</em><span>' + n + '</span></div><b>' + esc(f.t) + '</b><p>' + esc(f.v) + '</p>' + (f.n ? '<small>' + esc(f.n) + '</small>' : '') + '</div>'; }).join('') + '</div>' +
        '<div class="bot"><div class="ks">' + btn('newdeck', 'Другая колода') + btn('again', 'Ещё раз', 1) + '</div></div></div>')) shrink($('.win h1'), rows > 2 ? 96 : 124, 60);
      return;
    }
    /* песня и ответ — один экран: меняются только надписи, кассета остаётся на месте */
    if (put('play' + g.r, top('Песня ' + g.n) + '<div class="row play"><div class="L"><div class="hd"><h1></h1><div class="vu" aria-hidden="true"></div><span class="tm" hidden></span></div><div class="bay"><div class="bg"></div><div class="rays">' + RAYS + '</div><div class="cs"></div><div class="sc" hidden></div><div class="load" hidden></div></div><div class="ks"></div></div><div class="R"><div class="ls"></div><div class="re"></div></div></div>')) {
      tape = null; sc = null; played = 0; meter = HSMotion.vu($('.vu'));
    }
    $('.vu').hidden = scr !== 'song';
    html($('.re'), P.room ? '<div><span>Войти в игру</span><b>' + P.room + '</b></div>' + qr(guestUrl()) : '');   /* вход на экране всю игру: кто закрыл страницу, вернётся */
    if (!tape) { var sg = by[g.cur]; tape = HSCassette.make({ look: g.look, y: sg.year, a: sg.artist, t: sg.title, p: sg.title_plain }); if (tape) { $('.cs').appendChild(tape.el); if (scr === 'answer') tape.open(true); } else HSCassette.load().then(function () { if (scr === 'song' || scr === 'answer') render(); }, function () {}); }
    var done = scr === 'answer' && flipped, ks = $('.ks'), kk = scr + (g.winners.length ? 'w' : '');
    if (ks._k !== kk) { ks._k = kk; ks.innerHTML = btn('pause', '<i class="adf"></i><span>Пауза</span>') + (scr === 'song' ? btn('other', 'Другая песня') + btn('show', 'Показать ответ', 1) : btn('next', g.winners.length ? 'Кто победил?' : 'Следующая песня', 1)); if (dim.hidden) start(m); }
    var ls = $('.ls'); ls.className = 'ls' + (ps.length > 7 ? ' many' : '') + (ps.length > 9 ? ' xl' : '');
    if (scr === 'answer' && ph && !sc) { var sb = $('.sc'); sb.hidden = false; $('.bay').classList.add('low'); sc = HSShow.scale(sb, ps, by[g.cur].year, ph > 1); }
    if (sc && done) sc.light();
    /* список стоит по местам; после раскрытия строки переезжают на новые места */
    var won = function (p) { return p.res === 'gold' ? 2 : p.res === 'card' ? 1 : 0; }, late = scr === 'answer' && ph < 4, was = {}, lk = scr + ph;
    ps = ps.map(function (p, i) { return [p, i, C.points(p) - (late ? won(p) : 0)]; }).sort(function (a, b) { return b[2] - a[2] || a[1] - b[1]; }).map(function (x) { return x[0]; });
    if (scr === 'answer' && ph === 4 && ls._k === 'answer3') all('.p', ls).forEach(function (e) { was[e.getAttribute('data-p')] = e.offsetTop; }); var same = ls._k === lk; ls._k = lk;
    html(ls, ps.map(function (p, i) {
      var n = C.points(p), w = won(p); if (scr === 'answer' && ph < 3) n -= w;
      return '<div data-p="' + esc(p.id) + '" class="p ' + (done ? p.res || 'none' : scr === 'answer' && ph ? 'ask' : '') + (ph === 3 && w ? ' up' : '') + (p.on ? '' : ' off') + '">' + (scr === 'answer' && ph ? '' : '<i class="' + (p.ans != null ? 'on' : '') + '"></i>') + '<div class="n"><em>' + esc(p.name) + '</em>' + cells(Math.min(n, g.target), g.target, ph > 2 ? w : 0) + '</div>' + (ph === 2 && w ? '<div class="co c' + w + '" style="animation-delay:' + (i * 0.07).toFixed(2) + 's">+' + w + '</div>' : '') + (scr === 'answer' && ph ? '<s>' + (p.ans == null ? '—' : p.ans) + '</s>' : '') + '<span class="q">' + n + '</span></div>';
    }).join(''));
    if (!same) all('.p', ls).forEach(function (e) { var o = was[e.getAttribute('data-p')]; if (o == null || o === e.offsetTop) return; e.style.transform = 'translateY(' + (o - e.offsetTop) + 'px)'; void e.offsetWidth; e.classList.add('mv'); e.style.transform = ''; });
    var gold = done ? ps.filter(function (p) { return p.res === 'gold'; }) : [], ok = ps.filter(function (p) { return p.res === 'gold' || p.res === 'card'; }).length, h = $('.hd h1');
    var t = scr === 'song' ? (g.cd ? 'Открываем ответ' : 'Какой это год?') : !done ? (ph ? 'Кто был ближе?' : 'Это же…') : gold.length ? '+2 пункта, точно в год: ' + (gold.length > 3 ? gold.length + ' ' + C.plural(gold.length, 'игрок', 'игрока', 'игроков') : gold.map(function (p) { return p.name; }).join(', ')) : ok ? 'По пункту получают ' + ok + ' из ' + ps.length : 'Все мимо, пунктов нет';
    if (h.textContent !== t) { h.textContent = t; h.style.color = gold.length ? '#ffd34d' : ''; shrink(h, 78, 44); } $('.bay').classList.toggle('gold', !!gold.length);
    tick();
  }
  var adT = 0;   /* когда началась реклама */
  /* то, что меняется каждую секунду */
  function tick() {
    if (!P || (scr !== 'song' && scr !== 'answer') || !$('.bay')) return; var g = P.g, s = st(), now = Date.now(), tm = $('.tm'), b = $('.big'), n = g.cd ? Math.max(1, Math.ceil((g.cd - now) / 1000)) : null;
    var ms = g.end ? g.end - now : rest; tm.hidden = scr !== 'song' || !!g.cd; if (!tm.hidden) { text(tm, V.clock(g.timer ? (ms == null ? g.timer * 1000 : ms) : Math.floor(played) * 1000)); tm.classList.toggle('hurry', ms != null && ms < 6000); }
    if (n == null) { if (b) b.remove(); } else { if (!b) { b = document.createElement('div'); b.className = 'big'; $('.bay').appendChild(b); } if (b.textContent !== String(n)) { b.textContent = n; b.classList.remove('go'); void b.offsetWidth; b.classList.add('go'); } }
    $('.cs').classList.toggle('dim', n != null);
    var on = !paused && s.playing && s.prog; if (on && scr === 'song' && tickAt) played += Math.min(1, (now - tickAt) / 1000); tickAt = now; if (tape) tape.run(on && scr === 'song', lite); moving = on && scr === 'song'; if (moving) { roll(); if (mraf && Date.now() - frameAt > 400) { cancelAnimationFrame(mraf); rollStep(performance.now()); } } if (on) measure();
    if (!tape && now - askAt > 3000) { askAt = now; HSCassette.load().then(function () { if (!tape && (scr === 'song' || scr === 'answer')) render(); }, function () {}); }   /* кассета не загрузилась — пробуем ещё */
    /* реклама: кнопка «Пауза» заполняется светом, как «Пуск» на телефоне. Точной длины рекламы плееры не говорят,
       поэтому вначале быстро, потом медленнее; песня пошла — кнопка заполнена, вспышка и снова «Пауза» */
    var pb = $('[data-a=pause]'), ad = scr === 'song' && !paused && !!s.ad && !s.prog && !(failed && dim.hidden);
    if (ad) { if (!adT) adT = now; pb.classList.remove('full'); pb.classList.add('ad'); pb.firstChild.style.height = (6 + 88 * (1 - Math.exp((adT - now) / 7000))).toFixed(1) + '%'; }
    else if (adT) { adT = 0; if (s.prog && pb.classList.contains('ad')) { pb.firstChild.style.height = '100%'; pb.classList.add('full'); setTimeout(function () { if (!adT) { pb.classList.remove('ad', 'full'); pb.firstChild.style.height = '0'; } }, 900); } else { pb.classList.remove('ad', 'full'); pb.firstChild.style.height = '0'; } }
    text(pb.lastChild, ad ? 'Реклама' : paused || (failed && dim.hidden) ? (opt.snd === 'tv' && music.state.ended ? 'Ещё раз' : 'Играть') : 'Пауза');
    var l = $('.load'), t = scr !== 'song' || paused || s.prog || n != null ? '' : opt.snd === 'phone' && !sound.on ? 'Ждём телефон со звуком' : opt.snd === 'phone' && s.call ? 'Нажмите «Включить» на телефоне со звуком' : s.ad ? 'Сначала реклама, песня сейчас начнётся' : now - loadAt > 3000 && !failed ? 'Песня загружается…' : ''; l.hidden = !t; text(l, t);
  }
  /* лучи: обычный SVG вместо conic-gradient, его знают и старые телевизоры */
  var RAYS = (function () { var d = ''; for (var i = 0; i < 24; i++) { var a = i * Math.PI / 12, b = a + 0.123; d += 'M534 304L' + (534 + 900 * Math.cos(a)).toFixed(0) + ' ' + (304 + 900 * Math.sin(a)).toFixed(0) + 'L' + (534 + 900 * Math.cos(b)).toFixed(0) + ' ' + (304 + 900 * Math.sin(b)).toFixed(0) + 'z'; } return '<svg viewBox="0 0 1068 608" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><path d="' + d + '" fill="#ffd65a" fill-opacity=".42"/></svg>'; })();
  /* кассета и стрелка: пока песня играет, плёнка перематывается. Есть таймер — к его концу, нет — за полторы минуты */
  var meter = null, moving = false, played = 0, mraf = 0, mlast = 0, tickAt = 0, frameAt = 0, askAt = 0;   /* frameAt: если браузер приставки не даёт кадров, двигаем кассету по часам */
  function roll() { if (!mraf) { mlast = 0; mraf = requestAnimationFrame(rollStep); } }
  function rollStep(t) {
    mraf = 0; frameAt = Date.now(); if (!P || !tape || !meter || !$('.vu')) return;
    if (!mlast) mlast = t; var dt = (t - mlast) / 1000;
    if (lite && dt < 0.06) { mraf = requestAnimationFrame(rollStep); return; }   /* слабой приставке хватит 15 кадров */
    mlast = t; dt = Math.min(dt, 0.1);
    var g = P.g, left = g.end ? g.end - Date.now() : rest, pos = g.timer && left != null ? 1 - left / g.timer / 1000 : g.timer && g.cd ? 1 : played / 90;
    var v = tape.drive(dt, moving, Math.max(0, Math.min(1, pos)), lite), w = meter.step(dt, moving, t / 1000);
    if (moving || v || (w && scr === 'song')) mraf = requestAnimationFrame(rollStep);
  }
  /* слабая приставка: если кадров меньше 28 в секунду, убираем плавность и тени */
  var lite = false, measured = false;
  function measure() { if (measured) return; measured = true; var n = 0, t0 = 0; setTimeout(function () { requestAnimationFrame(function f(t) { if (!t0) t0 = t; n++; if (t - t0 < 2000) requestAnimationFrame(f); else if (document.visibilityState === 'visible' && n / (t - t0) * 1000 < 28) { lite = true; stage.classList.add('lite'); tick(); } }); }, 1500); }

  /* браузер приставки держит страницу открытой неделями: на экране выбора колоды проверяем, не вышла ли новая версия */
  function fresh() {
    if (scr !== 'decks' || !window.fetch) return;
    fetch(location.pathname + '?x=' + Date.now(), { cache: 'no-store' }).then(function (r) { return r.ok ? r.text() : ''; }).then(function (h) {
      var v = (h.match(/party-tv\.js\?v=(\d+)/) || [])[1], k = 'hs-tv-v'; if (!v || '?v=' + v === VER || scr !== 'decks') return;
      try { if (sessionStorage.getItem(k) === v) return; sessionStorage.setItem(k, v); } catch (e) { return; }
      location.replace(location.pathname + '?v=' + v);
    }).catch(function () {});
  }
  setInterval(fresh, 600000); window.addEventListener('pageshow', fresh); document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'visible') fresh(); });

  /* ---------- старт ---------- */
  N.wake(); HSCassette.load().catch(function () {});
  var skip = null, born = Date.now();
  if (!/[?&]nointro=1/.test(location.search)) skip = window.HSIntroTv(stage, function () { skip = null; });   /* при каждом открытии; любая кнопка пропускает */
  fetch('../data/decks.json', { cache: 'no-cache' }).then(function (r) { return r.json(); }).then(function (d) { decks = d.decks.filter(function (x) { return x.ready; }); if (!deckOf(opt.deck)) opt.deck = null; render(); }).catch(function () { note('Не удалось загрузить колоды. Проверьте интернет и обновите страницу.'); });
})();
