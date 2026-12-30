/* Игра на телефонах: правила. Чистая логика без экрана и сети — её же проверяет _tools/party-test.js.
   Всё состояние живёт у ведущего: сервер только передаёт сообщения. */
(function (root, make) {
  if (typeof module === 'object' && module.exports) module.exports = make(); else root.HSParty = make();
})(typeof self !== 'undefined' ? self : this, function () {
  'use strict';
  var TARGETS = [5, 10, 15, 20], TIMERS = [0, 30, 60], MAX_PLAYERS = 12, NAME_MAX = 14;

  function shuffle(a, rnd) {
    a = a.slice();
    for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(rnd() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; }
    return a;
  }
  /* songs: [{code, year, artist, title}] */
  function create(o) {
    return { v: 1, deck: o.deck, deckName: o.deckName || '', look: o.look || 'classic', target: o.target, timer: o.timer || 0, end: null, phase: 'lobby',
      n: 0, cur: null, queue: [], used: o.used || [], range: range(o.songs), players: [], winners: [] };
  }
  function range(songs) {
    var y = songs.map(function (s) { return s.year; }), a = Math.min.apply(null, y), b = Math.max.apply(null, y);
    return [a, b];
  }
  function points(p) { return p.cards.reduce(function (s, c) { return s + (c.g ? 2 : 1); }, 0); }
  function find(g, id) { for (var i = 0; i < g.players.length; i++) if (g.players[i].id === id) return g.players[i]; return null; }
  function cleanName(name) {
    return String(name == null ? '' : name).replace(/[\u0000-\u001f\u007f\u200b-\u200f\u202a-\u202e\u2066-\u2069]/g, '').replace(/\s+/g, ' ').trim().slice(0, NAME_MAX).trim();
  }
  function uniqueName(g, name, id) {
    name = cleanName(name) || 'Игрок';
    var busy = g.players.filter(function (p) { return p.id !== id; }).map(function (p) { return p.name.toLowerCase(); });
    if (busy.indexOf(name.toLowerCase()) < 0) return name;
    for (var i = 2; ; i++) { var t = name.slice(0, NAME_MAX - 3).trim() + ' ' + i; if (busy.indexOf(t.toLowerCase()) < 0) return t; }
  }
  /* null — мест нет */
  function join(g, id, name) {
    var p = find(g, id);
    if (p) { p.on = true; if (name && cleanName(name)) p.name = uniqueName(g, name, id); return p; }
    if (g.players.length >= MAX_PLAYERS) return null;
    p = { id: id, name: uniqueName(g, name, id), cards: [], ans: null, res: null, on: true, seen: 0, hit: 0, gold: 0, err: 0, tries: 0 };
    if (g.phase === 'song' || g.phase === 'answer') {   /* пришёл позже: получает столько карт, сколько у отстающего */
      var low = g.players.length ? Math.min.apply(null, g.players.map(points)) : 1;
      deal(g, p, Math.max(1, Math.min(low, g.target - 1)));
    }
    g.players.push(p);
    return p;
  }
  function deal(g, p, n) { while (n-- > 0 && g.queue.length) p.cards.push({ c: g.queue.pop() }); }
  function leave(g, id) { g.players = g.players.filter(function (p) { return p.id !== id; }); }

  function start(g, songs, rnd) {
    rnd = rnd || Math.random;
    var need = g.players.length + g.target * 2;
    var codes = songs.map(function (s) { return s.code; });
    var fresh = codes.filter(function (c) { return g.used.indexOf(c) < 0; });
    if (fresh.length < need) { g.used = []; fresh = codes; }   /* колода почти сыграна — берём её заново */
    g.queue = shuffle(fresh, rnd); g.n = 0; g.cur = null; g.winners = [];
    g.players.forEach(function (p) { p.cards = []; p.ans = null; p.res = null; p.seen = p.hit = p.gold = p.err = p.tries = 0; deal(g, p, 1); });
    g.phase = 'ready';
    return next(g);
  }
  /* следующая песня; если песни кончились — игра закончена */
  function next(g) {
    if (!g.queue.length) { finish(g); return null; }
    g.cur = g.queue.pop(); g.used.push(g.cur); g.n++; g.r = (g.r || 0) + 1; g.end = g.cd = null; g.phase = 'song';
    g.players.forEach(function (p) { p.ans = null; p.res = null; });
    return g.cur;
  }
  /* пропустить песню, которая не играет: в счёт не идёт */
  function skip(g) { if (g.phase !== 'song') return null; g.n--; return next(g); }
  /* r — номер захода: после замены песни старые ответы не годятся */
  function answer(g, id, year, r) {
    var p = find(g, id); year = Math.round(Number(year));
    if (!p || p.ans != null || g.phase !== 'song' || !isFinite(year) || (r != null && r !== g.r)) return false;
    p.ans = Math.max(g.range[0], Math.min(g.range[1], year));
    return true;
  }
  function waiting(g) { return g.players.filter(function (p) { return p.on && p.ans == null; }); }

  /* years — годы карт игрока */
  function judge(years, a, y) {
    if (a == null) return 'none';
    if (a === y) return 'gold';
    var lo = -Infinity, hi = Infinity;
    years.forEach(function (c) { if (c <= y && c > lo) lo = c; if (c >= y && c < hi) hi = c; });
    if (a >= lo && a <= hi) return 'card';
    return Math.abs(a - y) <= 1 ? 'card' : 'miss';
  }
  /* by: код → песня */
  function reveal(g, by) {
    if (g.phase !== 'song') return;
    var y = by[g.cur].year;
    g.players.forEach(function (p) {
      p.res = judge(p.cards.map(function (c) { return by[c.c].year; }), p.ans, y);
      p.seen = (p.seen || 0) + 1; if (p.res === 'gold' || p.res === 'card') p.hit = (p.hit || 0) + 1;   /* статистика: сколько песен было и сколько угадано */
      if (p.ans != null) { p.tries = (p.tries || 0) + 1; p.err = (p.err || 0) + Math.abs(p.ans - y); } if (p.res === 'gold') p.gold = (p.gold || 0) + 1;
      if (p.res === 'gold') p.cards.push({ c: g.cur, g: 1 }); else if (p.res === 'card') p.cards.push({ c: g.cur });
    });
    g.phase = 'answer'; g.cd = null;
    if (g.players.some(function (p) { return points(p) >= g.target; })) pickWinners(g);
  }
  function pickWinners(g) {
    var top = Math.max.apply(null, g.players.map(points));
    g.winners = g.players.filter(function (p) { return points(p) === top; }).map(function (p) { return p.id; });
  }
  function finish(g) { pickWinners(g); g.phase = 'win'; }
  /* «Дальше» после ответа: победа или новая песня */
  function advance(g) {
    if (g.phase !== 'answer') return null;
    if (g.winners.length) { g.phase = 'win'; return null; }
    return next(g);
  }
  /* итоги в конце: кто чаще попадал точно в год и кто в среднем ошибался меньше */
  function awards(g) {
    var o = [], top = Math.max.apply(null, g.players.map(function (p) { return p.gold || 0; }).concat(0));
    function names(l) { return l.map(function (p) { return p.name; }).join(', '); }
    if (top > 0) o.push({ t: 'Чаще всех точно в год', w: names(g.players.filter(function (p) { return p.gold === top; })), v: top + ' ' + plural(top, 'раз', 'раза', 'раз') });
    var l = g.players.filter(function (p) { return p.tries >= 2 && p.tries * 2 >= g.n; }), avg = function (p) { return Math.round(p.err / p.tries * 10) / 10; };
    if (l.length > 1) { var low = Math.min.apply(null, l.map(avg)); o.push({ t: 'Самая маленькая ошибка', w: names(l.filter(function (p) { return avg(p) === low; })), v: 'в среднем ' + String(low).replace('.', ',') + ' ' + (low % 1 ? 'года' : plural(low, 'год', 'года', 'лет')) }); }
    return o;
  }
  function board(g) {
    return g.players.map(function (p, i) { return [p, i]; }).sort(function (a, b) { return points(b[0]) - points(a[0]) || a[1] - b[1]; }).map(function (x) { return x[0]; });
  }
  function tape(p, by) {
    return p.cards.map(function (c) { var s = by[c.c]; return { c: c.c, y: s.year, a: s.artist, t: s.title, g: c.g ? 1 : 0 }; })
      .sort(function (a, b) { return a.y - b.y; });
  }
  /* что видит гость. Год и название песни уходят на телефоны только после ответа. */
  function viewFor(g, id, by) {
    var me = find(g, id); if (!me) return { phase: 'out' };
    var open = g.phase === 'answer', s = open ? by[g.cur] : null;
    return {
      phase: g.phase, n: g.n, r: g.r, target: g.target, timer: g.timer || 0, left: g.end ? Math.max(0, g.end - Date.now()) : null, cd: g.phase === 'song' && g.cd ? Math.max(0, g.cd - Date.now()) : null,   /* cd — отсчёт перед ответом */
      awards: g.phase === 'win' ? awards(g) : null, deck: g.deckName, look: g.look, range: g.range,
      me: { name: me.name, pts: points(me), seen: me.seen || 0, hit: me.hit || 0, ans: me.ans, res: me.res, cards: tape(me, by), win: g.winners.indexOf(id) >= 0 },
      song: s ? { c: g.cur, y: s.year, a: s.artist, t: s.title, p: s.title_plain ? 1 : 0 } : null,
      players: (g.phase === 'lobby' ? g.players : board(g)).map(function (p) {
        return { name: p.name, pts: points(p), done: p.ans != null, on: p.on, me: p.id === id, res: open ? p.res : null, ans: open ? p.ans : null, win: g.winners.indexOf(p.id) >= 0 };
      })
    };
  }
  /* подпись под шкалой: куда попадает стрелка */
  function place(years, a) {
    if (years.indexOf(a) >= 0) return 'Рядом с твоей картой ' + a;
    var lo = null, hi = null;
    years.forEach(function (c) { if (c < a && (lo === null || c > lo)) lo = c; if (c > a && (hi === null || c < hi)) hi = c; });
    if (lo === null && hi === null) return '';
    if (lo === null) return 'Раньше твоей карты ' + hi;
    if (hi === null) return 'Позже твоей карты ' + lo;
    return 'Между твоими картами ' + lo + ' и ' + hi;
  }
  function plural(n, one, few, many) {
    var a = n % 10, b = n % 100;
    return a === 1 && b !== 11 ? one : a >= 2 && a <= 4 && (b < 12 || b > 14) ? few : many;
  }
  return { TARGETS: TARGETS, TIMERS: TIMERS, awards: awards, MAX_PLAYERS: MAX_PLAYERS, NAME_MAX: NAME_MAX, create: create, join: join, leave: leave, find: find, start: start, next: next, skip: skip,
    answer: answer, waiting: waiting, judge: judge, reveal: reveal, advance: advance, board: board, points: points, tape: tape,
    viewFor: viewFor, place: place, plural: plural, cleanName: cleanName };
});
