'use strict';
/* Hitstar RUS — сервер-посредник для игры на телефонах.
   Он ничего не знает о правилах: только держит комнаты и передаёт сообщения между ведущим и гостями.
   Вся игра хранится на телефоне ведущего, поэтому перезапуск сервера игру не теряет:
   ведущий и гости подключаются снова к той же комнате.
   Третья роль — «звук»: телефон, который играет музыку вместо телевизора. Он не занимает место игрока
   и входит только по секретному слову из QR-кода (sk), ведь ему ведущий сообщает, какая песня звучит.
   Запуск: npm install && npm start. Порт берётся из PORT. */
const http = require('http');
const { WebSocketServer } = require('ws');

const PORT = process.env.PORT || 8787;
const ORIGINS = (process.env.ORIGINS || 'https://vinograddd.github.io').split(',').map((s) => s.trim()).filter(Boolean);
const MAX_ROOMS = 300, MAX_GUESTS = 12, MAX_BYTES = 32 * 1024, MAX_CONN = 2000;
const RATE = 25;                         // сообщений в секунду с одного телефона
const HOST_GONE_MS = 60 * 60 * 1000;     // комната без ведущего живёт час
const rooms = new Map();                 // код → { key, host, guests: Map(id → ws), sk, sound, since }

const local = (o) => /^http:\/\/(localhost|127\.0\.0\.1)(:\d+)?$/.test(o);
const allowed = (o) => !!o && (ORIGINS.includes(o) || (process.env.LOCAL === '1' && local(o)));
const str = (v, re) => typeof v === 'string' && re.test(v);
const KEY = /^[A-Za-z0-9_-]{16,64}$/, SK = /^[A-Za-z0-9]{8,32}$/, CODE = /^\d{4}$/;

const server = http.createServer((req, res) => {
  const o = req.headers.origin;
  if (allowed(o)) { res.setHeader('Access-Control-Allow-Origin', o); res.setHeader('Vary', 'Origin'); }
  if (req.url === '/health' || req.url === '/') { res.writeHead(200, { 'Content-Type': 'text/plain; charset=utf-8', 'Cache-Control': 'no-store' }); res.end('ok 2'); return; }
  res.writeHead(404); res.end();
});
const wss = new WebSocketServer({
  server, maxPayload: MAX_BYTES,
  verifyClient: (i, cb) => (wss.clients.size >= MAX_CONN ? cb(false, 503) : cb(allowed(i.origin), 403)),
});

const send = (ws, m) => { if (ws && ws.readyState === 1) ws.send(typeof m === 'string' ? m : JSON.stringify(m)); };
const drop = (ws, why) => { if (ws) { ws.role = null; send(ws, { t: 'bye', why }); ws.close(4000, why); } };

function freeCode() {
  for (let i = 0; i < 200; i++) { const c = String(1000 + Math.floor(Math.random() * 9000)); if (!rooms.has(c)) return c; }
  return null;
}
function closeRoom(code, why) {
  const r = rooms.get(code); if (!r) return;
  rooms.delete(code);
  for (const g of r.guests.values()) drop(g, why);
  drop(r.sound, why);
  if (r.host) { r.host.role = null; }
}

