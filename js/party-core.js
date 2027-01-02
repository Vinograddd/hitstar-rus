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
  /* пункты: точный год — 2, верное место — 1. Первая карта раздаётся всем и пунктов не даёт */
  function points(p) { return Math.max(0, p.cards.reduce(function (s, c) { return s + (c.g ? 2 : 1); }, -1)); }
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
    /* вернулся с другого браузера: то же имя, а прежний игрок не на связи — это он, пункты остаются */
    var back = cleanName(name).toLowerCase(); p = back && g.phase !== 'lobby' ? g.players.filter(function (x) { return !x.on && x.name.toLowerCase() === back; })[0] : null;
    if (p) { g.winners = g.winners.map(function (w) { return w === p.id ? id : w; }); p.id = id; p.on = true; return p; }
    if (g.players.length >= MAX_PLAYERS) return null;
    p = { id: id, name: uniqueName(g, name, id), cards: [], ans: null, res: null, on: true, seen: 0, hit: 0, log: [] };
    if (g.phase === 'song' || g.phase === 'answer') {   /* пришёл позже: получает столько пунктов, сколько у отстающего */
      var low = g.players.length ? Math.min.apply(null, g.players.map(points)) : 0;
      deal(g, p, 1 + Math.max(0, Math.min(low, g.target - 1)));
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
    g.players.forEach(function (p) { p.cards = []; p.ans = null; p.res = null; p.seen = p.hit = 0; p.log = []; deal(g, p, 1); });
    g.phase = 'ready';
    return next(g);
  }
  /* следующая песня; если песни кончились — игра закончена */
  /* для игры на экранах берём песни с записью RUTUBE: там нет рекламы. Песни только с YouTube остаются бумажным картам */
  function quiet(songs) { var q = songs.filter(function (s) { return (s.sources || []).some(function (x) { return x.type === 'rutube'; }); }); return q.length >= 30 ? q : songs; }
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
    p.ord = g.players.filter(function (x) { return x.ans != null; }).length + 1;   /* каким по счёту ответил */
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
      (p.log = p.log || []).push([g.cur, p.ans, p.res, p.ans == null ? 0 : p.ord || 0]);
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
  /* Итоги: про каждого игрока один интересный факт из его ответов.
     p.log — ответы по порядку: [код песни, год или null, что получил, каким по счёту ответил]. */
  var NUM = function (n) { return String(n).replace('.', ','); };
  function yrs(n) { return NUM(n) + ' ' + (n % 1 ? 'года' : plural(n, 'год', 'года', 'лет')); }
  function times(n) { return n + ' ' + plural(n, 'раз', 'раза', 'раз'); }
  function facts(g, by) {
    var all = [], out = {}, kinds = {};
    var P = g.players.map(function (p) {
      var L = (p.log || []).filter(function (x) { return x[1] != null && by[x[0]]; }).map(function (x) { var s = by[x[0]]; return { y: s.year, a: x[1], d: x[1] - s.year, e: Math.abs(x[1] - s.year), s: '«' + s.title + '»', r: x[2], o: x[3] }; });
      return { id: p.id, L: L, avg: L.length ? Math.round(L.reduce(function (n, x) { return n + x.e; }, 0) / L.length * 10) / 10 : null };
    });
    var avgs = P.filter(function (p) { return p.L.length >= 2 && p.L.length * 2 >= g.n; }), low = avgs.length > 1 ? Math.min.apply(null, avgs.map(function (p) { return p.avg; })) : null;
    var hits = []; P.forEach(function (p) { p.L.forEach(function (x) { if (x.r !== 'miss') hits.push(x.y); }); }); var oldest = Math.min.apply(null, hits), newest = Math.max.apply(null, hits);
    P.forEach(function (p) {
      var L = p.L, n = L.length, by2 = function (f) { return L.slice().sort(f)[0]; }; function add(k, score, t, v) { all.push({ id: p.id, k: k, s: score, t: t, v: v }); }
      var hit = L.filter(function (x) { return x.r === 'gold' || x.r === 'card'; }), gold = L.filter(function (x) { return x.r === 'gold'; }), miss = L.filter(function (x) { return x.r === 'miss'; });
      if (!n) { add('base', 0, 'Тихий слушатель', 'В этот раз без ответов'); return; }
      if (gold.length > 1) add('gold', 70 + gold.length * 8, 'Снайпер', 'Точно в год ' + times(gold.length)); else if (gold.length) add('gold', 72, 'В яблочко', gold[0].s + ': точно ' + gold[0].y);
      if (p.avg === low && avgs.indexOf(p) >= 0) add('avg', 84, 'Самый точный слух', 'Ошибка в среднем ' + yrs(p.avg));
      var run = 0, best = 0; (g.players.filter(function (x) { return x.id === p.id; })[0].log || []).forEach(function (x) { run = x[2] === 'gold' || x[2] === 'card' ? run + 1 : 0; best = Math.max(best, run); });
      if (best >= 3) add('run', 52 + best * 6, 'Серия побед', best + ' ' + plural(best, 'песня', 'песни', 'песен') + ' подряд без промаха');
      var mean = Math.round(L.reduce(function (s, x) { return s + x.d; }, 0) / n), early = L.filter(function (x) { return x.d < 0; }).length, late = L.filter(function (x) { return x.d > 0; }).length;
      if (n >= 3 && mean <= -4 && early / n >= 0.65) add('past', 60 + Math.min(20, -mean), 'Душой в прошлом', 'Песни кажутся старше на ' + yrs(-mean));
      if (n >= 3 && mean >= 4 && late / n >= 0.65) add('future', 60 + Math.min(20, mean), 'Гость из будущего', 'Песни кажутся новее на ' + yrs(mean));
      var far = by2(function (a, b) { return b.e - a.e; }); if (far.r === 'miss' && far.e >= 12) add('far', 56 + Math.min(26, far.e / 2), 'Самый смелый ответ', far.s + ': ' + far.a + ' вместо ' + far.y);
      var luck = hit.filter(function (x) { return x.e >= 10; }).sort(function (a, b) { return b.e - a.e; })[0]; if (luck) add('luck', 54 + Math.min(22, luck.e / 2), 'Везение', luck.s + ': ошибка ' + yrs(luck.e) + ', а пункт есть');
      var near = miss.slice().sort(function (a, b) { return a.e - b.e; })[0]; if (near && near.e <= 4) add('near', 62 - near.e, 'Чуть-чуть не хватило', near.s + ': мимо на ' + yrs(near.e));
      var D = {}; L.forEach(function (x) { var d = Math.floor(x.y / 10) * 10; (D[d] = D[d] || [0, 0])[0]++; if (x.r !== 'miss') D[d][1]++; });
      Object.keys(D).forEach(function (d) { if (D[d][0] >= 2 && D[d][0] === D[d][1]) add('dec' + d, 50 + D[d][0] * 9, 'Знаток ' + (d < 2000 ? String(d).slice(2) : d) + '-х', 'Песни ' + (d < 2000 ? String(d).slice(2) : d) + '-х: ' + D[d][0] + ' из ' + D[d][0]); });
      if (g.players.length > 1) {
        var first = L.filter(function (x) { return x.o === 1; }).length, last = L.filter(function (x) { return x.o === g.players.length; }).length;
        if (first >= 2 && first * 5 >= n * 2) add('fast', 50 + first * 5, 'Молния', 'Самый быстрый ответ ' + times(first));
        if (last >= 2 && last * 5 >= n * 2) add('slow', 46 + last * 4, 'Без спешки', 'Ответ последним ' + times(last));
      }
      hit.forEach(function (x) { if (x.y === oldest) add('old', 42, 'Хранитель старины', 'Самая старая карта игры: ' + x.y + ', ' + x.s); if (x.y === newest && newest > oldest) add('new', 41, 'На свежей волне', 'Самая новая карта игры: ' + x.y + ', ' + x.s); });
      var top = by2(function (a, b) { return a.e - b.e; }); if (top.e > 0 && top.e <= 5) add('base', 20 - top.e, 'Лучший ответ', top.s + ': ошибка всего ' + yrs(top.e));
      add('base', 1, hit.length * 2 >= n ? 'Крепкий слух' : 'Ещё всё впереди', hit.length ? 'Угадано песен: ' + hit.length : 'В следующий раз точно повезёт');
      p.num = 'Угадано ' + hit.length + ' из ' + n + ', средняя ошибка ' + yrs(p.avg >= 10 ? Math.round(p.avg) : p.avg);
    });
    /* у каждого свой факт: сначала самые яркие */
    all.sort(function (a, b) { return b.s - a.s; }).forEach(function (f) { if (out[f.id] || (f.k !== 'base' && kinds[f.k])) return; kinds[f.k] = 1; out[f.id] = { t: f.t, v: f.v, n: P.filter(function (p) { return p.id === f.id; })[0].num || '' }; });
    return out;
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
    var open = g.phase === 'answer', F = g.phase === 'win' ? facts(g, by) : {}, s = open ? by[g.cur] : null;
    return {
      phase: g.phase, n: g.n, r: g.r, target: g.target, timer: g.timer || 0, left: g.end ? Math.max(0, g.end - Date.now()) : null, cd: g.phase === 'song' && g.cd ? Math.max(0, g.cd - Date.now()) : null,   /* cd — отсчёт перед ответом */
      deck: g.deckName, look: g.look, range: g.range,
      me: { name: me.name, pts: points(me), seen: me.seen || 0, hit: me.hit || 0, ans: me.ans, res: me.res, cards: tape(me, by), win: g.winners.indexOf(id) >= 0 },
      song: s ? { c: g.cur, y: s.year, a: s.artist, t: s.title, p: s.title_plain ? 1 : 0 } : null,
      players: (g.phase === 'lobby' ? g.players : board(g)).map(function (p) {
        return { name: p.name, pts: points(p), done: p.ans != null, on: p.on, me: p.id === id, res: open ? p.res : null, ans: open ? p.ans : null, win: g.winners.indexOf(p.id) >= 0, f: F[p.id] };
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
  /* за что дали пункты или почему их нет. years — годы карт игрока без новой */
  function why(years, a, y, res) {
    if (a == null) return 'Ответа не было, а песня ' + y + ' года';
    if (res === 'gold') return 'Точно в год: ' + y;
    var lo = null, hi = null;
    years.forEach(function (c) { if (c <= y && (lo === null || c > lo)) lo = c; if (c >= y && (hi === null || c < hi)) hi = c; });
    var in_ = (lo === null || a >= lo) && (hi === null || a <= hi), where = lo === hi ? 'рядом с\u00a0' + lo : lo === null ? 'раньше\u00a0' + hi : hi === null ? 'позже\u00a0' + lo : 'между\u00a0' + lo + '\u00a0и\u00a0' + hi;
    if (res === 'card') return in_ ? 'Не точно, но место верное: ' + where : 'Ошибка всего на один год';
    return 'Верное место было ' + where;
  }
  function pts(n) { return n + ' ' + plural(n, 'пункт', 'пункта', 'пунктов'); }
  function plural(n, one, few, many) {
    var a = n % 10, b = n % 100;
    return a === 1 && b !== 11 ? one : a >= 2 && a <= 4 && (b < 12 || b > 14) ? few : many;
  }
  return { TARGETS: TARGETS, TIMERS: TIMERS, facts: facts, MAX_PLAYERS: MAX_PLAYERS, NAME_MAX: NAME_MAX, create: create, join: join, quiet: quiet, leave: leave, find: find, start: start, next: next, skip: skip,
    answer: answer, waiting: waiting, judge: judge, reveal: reveal, advance: advance, board: board, points: points, tape: tape,
    viewFor: viewFor, place: place, why: why, pts: pts, plural: plural, cleanName: cleanName };
});
