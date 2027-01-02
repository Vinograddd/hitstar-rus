/* Экран телевизора: музыка. RUTUBE, а если не идёт — YouTube. Без хитростей для iPhone: они в app.js.
   Код нарочно простой: его читают браузеры телевизоров с 2020 года (Chromium 68).
   on.change() — что-то изменилось; on.fail() — ни одна запись не заиграла; on.end() — песня кончилась. */
(function () {
  'use strict';
  var MAX = 120, READY_MS = 15000, START_MS = 9000, YT_MS = 20000, AD_MS = 60000;
  window.HSMusic = function (box, on) {
    var S = { playing: false, prog: false, ended: false, ad: false }, song = null, list = [], idx = 0, want = false, kind = null, frame = null, ready = false, t = 0, lastT = null, moves = 0, since = 0, readyAt = 0, adAt = 0, poked = 0, heard = 0, liveAt = 0, cued = null;   /* cued — следующая песня уже стоит в плеере и ждёт */
    var warm = false, yt = null, ytWant = null, ytAsked = false, pending = null, rtId = null;

    function rank(x) { return x.last ? 9 : x.type === 'rutube' ? 0 : 1; }
    function src() { return list[idx]; }
    function start() { var s = src(); return (s && s.start) || 0; }
    function set(k, v) { if (S[k] !== v) { S[k] = v; on.change(); } }
    function clear() { box.innerHTML = ''; frame = null; yt = null; ready = false; rtId = null; }   /* второй видеоплеер телевизору мешает: держим только один */
    function rt(type, data) { try { frame.contentWindow.postMessage(JSON.stringify({ type: 'player:' + type, data: data || {} }), '*'); } catch (e) {} }

    function activate() {
      var s = src(), c = cued, wait = pending; cued = null; t = start(); lastT = null; moves = 0; since = Date.now(); readyAt = 0; adAt = 0; poked = 0; pending = null; liveAt = 0;
      S.playing = S.prog = S.ended = S.ad = false; on.change();
      if (!s) { want = false; on.fail(); return; }
      if (kind !== s.type) { clear(); kind = s.type; }
      if (kind === 'rutube') {
        if (frame && !ready && warm) { warm = false; rtId = s.id; pending = s.id; return; }   /* плеер ещё открывается: сменим песню, как только он ответит */
        warm = false;
        if (frame && ready && c === s.id && wait) { pending = wait; return; }   /* следующая ещё открывается: заиграет сама */
        if (frame && ready) { if (rtId === s.id) { rt('setCurrentTime', { time: start() }); go(); } else { rtId = s.id; pending = s.id; rt('changeVideo', { id: s.id }); } return; }
        openRt(s);
      } else openYt(s);
    }
    function openRt(s) {
      clear(); kind = 'rutube'; rtId = s.id;
      frame = document.createElement('iframe'); frame.src = 'https://rutube.ru/play/embed/' + s.id + '/?t=' + start() + '&skinColor=b14c57';
      frame.allow = 'autoplay; encrypted-media'; frame.setAttribute('tabindex', '-1'); box.appendChild(frame);
    }
    /* плеер открываем заранее, пока игроки входят. Ролик начинается с тишины и сам не играет */
    function prepare() { if (frame || yt || song) return; openRt({ id: 'e8c112c3276c7c368fd8cec6069f7997' }); warm = true; }
    function openYt(s) {
      ytWant = s;
      if (!window.YT || !window.YT.Player) {
        window.onYouTubeIframeAPIReady = function () { if (kind === 'youtube' && ytWant) openYt(ytWant); };
        if (!ytAsked) { ytAsked = true; var e = document.createElement('script'); e.src = 'https://www.youtube.com/iframe_api'; e.onerror = function () { ytAsked = false; if (kind === 'youtube') next(); }; document.head.appendChild(e); }
        return;
      }
      if (yt) { if (ready) { try { yt.loadVideoById({ videoId: s.id, startSeconds: start() }); } catch (e) {} go(); } return; }
      var h = document.createElement('div'); box.innerHTML = ''; box.appendChild(h);
      var me = yt = new YT.Player(h, { videoId: s.id, width: '100%', height: '100%', playerVars: { playsinline: 1, controls: 0, disablekb: 1, fs: 0, rel: 0, iv_load_policy: 3, start: start() }, events: {
        onReady: function () { if (yt !== me) return; ready = true; if (ytWant && ytWant.id !== s.id) { me.loadVideoById({ videoId: ytWant.id, startSeconds: start() }); } go(); },
        onStateChange: function (e) { if (yt !== me) return; if ((e.data === 1 || e.data === 3) && want && !S.prog && !adAt && readyAt) adAt = Date.now();   /* плеер ожил, а песня ещё не пошла: скорее всего, реклама — ждём её, а не меняем запись */
          if (e.data === 1) set('playing', true); else if (e.data === 2) set('playing', false); else if (e.data === 0) finish(); },
        onError: function () { if (yt === me && want) next(); }
      } });
    }
    /* плеер готов: играем, если надо */
    function go() { readyAt = Date.now(); if (want) poke(); }
    function poke() {
      poked = Date.now();
      if (kind === 'rutube') { rt('unMute'); rt('setVolume', { volume: 1 }); rt('play'); }
      else if (yt && ready) try { yt.unMute(); yt.setVolume(100); yt.playVideo(); } catch (e) {}
    }
    /* песня кончилась, плеер свободен: заранее ставим следующую, без звука и не запуская. Второй плеер не открываем */
    function cue(s) {
      if (!s || !S.ended || want || cued || pending || kind !== 'rutube' || !frame || !ready) return;
      var x = (s.sources || []).filter(function (x) { return x.type === 'rutube' && !x.last; })[0]; if (!x || x.id === rtId) return;
      cued = rtId = pending = x.id; rt('changeVideo', { id: x.id });
    }
    function halt() { if (kind === 'rutube') rt('pause'); else if (yt && ready) try { yt.pauseVideo(); } catch (e) {} }
    function next() { idx++; activate(); }
    function finish() { if (!S.prog || S.ended) return; want = false; S.playing = false; S.ended = true; halt(); on.end(); on.change(); }

    window.addEventListener('message', function (e) {
      if (kind !== 'rutube' || !frame || e.source !== frame.contentWindow) return;
      var m; try { m = typeof e.data === 'string' ? JSON.parse(e.data) : e.data; } catch (x) { return; } if (!m || !m.type) return;
      var d = m.data || {}, k = String(m.type).replace('player:', ''); if (k === 'changeState' || k === 'adError') heard = Date.now();
      if (k === 'ready') { ready = true; if (pending) { since = Date.now(); rt('changeVideo', { id: pending }); } else go(); }
      else if ((k === 'durationChange' || k === 'canPlay') && pending) { setTimeout(function () { if (!pending) return; pending = null; if (start()) rt('setCurrentTime', { time: start() }); go(); }, k === 'canPlay' ? 0 : 350); }
      else if (pending) return;                                   /* это ещё прошлая песня */
      else if (k === 'changeState') {
        liveAt = d.state === 'playing' ? liveAt || Date.now() : 0;
        if (d.state === 'advert') { if (!adAt) adAt = Date.now(); }
        else if (d.state === 'playing') { if (!cued) set('playing', true); if (!want) halt(); }
        else if (d.state === 'completed') finish();
        else if (/^(pause|paused|stopped)$/.test(d.state)) set('playing', false);
      }
      else if (k === 'currentTime') { if (d.videoId && d.videoId !== rtId) return; var n = d.currentTime != null ? d.currentTime : d.time; if (typeof n === 'number') t = n; }
      else if (k === 'playComplete') finish();
      else if (k === 'error') { if (want) next(); }
    });

    setInterval(function () {
      if (!song || S.ended) return;
      if (kind === 'youtube' && yt && ready) try { t = yt.getCurrentTime() || 0; } catch (e) {}
      if (!want) return;
      if (lastT != null && t > lastT + 0.1) { if (++moves >= 2 && !S.prog) { S.playing = true; S.prog = true; S.ad = false; on.change(); } } lastT = t;
      if (S.prog) { if (kind === 'rutube' && liveAt && t <= start() + 0.1) { if (Date.now() - liveAt >= MAX * 1000) finish(); return; } if (t - start() >= MAX) finish(); return; }
      /* плеер говорит «играю», а время песни не сообщает (бывает на приставках): верим ему и считаем время сами */
      if (kind === 'rutube' && liveAt && !pending && Date.now() - liveAt > 4000) { S.playing = true; S.prog = true; S.ad = false; on.change(); return; }
      /* ещё не звучит: напоминаем плееру, а через несколько секунд берём следующую запись */
      var now = Date.now();
      if (adAt && !S.ad && now - adAt > 2000) { S.ad = true; on.change(); }
      if (readyAt && now - poked > 2500 && now - heard > 3500 && !(kind === 'youtube' && adAt)) poke();   /* пока RUTUBE что-то делает (ищет рекламу), не торопим: каждое «играй» начинает поиск заново */
      if (pending && ready && now - since > 5000) { openRt(src()); pending = null; since = now; return; }
      if (!readyAt ? now - since > READY_MS : now - readyAt > (adAt ? AD_MS : kind === 'youtube' ? YT_MS : START_MS)) next();
    }, 250);

    return {
      state: S, prepare: prepare, cue: cue,
      load: function (s) { song = s; want = true; list = (s.sources || []).filter(function (x) { return x.type === 'rutube' || x.type === 'youtube'; }).map(function (x, i) { return [x, i]; }).sort(function (a, b) { return rank(a[0]) - rank(b[0]) || a[1] - b[1]; }).map(function (x) { return x[0]; }); idx = 0; activate(); },
      pause: function () { want = false; halt(); set('playing', false); },
      play: function () { if (!song) return; want = true; if (!src()) { idx = 0; activate(); return; } if (S.ended && cued) { activate(); return; } if (S.ended) { S.ended = false; if (kind === 'rutube') rt('setCurrentTime', { time: start() }); else try { yt.seekTo(start(), true); } catch (e) {} lastT = null; } if (!S.prog) readyAt = readyAt && Date.now(); S.playing = true; poke(); on.change(); },
      stop: function () { want = false; song = null; halt(); clear(); kind = null; S.playing = S.prog = S.ended = false; },
      alt: function () { if (!song || list.length < 2) return false; want = true; idx = (idx + 1) % list.length; activate(); return true; },
      hasAlt: function () { return list.length > 1; }
    };
  };
})();
