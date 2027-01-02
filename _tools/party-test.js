/* Проверка правил игры на телефонах: node _tools/party-test.js */
const C = require('../js/party-core.js'), fs = require('fs'), path = require('path'), A = require('assert');
A.equal(C.judge([1993, 2001], 1998, 1999), 'card'); A.equal(C.judge([1993, 2001], 1999, 1999), 'gold');
A.equal(C.judge([1998, 2003], 1997, 1999), 'miss'); A.equal(C.judge([1998], 1997, 1998), 'card');   // ошибка на год прощается
A.equal(C.judge([1990], 1970, 1980), 'card'); A.equal(C.judge([1990], 2000, 1980), 'miss'); A.equal(C.judge([], 1950, 2000), 'card');
A.equal(C.judge([1999, 1999], 1999, 1999), 'gold'); A.equal(C.judge([1999], 2005, 1999), 'miss'); A.equal(C.judge([1990], null, 1980), 'none');
A.equal(C.place([1993, 2001], 1998), 'Между твоими картами 1993 и 2001'); A.equal(C.place([1993], 1980), 'Раньше твоей карты 1993'); A.equal(C.place([1993], 1993), 'Рядом с твоей картой 1993');
A.equal(C.plural(1, 'к', 'ы', 'т') + C.plural(3, 'к', 'ы', 'т') + C.plural(11, 'к', 'ы', 'т') + C.plural(22, 'к', 'ы', 'т'), 'кыты');
let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const gauss = () => { let s = 0; for (let i = 0; i < 12; i++) s += rnd(); return s - 6; };
const dir = path.join(__dirname, '../data'); let games = 0;
for (const f of fs.readdirSync(dir).filter((x) => /^songs/.test(x))) {
  const songs = JSON.parse(fs.readFileSync(path.join(dir, f))).songs, by = {}; songs.forEach((s) => { by[s.code] = s; });
  A.equal(Object.keys(by).length, songs.length);
  let used = [];
  for (const target of C.TARGETS) for (const np of [1, 2, 6, 12]) for (let k = 0; k < 12; k++) {
    const g = C.create({ deck: f, target, songs, used });
    for (let i = 0; i < np; i++) A.ok(C.join(g, 'p' + i, i % 2 ? 'Маша' : 'Игорь'));
    A.equal(new Set(g.players.map((p) => p.name.toLowerCase())).size, np);
    if (np === 12) A.equal(C.join(g, 'zz', 'x'), null);
    C.start(g, songs, rnd); let guard = 0; const seen = new Set();
    while (g.phase !== 'win') {
      A.ok(++guard < 400);
      A.ok(!seen.has(g.cur)); seen.add(g.cur);
      g.players.forEach((p) => { A.ok(!p.cards.some((c) => c.c === g.cur)); });
const v = C.viewFor(g, 'p0', by); A.ok(v.song === null && !v.me.cards.some((c) => c.c === g.cur) && !JSON.stringify(v).includes(g.cur), 'ответ не должен уходить на телефон');
      if (k === 3 && guard === 2) { C.skip(g); seen.add(g.cur); }
      if (k === 4 && guard === 3 && np < 12) { const p = C.join(g, 'late', 'Маша'); A.ok(p.cards.length >= 1); }
      g.players.forEach((p) => { if (rnd() > 0.05) C.answer(g, p.id, by[g.cur].year + gauss() * 5, g.r); });
      A.equal(C.answer(g, 'p0', 1999, g.r + 1), false);
      g.cd = Date.now() + 3000; A.ok(C.viewFor(g, 'p0', by).cd > 0);   /* отсчёт уходит гостям и гаснет вместе с ответом */
      C.reveal(g, by); A.equal(g.phase, 'answer'); A.equal(g.cd, null); A.equal(C.viewFor(g, 'p0', by).cd, null); C.reveal(g, by);
      g.players.forEach((p) => { A.ok(p.hit <= p.seen && p.seen <= g.n); if (p.id !== 'late') A.equal(p.cards.length, 1 + p.hit); });
      C.advance(g);
    }
    A.ok(g.winners.length >= 1); const top = Math.max(...g.players.map(C.points)); g.winners.forEach((w) => A.equal(C.points(C.find(g, w)), top));
    A.ok(top >= target || !g.queue.length); games++; used = g.used;
    A.ok(JSON.stringify(C.viewFor(g, 'p0', by)).length < 20000);
    { const F = C.facts(g, by), t = g.players.map((p) => F[p.id]); A.ok(t.every((f) => f && f.t && f.v && f.v.length < 110 && !/NaN|undefined|null/.test(f.t + f.v)), JSON.stringify(t)); const own = t.map((f) => f.t).filter((x) => !/^Крепкий|впереди|слушатель|Лучший/.test(x)); A.equal(new Set(own).size, own.length, 'факты не должны повторяться'); (globalThis.T = globalThis.T || {}); t.forEach((f) => { T[f.t] = f.v; }); }
  }
}
{ /* на экранах — только песни с RUTUBE; колода без них остаётся целой */
  for (const f of fs.readdirSync(dir).filter((x) => /^songs/.test(x))) { const all = JSON.parse(fs.readFileSync(path.join(dir, f))).songs, q = C.quiet(all); A.ok(q.length >= 30 && q.every((s) => s.sources.some((x) => x.type === 'rutube'))); }
  const few = [{ code: '1', sources: [{ type: 'youtube' }] }]; A.equal(C.quiet(few), few);
}
{ /* закрыл страницу и вошёл с другого браузера под тем же именем: пункты на месте; имя игрока на связи занять нельзя */
  const songs = JSON.parse(fs.readFileSync(path.join(dir, 'songs-4.json'))).songs, by = {}; songs.forEach((s) => { by[s.code] = s; });
  const g = C.create({ deck: 'x', target: 5, songs, used: [] }); C.join(g, 'a', 'Маша'); C.join(g, 'b', 'Олег'); C.start(g, songs, rnd);
  C.answer(g, 'a', by[g.cur].year, g.r); C.reveal(g, by); A.equal(C.points(C.find(g, 'a')), 2);
  C.join(g, 'c', 'маша'); A.equal(g.players.length, 3); A.notEqual(C.find(g, 'c').name.toLowerCase(), 'маша');
  C.find(g, 'a').on = false; const p = C.join(g, 'new', ' МАША '); A.equal(g.players.length, 3); A.equal(p.name, 'Маша'); A.equal(C.points(p), 2); A.equal(C.find(g, 'a'), null); A.ok(p.on);
}
console.log('Правила: всё верно, сыграно партий: ' + games);

if (process.argv[2] === 'facts') /* пункты: первая карта не считается, точный год — 2, верное место — 1; причина совпадает с решением */
A.equal(C.points({ cards: [{ c: 'a' }] }), 0); A.equal(C.points({ cards: [{ c: 'a' }, { c: 'b', g: 1 }, { c: 'd' }] }), 3); A.equal(C.points({ cards: [] }), 0);
[[[1984, 2003], 1990, 1995, 'Не точно, но место верное: между 1984 и 2003'], [[1984], 1990, 1970, 'Верное место было раньше 1984'], [[1984], 1985, 1984, 'Ошибка всего на один год'], [[1984], 1990, 1990, 'Точно в год: 1990'], [[1984], 1960, 1999, 'Верное место было позже 1984'], [[1984], null, 1999, 'Ответа не было, а песня 1999 года']].forEach(function (t) { A.equal(C.why(t[0], t[1], t[2], C.judge(t[0], t[1], t[2])).replace(/\u00a0/g, ' '), t[3]); });
console.log(globalThis.T);