function onHost(ws, m) {
  if (!str(m.key, KEY)) return drop(ws, 'bad');
  let code = str(m.room, CODE) ? m.room : null, r = code && rooms.get(code);
  if (r && r.key !== m.key) { r = null; code = null; }       // код уже занят другой игрой — выдаём новый
  if (!r) {
    if (rooms.size >= MAX_ROOMS) return drop(ws, 'busy');
    code = code || freeCode(); if (!code) return drop(ws, 'busy');
    r = { key: m.key, host: null, guests: new Map(), sk: null, sound: null, since: Date.now() };
    rooms.set(code, r);
  }
  if (r.host && r.host !== ws) drop(r.host, 'other');         // ведущий открыл игру в другой вкладке
  r.host = ws; ws.role = 'host'; ws.room = code;
  const sk = str(m.sk, SK) ? m.sk : null; if (r.sound && r.sk !== sk) { drop(r.sound, 'end'); r.sound = null; } r.sk = sk;
  send(ws, { t: 'hosted', room: code, on: [...r.guests.keys()], snd: !!r.sound });
  send(r.sound, { t: 'host', on: true });
  for (const g of r.guests.values()) send(g, { t: 'host', on: true });
}
function onJoin(ws, m) {
  if (!str(m.room, CODE) || !str(m.id, KEY)) return drop(ws, 'bad');
  const r = rooms.get(m.room);
  if (!r) return send(ws, { t: 'noroom' });                   // сервер мог только что проснуться: гость попробует ещё раз
  const old = r.guests.get(m.id);
  if (!old && r.guests.size >= MAX_GUESTS) return send(ws, { t: 'full' });
  if (old && old !== ws) drop(old, 'other');
  r.guests.set(m.id, ws); ws.role = 'guest'; ws.room = m.room; ws.gid = m.id;
  send(ws, { t: 'joined', host: !!r.host });
  send(r.host, { t: 'join', id: m.id, name: typeof m.name === 'string' ? m.name.slice(0, 40) : '' });
}
function onSound(ws, m) {
  if (!str(m.room, CODE) || !str(m.sk, SK)) return drop(ws, 'bad');
  const r = rooms.get(m.room);
  if (!r) return send(ws, { t: 'noroom' });
  if (r.sk !== m.sk) return drop(ws, 'end');
  if (r.sound && r.sound !== ws) drop(r.sound, 'other');
  r.sound = ws; ws.role = 'sound'; ws.room = m.room;
  send(ws, { t: 'joined', host: !!r.host });
  send(r.host, { t: 'sound', on: true });
}
function onMessage(ws, raw) {
  const now = Date.now();
  if (now - ws.t0 > 1000) { ws.t0 = now; ws.cnt = 0; }
  if (++ws.cnt > RATE * (ws.role === 'host' ? 4 : 1)) { if (ws.cnt > RATE * 12) drop(ws, 'rate'); return; }
  let m; try { m = JSON.parse(raw); } catch (e) { return; }
  if (!m || typeof m !== 'object') return;
  if (m.t === 'ping') return send(ws, '{"t":"pong"}');
  if (!ws.role) { if (m.t === 'host') onHost(ws, m); else if (m.t === 'join') onJoin(ws, m); else if (m.t === 'sound') onSound(ws, m); return; }
  const r = rooms.get(ws.room); if (!r) return;
  if (ws.role === 'guest') { if (m.t === 'msg') send(r.host, { t: 'msg', id: ws.gid, d: m.d }); return; }
  if (ws.role === 'sound') { if (m.t === 'msg') send(r.host, { t: 'snd', d: m.d }); return; }
  if (m.t === 'snd') send(r.sound, { t: 'msg', d: m.d });
  else if (m.t === 'to') send(r.guests.get(m.id), { t: 'msg', d: m.d });
  else if (m.t === 'kick') { const g = r.guests.get(m.id); r.guests.delete(m.id); drop(g, 'kick'); }
  else if (m.t === 'close') closeRoom(ws.room, 'end');
}
function onClose(ws) {
  const r = ws.room && ws.role && rooms.get(ws.room); if (!r) return;
  if (ws.role === 'host' && r.host === ws) { r.host = null; r.since = Date.now(); for (const g of r.guests.values()) send(g, { t: 'host', on: false }); send(r.sound, { t: 'host', on: false }); }
  if (ws.role === 'sound' && r.sound === ws) { r.sound = null; send(r.host, { t: 'sound', on: false }); }
  if (ws.role === 'guest' && r.guests.get(ws.gid) === ws) { r.guests.delete(ws.gid); send(r.host, { t: 'off', id: ws.gid }); }
}

wss.on('connection', (ws) => {
  ws.alive = true; ws.t0 = Date.now(); ws.cnt = 0; ws.role = null; ws.born = Date.now();
  ws.on('pong', () => { ws.alive = true; });
  ws.on('message', (raw) => { ws.alive = true; onMessage(ws, raw); });
  ws.on('close', () => onClose(ws));
  ws.on('error', () => {});
});
/* уборка: оборванные связи и забытые комнаты */
const sweep = setInterval(() => {
  for (const ws of wss.clients) {
    if (!ws.alive || (!ws.role && Date.now() - ws.born > 60000)) { ws.terminate(); continue; }
    ws.alive = false; try { ws.ping(); } catch (e) {}
  }
  for (const [c, r] of rooms) if (!r.host && Date.now() - r.since > HOST_GONE_MS) closeRoom(c, 'end');
}, 30000);
server.listen(PORT, () => console.log('Hitstar RUS: сервер работает, порт ' + PORT));
process.on('SIGTERM', () => { clearInterval(sweep); for (const ws of wss.clients) ws.close(1012); server.close(() => process.exit(0)); setTimeout(() => process.exit(0), 3000).unref(); });
