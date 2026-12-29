/* Игра на телефонах: связь с сервером. Сама переподключается; если сервер переедет, меняется только адрес ниже. */
(function () {
  'use strict';
  var LOCAL = /^(localhost|127\.0\.0\.1)$/.test(location.hostname);
  var BASE = LOCAL ? 'http://' + location.hostname + ':8787' : 'https://hitstar-rus.onrender.com';
  var FINAL = { kick: 1, end: 1, other: 1, bad: 1, busy: 1 };   /* после этих ответов заново не подключаемся */

  function id(n) {
    var a = new Uint8Array(n || 20), s = '', abc = 'ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz23456789';
    crypto.getRandomValues(a); for (var i = 0; i < a.length; i++) s += abc[a[i] % abc.length];
    return s;
  }
  /* бесплатный сервер засыпает: будим его заранее, пока ведущий выбирает колоду */
  function wake() { try { fetch(BASE + '/health', { cache: 'no-store' }).catch(function () {}); } catch (e) {} }

  /* o.hello() — первое сообщение; o.on(m) — входящее; o.state('open' | 'lost' | 'closed', причина) */
  function connect(o) {
    var ws = null, dead = false, tries = 0, timer = null, beat = null, seen = 0;
    function open() {
      clearTimeout(timer); timer = null; if (dead) return;
      var w; try { w = new WebSocket(BASE.replace(/^http/, 'ws')); } catch (e) { later(); return; }
      ws = w;
      var slow = setTimeout(function () { if (w.readyState === 0) { try { w.close(); } catch (e) {} if (ws === w) lost(w); } }, 70000);   /* просыпается до минуты */
      w.onopen = function () { clearTimeout(slow); if (ws !== w) { w.close(); return; } tries = 0; seen = Date.now(); send(o.hello()); o.state('open'); };
      w.onmessage = function (e) {
        if (ws !== w) return; seen = Date.now();
        var m; try { m = JSON.parse(e.data); } catch (x) { return; }
        if (m.t === 'pong') return;
        if (m.t === 'bye') { if (FINAL[m.why]) { stop(); o.state('closed', m.why); } return; }
        o.on(m);
      };
      w.onclose = function () { clearTimeout(slow); lost(w); };
    }
    function lost(w) { if (ws !== w) return; ws = null; if (dead) return; o.state('lost'); later(); }
    function later() { if (dead || timer) return; tries++; timer = setTimeout(open, Math.min(5000, 400 * Math.pow(1.7, tries)) * (0.8 + Math.random() * 0.4)); }
    function send(m) { if (ws && ws.readyState === 1) { ws.send(JSON.stringify(m)); return true; } return false; }
    function stop() { dead = true; clearTimeout(timer); clearInterval(beat); document.removeEventListener('visibilitychange', check); window.removeEventListener('online', check); var w = ws; ws = null; if (w) try { w.close(); } catch (e) {} }
    /* телефон проснулся или вернулась сеть: сразу проверяем связь, а не ждём */
    function check() {
      if (dead || document.visibilityState === 'hidden') return;
      if (!ws) { clearTimeout(timer); timer = null; open(); return; }
      if (ws.readyState !== 1) return;
      var w = ws, t = Date.now(); send({ t: 'ping' });
      setTimeout(function () { if (ws === w && seen < t) { ws = null; try { w.close(); } catch (e) {} o.state('lost'); open(); } }, 4000);
    }
    document.addEventListener('visibilitychange', check); window.addEventListener('online', check);
    beat = setInterval(check, 20000);
    open();
    return { send: send, stop: stop, isOpen: function () { return !!ws && ws.readyState === 1; } };
  }
  window.HSNet = { BASE: BASE, id: id, wake: wake, connect: connect };
})();
