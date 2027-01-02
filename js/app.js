/* Hitstar RUS — плеер-кассетная дека.
   Песни лежат в data/songs.json. Карта открывается по адресу ?c=КОД (это и есть QR-код на карте). */
(function () {
  'use strict';

  /* Номер сборки. При каждой публикации меняется вместе с version.json и ?v= в index.html.
     Приложение с рабочего стола iPhone часто показывает старую копию страницы из памяти,
     поэтому при запуске и при каждом возвращении в приложение сверяемся с сайтом. */
  var BUILD = '202701022215';
  function checkUpdate() {
    fetch('version.json?t=' + Date.now(), { cache: 'no-store' }).then(function (r) { return r.json(); }).then(function (d) {
      if (!d || !d.v || d.v === BUILD) return;
      if (state && (state.playing || state.scanning) || party.on) return;   /* не перебиваем песню — обновимся в следующий раз */
      var key = 'hs-upd-' + d.v;
      try { if (sessionStorage.getItem(key)) return; sessionStorage.setItem(key, '1'); } catch (e) {}
      var q = new URLSearchParams(location.search); q.set('u', d.v);
      location.replace(location.pathname + '?' + q.toString() + location.hash);
    }).catch(function () {});
  }
  checkUpdate();
  document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'visible') checkUpdate(); });

  var MAX_SECONDS = 120;          // песня играет не дольше 2 минут
  var REWIND_MS = 1200;           // длительность «перемотки»

  var $ = function (id) { return document.getElementById(id); };
  var deck = $('deck'), stage = $('stage');
  var els = {
    cardInfo: $('cardInfo'), status: $('status'), lcd: document.querySelector('.lcd'), time: $('time'), msg: $('msg'), src: $('src'),
    cassette: $('cassette'), cam: $('cam'), camVideo: $('camVideo'), camHint: $('camHint'),
    year: $('ansYear'), who: $('ansWho'), artist: $('ansArtist'), title: $('ansTitle'),
    play: $('play'), stop: $('stop'), rewind: $('rewind'), scan: $('scan'), reveal: $('reveal'), alt: $('altsrc')
  };

  var songs = [], deckName = '', song = null, srcIdx = 0;
  var state = { playing: false, rewinding: false, scanning: false };
  var party = { on: false, n: 0, fail: null, change: null };   /* игра на телефонах, см. js/party-host.js */
  var radio = { on: false, queue: [], freq: '101.8', timer: null, tuning: false, year: null };  /* режим радио, см. ниже */
  var rewindTimer = null, tickTimer = null, msgTimer = null, wakeLock = null;

  /* ---------- звуки деки (assets/sounds) ---------- */
  var snd = {};
  try {
    ['play', 'stop', 'rewind', 'tape', 'eject', 'insert', 'camera'].forEach(function (k) {
      var a = new Audio('assets/sounds/' + k + '.m4a'); a.preload = 'auto'; snd[k] = a;
    });
    snd.tape.loop = true;
  } catch (e) {}
  function sfx(k) { var a = snd[k]; if (!a) return; try { a.currentTime = 0; var p = a.play(); if (p && p.catch) p.catch(function () {}); } catch (e) {} }

  /* Шум плёнки: звучит от нажатия «Пуск», пока YouTube загружает песню,
     и плавно затихает за TAPE_FADE_MS после того, как песня зазвучала. */
  var TAPE_VOL = 0.35, TAPE_FADE_MS = 3000, tapeFade = null;
  function tape(on) {
    var a = snd.tape; if (!a) return;
    clearInterval(tapeFade); tapeFade = null;
    try {
      if (on) { a.volume = TAPE_VOL; var p = a.play(); if (p && p.catch) p.catch(function () {}); }
      else { a.pause(); a.volume = TAPE_VOL; }
    } catch (e) {}
  }
  function tapeFadeOut() {
    var a = snd.tape; if (!a || a.paused || tapeFade) return;
    var t0 = Date.now(), v0 = a.volume;
    tapeFade = setInterval(function () {
      var k = (Date.now() - t0) / TAPE_FADE_MS;
      if (k >= 1) { tape(false); return; }
      try { a.volume = Math.max(0, v0 * (1 - k)); } catch (e) {}
    }, 50);
  }
  var camSfxTimer = null;

  /* ---------- масштаб: аппарат 390×844 вписывается в экран ---------- */
  /* Ширина аппарата всегда равна ширине экрана; лишнюю высоту забирает
     решётка динамика. Полосы по бокам остаются, только если экран
     шире, чем нужно (горизонтально или на компьютере). */
  var MIN_H = 740;
  function fit() {
    if (document.activeElement && document.activeElement.tagName === 'INPUT') return;   /* клавиатура на экране: размер не трогаем */
    /* место без вырезов экрана iPhone (отступы body = safe-area) */
    var cs = getComputedStyle(document.body);
    var w = document.body.clientWidth - (parseFloat(cs.paddingLeft) || 0) - (parseFloat(cs.paddingRight) || 0);
    var h = document.body.clientHeight - (parseFloat(cs.paddingTop) || 0) - (parseFloat(cs.paddingBottom) || 0);
    if (!(w > 0 && h > 0)) { w = window.innerWidth; h = window.innerHeight; }
    var s = Math.min(w / 390, h / MIN_H);
    var deckH = Math.max(MIN_H, h / s);
    stage.style.height = deckH + 'px';
    stage.style.transform = 'scale(' + s + ')';
  }
  window.addEventListener('resize', fit);
  document.addEventListener('focusout', function () { setTimeout(fit, 80); });
  window.addEventListener('orientationchange', function () { setTimeout(fit, 200); });
  fit();

  /* ---------- вывод состояния ---------- */
  var idleOk = false;
  function render() {
    deck.classList.toggle('playing', state.playing);
    deck.classList.toggle('rewinding', state.rewinding);
    deck.classList.toggle('moving', state.playing || state.rewinding);
    deck.classList.toggle('scanning', state.scanning);
    deck.classList.toggle('lit', state.playing && !state.ad && !state.rewinding);
    if (reels) reels.kick();
    if (party.change) party.change();
    els.play.classList.toggle('down', state.playing);
    els.play.setAttribute('aria-pressed', state.playing ? 'true' : 'false');
    /* песня идёт — на клавише «Пуск» знак паузы */
    var cp = canPause(); deck.classList.toggle('can-pause', cp); deck.classList.toggle('paused', !!state.paused);
    els.play.setAttribute('aria-label', cp ? 'Пауза' : 'Пуск');
    /* экранчик: крупно — главное сейчас («Жми ▶», «Реклама» или время), мелко сверху — режим и состояние */
    var busy = state.scanning || state.rewinding;
    var ad = !busy && !!state.ad;
    var call = !busy && !ad && !!state.callme && (!state.playing || (cur === RT && RT.muted));
    els.lcd.classList.toggle('call', call); els.lcd.classList.toggle('ad', ad);
    els.status.textContent = state.scanning ? 'Скан' : state.rewinding ? 'Назад' : ad ? 'Ждём…' : state.paused ? 'Пауза' : party.on ? (party.n ? 'Песня ' + party.n : '') : radio.on ? radio.freq : call ? 'Готово' : state.playing ? 'Играет' : 'Стоп';
    /* карты ещё нет: экранчик говорит, с чего начать, и мягко светится клавиша с камерой */
    var idle = idleOk && !song && !busy && !party.on && !radio.on;
    els.lcd.classList.toggle('idle', idle); els.scan.classList.toggle('hint', idle); if (idle) els.status.textContent = 'Готово';
    els.play.classList.toggle('callme', !!state.callme && !state.ad && !(ring && ring.el));
    if (state.callme && !state.ad && ring && ring.el && ring.el.classList.contains('full')) ringPress();
  }

  function say(text, ms) {
    els.msg.textContent = text || '';
    clearTimeout(msgTimer);
    if (text && ms) msgTimer = setTimeout(function () { els.msg.textContent = ''; }, ms);
  }

  /* Журнал для проверки: открыть сайт с ?debug=1 в адресе */
  var DEBUG = /[?&]debug=1/.test(location.search), logEl = null, logLines = [];
  if (DEBUG) {
    logEl = document.createElement('div');
    logEl.style.cssText = 'position:fixed;left:0;right:0;top:0;max-height:40vh;overflow:auto;background:rgba(0,0,0,.85);color:#9f9;font:11px/1.3 monospace;padding:4px 6px;z-index:99;white-space:pre-wrap';
    document.body.appendChild(logEl);
  }
  function log(t) {
    if (!DEBUG) return;
    var d = new Date(); logLines.push(('0' + d.getSeconds()).slice(-2) + '.' + ('00' + d.getMilliseconds()).slice(-3).slice(0, 1) + ' ' + t);
    if (logLines.length > 25) logLines.shift();
    logEl.textContent = logLines.join('\n');
  }

  function fmt(sec) {
    sec = Math.max(0, Math.floor(sec));
    return Math.floor(sec / 60) + ':' + ('0' + (sec % 60)).slice(-2);
  }

  /* ---------- данные ---------- */
  function codeFromText(text) {
    if (!text) return null;
    text = String(text).trim();
    var m = text.match(/[?&]c=([0-9A-Za-z_-]+)/);
    if (m) return m[1];
    if (/^[0-9A-Za-z_-]{4,16}$/.test(text)) return text;
    return null;
  }

  function findSong(code) {
    for (var i = 0; i < songs.length; i++) if (String(songs[i].code) === String(code)) return songs[i];
    return null;
  }

  /* ---------- источники музыки ----------
     У каждой карты в songs.json есть список sources: первый — основной,
     остальные включаются кнопкой ⇄. Чтобы добавить новый сайт, достаточно
     написать для него такой же «адаптер», как RT и YTA ниже. */
  var SRC_NAMES = { rutube: 'RUTUBE', youtube: 'YouTube', spotify: 'Spotify' };
  var srcTag = $('srcTag');

  /* порядок источников: RUTUBE (без рекламы), потом Spotify, YouTube последним.
     На iPhone/iPad Spotify внутри сайта не играет — там его пропускаем. */
  var IOS = /iPhone|iPad|iPod/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  state.callme = false;
  var lastTap = 0, callTimer = null;   /* время последнего касания: без свежего касания iPhone не даёт звук */
  document.addEventListener('pointerdown', function () { lastTap = Date.now(); }, true);
  var SRC_RANK = { rutube: 0, spotify: 1, youtube: 2 };
  function ytFirst(s) {
    if (!s || !s.sources || s._ord) return s;
    s.sources = s.sources.map(function (x, i) { return [x, i]; }).sort(function (a, b) {
      var ra = a[0].last ? 9 : SRC_RANK[a[0].type], rb = b[0].last ? 9 : SRC_RANK[b[0].type];
      return ((ra == null ? 9 : ra) - (rb == null ? 9 : rb)) || (a[1] - b[1]);
    }).map(function (p) { return p[0]; });
    s._ord = 1; return s;
  }
  function source() { return song && song.sources ? song.sources[srcIdx] : null; }
  function startAt() { var s = source(); return s && s.start ? s.start : 0; }
  function srcName(s) { return s ? (SRC_NAMES[s.type] || s.type) : '—'; }
  /* смена источника: клавиша ⇄ — настоящий кубик. Поверх неё на 0,7 с ставим объёмный кубик
     из двух граней (старая надпись спереди, новая снизу) и прокатываем его на четверть оборота. */
  var flipSong = null, flipTimer = null;
  function flipAlt(n) {
    var k = els.alt;
    if (flipSong !== song || srcTag.textContent === n || !k || !k.getBoundingClientRect) { flipSong = song; srcTag.textContent = n; return; }
    var old = srcTag.textContent, r = k.getBoundingClientRect(), h = r.height;
    var wrap = document.createElement('div'); wrap.className = 'cubeWrap';
    wrap.style.cssText = 'left:' + r.left + 'px;top:' + r.top + 'px;width:' + r.width + 'px;height:' + h + 'px';
    wrap.style.fontFamily = getComputedStyle(k).fontFamily;
    var cube = document.createElement('div'); cube.className = 'cube'; cube.style.setProperty('--h', (h / 2) + 'px');
    function face(cls, txt) {
      var f = k.cloneNode(true); f.removeAttribute('id'); f.className = 'key g face ' + cls; f.setAttribute('aria-hidden', 'true'); f.tabIndex = -1;
      var t = f.querySelector('.srcTag'); if (t) { t.removeAttribute('id'); t.textContent = txt; }
      var sh = document.createElement('i'); sh.className = 'shade'; f.appendChild(sh);
      return f;
    }
    cube.appendChild(face('fr', old)); cube.appendChild(face('bt', n));
    wrap.appendChild(cube); document.body.appendChild(wrap);
    k.style.visibility = 'hidden'; srcTag.textContent = n;
    clearTimeout(flipTimer);
    flipTimer = setTimeout(function () { k.style.visibility = ''; if (wrap.parentNode) wrap.parentNode.removeChild(wrap); }, 720);
  }
  function showSrcName() {
    var s = source(), n = srcName(s);
    flipAlt(n);
    var total = song && song.sources ? song.sources.length : 0;
    els.src.textContent = 'Источник: ' + n + (total > 1 ? ' (' + (srcIdx + 1) + ' из ' + total + ')' : '');
  }

  /* --- общие события от любого источника --- */
  var cur = null;                 // адаптер текущего источника
  function shineBadge() {
    var b = document.querySelector('.badge'); if (!b) return;
    b.classList.remove('flash'); void b.offsetWidth; b.classList.add('flash');
  }
  var countedSong = null;
  /* остановили, пока песня ещё загружалась: через секунду она могла заиграть сама. Несколько секунд после «Стоп» такой запуск гасим */
  var haltUntil = 0;
  function onPlaying() {
    if (Date.now() < haltUntil) { log('поздний запуск после «Стоп» — пауза'); try { cur.pause(); } catch (e) {} return; }
    if (!state.playing) shineBadge();
    if (song && song !== countedSong) { if (!countedSong) playedMine(); countedSong = song; if (window.hsCount) hsCount('igra-pesnya', 'Сыграна песня'); }
    state.playing = true; state.rewinding = false; state.paused = false; render();
    startTick(); keepAwake(true); tapeFadeOut(); say('');
  }
  function onStopped() {
    state.playing = false; render(); stopTick(); keepAwake(false); tape(false);
  }
  function onFail(auto) {
    onStopped(); clearTimeout(watchTimer);
    var total = song && song.sources ? song.sources.length : 0;
    if (srcIdx < total - 1) {
      var was = srcName(source());
      srcIdx++; activate(!!auto);
      say(was + ' не играет — включаю ' + srcName(source()) + (auto ? '' : '. Нажмите «Пуск»'), 5000);
    } else if (radio.on) {
      radioNext();
    } else if (party.on) {
      if (party.fail) party.fail();
    } else {
      say('Песня не играет. Нажмите ⇄', 5000);
    }
  }

  /* --- Rutube: встроенный плеер, управление через postMessage --- */
  /* RUTUBE возится с рекламой (иногда секунд 5–10): показываем кольцо-таймер, чтобы было видно, что идёт загрузка */
  function rtAdPhase() {
    RT.adSeen = Date.now();
    if (!state.ad && (state.playing || state.callme)) { state.ad = true; ringStart(); }
  }
  var RT = {
    adSeen: 0, muted: false,
    box: $('rt'), iframe: null, ready: false, t: 0, auto: false,
    /* «Разогрев»: плеер открываем заранее и дальше не закрываем — песни меняем внутри него (player:changeVideo).
       Так не ждём загрузку и рекламу на каждой карте, а iPhone помнит, что этот плеер уже запускали касанием.
       WARM_ID — ролик, который начинается с 10 секунд тишины: при разогреве ничего не слышно. */
    WARM_ID: 'e8c112c3276c7c368fd8cec6069f7997',
    id: null, start: 0, loading: false, pending: false, warm: false, warming: false, warmT: null, loadTimer: null,
    open: function (id, start) {
      this.box.innerHTML = ''; this.ready = false; this.id = id;
      var f = document.createElement('iframe');
      f.src = 'https://rutube.ru/play/embed/' + id + '/?t=' + start + '&skinColor=b14c57';
      f.allow = 'autoplay; encrypted-media; clipboard-write';
      f.setAttribute('allowfullscreen', '');
      this.box.appendChild(f); this.iframe = f;
    },
    preload: function () { if (!this.iframe && !song) { log('RT: открываю плеер заранее'); this.open(this.WARM_ID, 0); this.box.classList.add('on'); } },
    /* зовём из касания, пока песни нет: ролик с тишиной на мгновение запускается и встаёт на паузу */
    wake: function () {
      if (this.warm || !this.ready || this.id !== this.WARM_ID || cur === this) return;
      log('RT: разогрев'); this.warming = true; this.warmT = null;
      this.send('player:unMute'); this.send('player:play');
    },
    load: function (id, start, auto) {
      var self = this;
      this.muted = false; this.warming = false; this.t = start; this.start = start; this.auto = auto; this.base = null; this.lastT = 0;
      clearInterval(this.again); clearTimeout(this.loadTimer);
      if (!this.iframe) { this.loading = false; this.pending = false; this.open(id, start); return; }
      var same = this.ready && this.id === id && !this.loading;
      this.id = id; this.loading = true;
      /* тот же ролик уже в плеере — просто с начала */
      if (same) { if (!start) this.send('player:setCurrentTime', { time: 0 }); setTimeout(function () { if (cur === self) self.loaded(); }, 60); return; }
      if (!this.ready) this.pending = true; else this.change();
      /* плеер не ответил на смену песни — открываем его заново, как раньше */
      this.loadTimer = setTimeout(function () {
        if (!self.loading || cur !== self) return;
        log('RT: смена не удалась — открываю заново'); self.loading = false; self.pending = false; self.warm = false; self.open(id, start);
      }, 5000);
    },
    change: function () { this.pending = false; log('RT → changeVideo'); this.send('player:changeVideo', { id: this.id }); },
    /* новая песня загружена: ставим на нужную секунду и, если надо, запускаем */
    loaded: function () {
      if (!this.loading) return;
      this.loading = false; clearTimeout(this.loadTimer);
      if (this.start) this.send('player:setCurrentTime', { time: this.start });
      if (this.auto) { this.auto = false; this.play(); }
    },
    send: function (type, data) {
      try { this.iframe.contentWindow.postMessage(JSON.stringify({ type: type, data: data || {} }), '*'); } catch (e) {}
    },
    play: function () {
      if (this.loading) { this.auto = true; return; }   /* песня ещё меняется — запустим, как загрузится */
      var self = this, n = 0; this.send('player:unMute'); this.send('player:setVolume', { volume: 1 }); this.send('player:play'); log('RT → play');
      clearInterval(this.again);
      if (IOS && !this.warm) return;   /* на iPhone без касания не заиграет — повторять бесполезно */
      /* RUTUBE первые секунды после загрузки игнорирует «play» —
         повторяем раз в секунду до 10 раз, пока песня (или реклама) не пойдёт */
      this.again = setInterval(function () {
        n++;
        if (cur !== self || tickTimer || self.adActive || !state.playing || n > 10) { clearInterval(self.again); return; }
        self.send('player:play'); log('RT → play (повтор ' + n + ')');
      }, 1000);
    },
    loud: function () { this.send('player:unMute'); this.send('player:setVolume', { volume: 1 }); },
    pause: function () { clearInterval(this.again); this.send('player:pause'); },
    seek: function (t) { this.t = t; if (this.base) this.base = { wall: Date.now(), t: t }; this.send('player:setCurrentTime', { time: t }); },
    base: null, lastT: 0,
    time: function () {
      if (this.base && Date.now() - this.lastT > 1500) return this.base.t + (Date.now() - this.base.wall) / 1000;
      return this.t;
    },
    /* плеер не закрываем, только пауза: он ещё пригодится следующей карте */
    unload: function () { clearInterval(this.again); clearTimeout(this.loadTimer); this.auto = false; this.loading = false; this.base = null; if (this.ready) this.send('player:pause'); }
  };
  window.addEventListener('message', function (e) {
    if (!RT.iframe || e.source !== RT.iframe.contentWindow) return;
    var m; try { m = typeof e.data === 'string' ? JSON.parse(e.data) : e.data; } catch (x) { return; }
    if (!m || !m.type) return;
    var d = m.data || {};
    if (m.type !== 'player:currentTime') log('RT ← ' + m.type.replace('player:', '') + (d.state ? ':' + d.state : '') + (d.volume != null ? ' vol=' + d.volume : '') + (d.muted != null ? ' muted=' + d.muted : '') + (d.message ? ' ' + d.message : ''));
    if (m.type === 'player:volumeChange') { RT.muted = !!d.muted || d.volume === 0; }
    if (m.type === 'player:ready') {
      RT.ready = true;
      if (RT.pending && cur === RT) RT.change();
      else if (RT.auto) { RT.auto = false; RT.play(); }
    } else if (m.type === 'player:durationChange' || m.type === 'player:canPlay') {
      /* ответ на смену песни; ролик уже сменился, если плеер прислал его длину */
      if (RT.loading && !RT.pending) setTimeout(function () { RT.loaded(); }, m.type === 'player:canPlay' ? 0 : 350);
    } else if (m.type === 'player:changeState') {
      if (cur !== RT) return;
      if (RT.loading) return;   /* это ещё прошлая песня */
      RT.adActive = d.state === 'advert';
      if (RT.adActive) rtAdPhase();
      if (d.state === 'playing') { RT.base = { wall: Date.now(), t: RT.t }; RT.loud(); if (state.ad) { state.ad = false; ringFull(); } onPlaying(); }
      else if (d.state !== 'buffering' && d.state !== 'seeking' && d.state !== 'seeked') RT.base = null;
      if (d.state === 'playing') return;
      if (d.state === 'pause' || d.state === 'paused' || d.state === 'completed' || d.state === 'stopped') onStopped();
      if (d.state === 'completed' && radio.on) radioNext();
    } else if (m.type === 'player:currentTime') {
      var t = d.currentTime != null ? d.currentTime : d.time;
      if (d.videoId && d.videoId !== RT.id) return;   /* время прошлой песни */
      if (RT.warming && typeof t === 'number') {
        if (RT.warmT == null) RT.warmT = t;
        else if (t > RT.warmT + 0.15) { RT.warming = false; RT.warm = true; RT.send('player:pause'); log('RT: плеер разогрет'); }
        return;
      }
      if (cur !== RT || RT.loading) return;
      if (typeof t === 'number') { RT.t = t; RT.lastT = Date.now(); if (RT.base) RT.base = { wall: Date.now(), t: t }; }
    } else if (m.type === 'player:playComplete') {
      if (cur === RT) onStopped();
    } else if (m.type === 'player:adError') {
      RT.adActive = false; if (cur === RT) rtAdPhase();
    } else if (m.type === 'player:error') {
      if (cur === RT) onFail();
    }
  });

  /* --- YouTube: IFrame Player API, грузится только когда нужен --- */
  var YTA = {
    box: $('yt'), player: null, ready: false, api: false, apiAsked: false, want: null,
    ensureApi: function () {
      if (this.apiAsked) return; this.apiAsked = true;
      var t = document.createElement('script');
      t.src = 'https://www.youtube.com/iframe_api';
      t.onerror = function () { if (cur === YTA) say('YouTube не загрузился. Проверьте интернет.'); };
      document.head.appendChild(t);
    },
    load: function (id, start, auto) {
      this.want = { id: id, start: start, auto: auto };
      if (!this.api) { this.ensureApi(); return; }
      this.apply();
    },
    apply: function () {
      var w = this.want; if (!w) return;
      if (this.player && !this.ready) return;   // дождёмся onReady
      this.want = null;
      var self = this;
      if (!this.player) {
        this.ready = false;
        var holder = document.createElement('div'); this.box.innerHTML = ''; this.box.appendChild(holder);
        this.player = new YT.Player(holder, {
          videoId: w.id,
          playerVars: { playsinline: 1, controls: 0, disablekb: 1, fs: 0, rel: 0, iv_load_policy: 3, modestbranding: 1, start: w.start },
          events: {
            onReady: function () { self.ready = true; log('YT ← ready'); if (self.want) self.apply(); else if (w.auto) self.play(); },
            onStateChange: function (e) {
              if (YTA.unlocking) { if (e.data === YT.PlayerState.PLAYING) YTA.endUnlock(); return; }
              if (cur !== YTA) return;
              var S = YT.PlayerState; log('YT ← state ' + e.data);
              if (e.data === S.PLAYING) { onPlaying(); self.fixMute(); }
              else if (e.data === S.PAUSED || e.data === S.ENDED || e.data === S.CUED) { onStopped(); if (e.data === S.ENDED && radio.on) radioNext(); }
            },
            onError: function () { if (cur === YTA) onFail(); }
          }
        });
        return;
      }
      try {
        if (w.auto) { this.player.loadVideoById({ videoId: w.id, startSeconds: w.start }); this.adWatch(); }
        else this.player.cueVideoById({ videoId: w.id, startSeconds: w.start });
      } catch (e) {}
    },
    play: function () { try { this.player.unMute(); this.player.setVolume(100); this.player.playVideo(); log('YT → play'); } catch (e) {} this.adWatch(); },
    pause: function () { try { this.player.pauseVideo(); } catch (e) {} },
    /* реклама YouTube: время песни стоит, а плеер «играет» — глушим звук, пока не пойдёт песня */
    /* Во время рекламы YouTube плеер не всегда сообщает «играю», поэтому следим сами:
       после команды «играть» время песни стоит больше 1,8 с — значит, идёт реклама (или долгая загрузка). */
    adMode: false, adIv: null, adT0: 0, adBase: null,
    adWatch: function () {
      var self = this; clearInterval(this.adIv); this.adT0 = Date.now(); this.adBase = null;
      this.adIv = setInterval(function () {
        if (cur !== self) { clearInterval(self.adIv); return; }
        var ct, st; try { ct = self.player.getCurrentTime(); st = self.player.getPlayerState(); } catch (e) { return; }
        if (self.adBase == null) self.adBase = ct;
        if (ct > self.adBase + 0.4) { clearInterval(self.adIv); if (self.adMode) self.adEnd(); return; }
        if (st === 2 || st === 0) return;
        if (!self.adMode && Date.now() - self.adT0 > 1800) {
          self.adMode = true; log('YT: время песни стоит — похоже на рекламу, глушу');
          try { self.player.mute(); } catch (e) {}
          state.ad = true; ringStart();
        }
      }, 250);
    },
    adEnd: function () {
      this.adMode = false; log('YT: реклама кончилась — звук обратно');
      try { this.player.unMute(); this.player.setVolume(100); } catch (e) {}
      state.ad = false; ringFull();
      if (IOS) {
        /* iPhone без касания вернёт звук не всегда — ставим песню на паузу, кольцо замкнуто: одно касание «Пуск» */
        try { this.player.pauseVideo(); } catch (e) {}
        state.playing = false; state.callme = true; tape(false); render(); return;
      }
      render(); this.fixMute();
    },
    /* iPhone после рекламы может включить песню без звука: возвращаем звук,
       а если не дали — ставим на паузу и просим одно касание «Пуск» */
    fixMute: function () {
      var self = this;
      try { if (!this.player.isMuted() && this.player.getVolume() > 0) return; this.player.unMute(); this.player.setVolume(100); } catch (e) { return; }
      log('YT: был без звука — включаю звук');
      clearTimeout(this.muteTimer);
      this.muteTimer = setTimeout(function () {
        try {
          if (cur !== self || !self.player.isMuted()) return;
          log('YT: звук не дали — жду касания'); self.player.pauseVideo();
          state.playing = false; state.callme = true; tape(false); render();
        } catch (e) {}
      }, 500);
    },
    seek: function (t) { try { this.player.seekTo(t, true); } catch (e) {} },
    time: function () { try { return this.player.getCurrentTime(); } catch (e) { return 0; } },
    unload: function () { this.pause(); },
    /* iPhone разрешает плееру сам запускать песню со звуком только после того,
       как он хоть раз заиграл от касания. Поэтому при нажатии на кнопку камеры
       плеер на мгновение запускается и сразу останавливается (звук заглушает щелчок кассеты). */
    unlocked: false, unlocking: false, unlockTimer: null,
    unlock: function () {
      if (!this.player || !this.ready || this.unlocked || this.unlocking) return;
      this.unlocking = true; log('YT unlock');
      try { this.player.unMute(); this.player.setVolume(5); this.player.playVideo(); } catch (e) {}
      var self = this; this.unlockTimer = setTimeout(function () { self.endUnlock(); }, 1500);
    },
    endUnlock: function () {
      clearTimeout(this.unlockTimer);
      var self = this;
      setTimeout(function () {
        try { self.player.pauseVideo(); self.player.seekTo(0, true); self.player.setVolume(100); } catch (e) {}
        self.unlocking = false; self.unlocked = true; log('YT unlocked');
      }, 150);
    }
  };
  window.onYouTubeIframeAPIReady = function () { YTA.api = true; YTA.apply(); };


  /* --- Spotify: встроенный плеер (iFrame API). Целиком песню он играет только тем,
     кто вошёл в Spotify в этом браузере; остальным — 30-секундный отрывок.
     Отрывок узнаём по длине трека и тогда переходим на следующий источник. --- */
  var SP = {
    box: $('sp'), ctl: null, ready: false, api: null, apiAsked: false, want: null,
    pos: 0, base: null, playingNow: false, dur: 0, expect: 0, previewOnly: false,
    ensureApi: function () {
      if (this.apiAsked) return; this.apiAsked = true;
      var self = this;
      window.onSpotifyIframeApiReady = function (api) { self.api = api; self.apply(); };
      var t = document.createElement('script');
      t.src = 'https://open.spotify.com/embed/iframe-api/v1';
      t.onerror = function () { if (cur === SP) onFail(true); };
      document.head.appendChild(t);
    },
    load: function (id, start, auto) {
      var s = source(); this.expect = s && s.dur ? s.dur : 0;
      this.want = { uri: 'spotify:track:' + id, auto: auto }; this.auto = auto;
      this.ready = false; this.pos = 0; this.base = null; this.playingNow = false; this.dur = 0;
      if (!this.api) { this.ensureApi(); return; }
      this.apply();
    },
    apply: function () {
      var w = this.want; if (!w || !this.api) return;
      this.want = null;
      var self = this;
      if (this.ctl) { try { this.ctl.loadUri(w.uri); } catch (e) {} self.ready = true; if (w.auto) self.play(); return; }
      var holder = document.createElement('div'); this.box.innerHTML = ''; this.box.appendChild(holder);
      this.api.createController(holder, { uri: w.uri, width: '100%', height: 152 }, function (c) {
        self.ctl = c;
        c.addListener('ready', function () { self.ready = true; log('SP ← ready'); if (w.auto) self.play(); });
        c.addListener('playback_update', function (e) { self.update(e.data || {}); });
      });
    },
    update: function (d) {
      if (cur !== SP) return;
      if (d.duration) {
        this.dur = d.duration / 1000;
        /* отрывок вместо песни: дальше в этом браузере Spotify пропускаем */
        if (this.dur < 35 && this.expect > 60) {
          this.previewOnly = true; try { sessionStorage.setItem('hs-sp-preview', '1'); } catch (x) {}
          log('SP: только отрывок'); try { this.ctl.pause(); } catch (x) {}
          var was = state.playing || this.auto; onStopped(); srcIdx++; activate(!!was);
          say('Spotify даёт только отрывок — включаю ' + srcName(source()), 4000);
          return;
        }
      }
      this.pos = (d.position || 0) / 1000;
      var playing = !d.isPaused && !d.isBuffering;
      this.base = playing ? { wall: Date.now(), t: this.pos } : null;
      if (playing && !this.playingNow) { this.playingNow = true; onPlaying(); }
      else if (d.isPaused && this.playingNow) {
        this.playingNow = false; onStopped();
        if (this.dur && this.pos >= this.dur - 1.5 && radio.on) radioNext();
      }
    },
    play: function () { try { if (this.pos > 0.5) this.ctl.resume(); else this.ctl.play(); log('SP → play'); } catch (e) {} },
    pause: function () { try { this.ctl.pause(); } catch (e) {} },
    seek: function (t) { try { this.ctl.seek(t); this.pos = t; if (this.base) this.base = { wall: Date.now(), t: t }; } catch (e) {} },
    time: function () { return this.base ? this.base.t + (Date.now() - this.base.wall) / 1000 : this.pos; },
    unload: function () { this.pause(); this.playingNow = false; }
  };
  try { SP.previewOnly = IOS || sessionStorage.getItem('hs-sp-preview') === '1'; } catch (e) { SP.previewOnly = IOS; }
  /* пока карта не открыта, на клавише ⇄ — источник, с которого начнётся игра */
  srcTag.textContent = 'RUTUBE';
  els.src.textContent = 'Источник: ' + srcTag.textContent;

  var ADAPTERS = { rutube: RT, youtube: YTA, spotify: SP };

  /* Загрузить текущий источник карты. auto = сразу играть (после сканирования). */
  function activate(auto) {
    var s = source(); if (!s) return;
    /* новый источник: «Пуск» снова мигает, пока у него реально не пойдёт время */
    state.progress = false; state.paused = false; adOff(); var forSong = song;
    /* разогретому плееру даём время запуститься самому */
    var hot = auto && RT.warm && s.type === 'rutube';
    clearTimeout(callTimer); callTimer = setTimeout(function () { if (song === forSong && !state.progress) { state.callme = true; render(); } }, hot ? 3500 : 900);
    if (s.type === 'spotify' && SP.previewOnly && song.sources.length > srcIdx + 1) { srcIdx++; s = source(); }
    var next = ADAPTERS[s.type]; if (!next) { onFail(); return; }
    /* iPhone: YouTube, запущенный без касания, играет без звука (реклама при этом со звуком).
       Поэтому сам его не запускаем — подсвечиваем «Пуск», и песня пойдёт от касания. */
    var askTap = false;
    if (IOS && auto && next === YTA && Date.now() - lastTap > 1200) { auto = false; askTap = true; }
    if (auto) haltUntil = 0;
    stopTick(); state.playing = false; render();
    Object.keys(ADAPTERS).forEach(function (k) {
      var a = ADAPTERS[k];
      a.box.classList.toggle('on', a === next);
      if (a !== next) a.unload();
    });
    cur = next;
    showSrcName();
    els.time.textContent = '0:00';
    cur.load(s.id, startAt(), !!auto);
    if (auto) autoStarted();
    else if (askTap) { clearTimeout(autoTimer); state.callme = true; render(); }
  }

  function showSong(s, auto) {
    song = s; srcIdx = 0; state.callme = false; state.progress = false; adOff();

    applyLook(s.look || (s.film ? 'kino' : 'classic'));  /* вид кассеты по колоде карты */
    if (window.HSDeckMenu && !radio.year) HSDeckMenu.sync(s);   /* «Машина времени» берёт песни из всех колод, выбранную колоду не меняем */
    if (radio.year) radio.year.song(s);
    els.cardInfo.innerHTML = '<div></div><div></div>';
    els.cardInfo.children[0].textContent = (s.deck || deckName || '100 лет хитов').replace(/\s*\(.*\)/, '');
    els.cardInfo.children[1].textContent = party.on ? '' : 'Карта ' + s.card;
    els.cardInfo.children[0].style.fontSize = els.cardInfo.children[0].textContent.length > 11 ? '8.5px' : '';
    els.year.textContent = s.year;
    deck.setAttribute('data-era', s.year < 1950 ? 0 : s.year < 1970 ? 1 : s.year < 1980 ? 2 : s.year < 1990 ? 3 : s.year <= 2000 ? 4 : s.year <= 2010 ? 5 : 6);  /* костюм микрофона на обороте «Хихитов» */
    deck.setAttribute('data-dec', Math.max(0, Math.min(10, Math.floor((s.year - 1920) / 10))));  /* город на обороте «Мировых хитов» */
    els.artist.textContent = s.artist;
    els.title.textContent = s.title_plain ? s.title : '«' + s.title + '»';
    els.who.classList.toggle('long', (s.artist + s.title).length > 34);
    say('');
    activate(auto);
  }

  /* Автозапуск после сканирования. Если браузер не разрешил запуск со звуком,
     через несколько секунд просим нажать «Пуск». */
  var autoTimer = null;
  function autoStarted() {
    clearTimeout(autoTimer);
    if (IOS && cur === RT && !RT.warm) {
      /* iPhone не даёт RUTUBE заиграть без касания: сразу подсвечиваем «Пуск» */
      state.playing = false; state.callme = false; render();
      autoTimer = setTimeout(function () { if (!state.progress) { state.callme = true; render(); } }, 700);
      return;
    }
    sfx('play'); tape(true);
    state.playing = true; render();
    clearTimeout(autoTimer);
    setTimeout(function () { if (Date.now() >= haltUntil && !tickTimer && cur && cur.ready) { log('auto: retry play'); cur.play(); } }, 3000);
    autoTimer = setTimeout(function () {
      if (!tickTimer) { tape(false); state.playing = false; state.callme = true; render(); }
    }, 8000);
  }

  /* Сторож: если после «Пуск» песня так и не зазвучала (а реклама не идёт),
     считаем источник неработающим и переходим к следующему. */
  var watchTimer = null;
  function watchStart() {
    clearTimeout(watchTimer);
    watchTimer = setTimeout(function check() {
      if (tickTimer || !song) return;
      /* RUTUBE сначала долго пытается показать рекламу (поток adError) — это не поломка, ждём */
      if (cur === RT && (RT.adActive || Date.now() - RT.adSeen < 2500)) { watchTimer = setTimeout(check, 2000); return; }
      log('watchdog: не стартовало');
      onFail(true);
    }, 7000);
  }

  function elapsed() { return cur ? cur.time() - startAt() : 0; }

  /* настоящее время проигрывания: у RUTUBE — только по его сообщениям, без досчёта по часам */
  function realTime() {
    if (cur === RT) return Date.now() - RT.lastT < 1500 ? RT.t : null;
    return cur ? cur.time() : null;
  }
  var progT = null, progN = 0;
  function startTick() {
    stopTick(); progT = null; progN = 0;
    tickTimer = setInterval(function () {
      /* «Пуск» гаснет, только когда время песни реально пошло (iPhone может сказать «играю» и тут же встать) */
      if (!state.progress) {
        var rt = realTime();
        if (rt != null) { if (progT != null && rt > progT + 0.15) progN++; progT = rt; }
        if (progN >= 2 && cur === RT && RT.muted) {
          /* видео идёт, но без звука (iPhone): ждём касания «Пуск» — оно вернёт звук */
          if (!state.callme) { state.callme = true; render(); }
        } else if (progN >= 2) { state.progress = true; if (cur === RT) RT.warm = true; ringOff(); state.callme = false; render(); }
      }
      var t = elapsed();
      els.time.textContent = fmt(t);
      if (t >= MAX_SECONDS) { if (radio.on) radioNext(); else doStop(); }
    }, 250);
  }
  /* реклама: внутри клавиши «Пуск» загорается лампа, свет с волной поднимается снизу вверх, сияние растёт вместе с ним.
     Заполнилась — вспышка; нужно касание — зелёное «Нажми»; песня пошла — лампа плавно остывает. */
  var ring = { el: null, raf: 0, t0: 0, cool: null };
  function ringClear() {
    clearTimeout(ring.cool); ring.cool = null;
    els.play.classList.remove('adlit', 'adpress', 'adoff'); els.play.style.removeProperty('--g');
    [].slice.call(els.play.querySelectorAll('.adfill,.adtx,.adflash')).forEach(function (n) { n.parentNode.removeChild(n); });
  }
  function ringStart() {
    var k = els.play; if (!k) return;
    cancelAnimationFrame(ring.raf); ring.el = null; ringClear();
    var f = document.createElement('i'); f.className = 'adfill'; f.innerHTML = '<i class="adwave"></i><i class="adbody"><i class="adgreen"></i><i class="adlamp"></i></i>';
    k.insertBefore(f, k.firstChild);
    var t = document.createElement('span'); t.className = 'adtx'; t.textContent = 'Реклама'; t.setAttribute('aria-hidden', 'true'); k.appendChild(t);
    k.classList.add('adlit'); if (k.parentNode) k.parentNode.classList.add('hasglow');
    ring.el = f; ring.t0 = Date.now();
    (function step() {
      if (ring.el !== f || f.classList.contains('full')) return;
      var s = (Date.now() - ring.t0) / 1000, p = 6 + 88 * (1 - Math.exp(-s / 3.5));   /* точной длины рекламы не знаем: быстро вначале, потом всё медленнее */
      f.style.height = p.toFixed(1) + '%'; k.style.setProperty('--g', (0.25 + 0.75 * p / 100).toFixed(2)); ring.raf = requestAnimationFrame(step);
    })();
    render();
  }
  if (DEBUG) window.HSRing = { start: function () { ringStart(); }, full: function () { ringFull(); }, off: function () { ringOff(); } };
  /* реклама кончилась: клавиша заполнена. Если песня пошла сама, клавиша гаснет раньше, чем появится «Нажми». */
  function ringFull() {
    if (!ring.el || ring.el.classList.contains('full')) return;
    var f = ring.el; cancelAnimationFrame(ring.raf); f.classList.add('full'); f.style.height = '100%'; els.play.style.setProperty('--g', '1');
    var l = document.createElement('i'); l.className = 'adflash'; els.play.appendChild(l);
    if (state.callme) ringPress();
    else setTimeout(function () { if (ring.el === f && !state.ad) ringPress(); }, 900);
  }
  function ringPress() {
    var t = els.play.querySelector('.adtx');
    if (t && t.textContent !== 'Нажми') { t.textContent = 'Нажми'; els.play.classList.add('adpress'); }
  }
  function ringOff() {
    cancelAnimationFrame(ring.raf);
    if (!ring.el) return;
    ring.el = null; els.play.classList.add('adoff'); ring.cool = setTimeout(ringClear, 1100);
    render();
  }
  /* ---------- кассета живёт: плёнка перематывается с левой катушки на правую за MAX_SECONDS,
     катушка с меньшим рулоном крутится быстрее, разгон и остановка плавные, корпус чуть дрожит ---------- */
  var reels = (function () {
    var rL = $('reelL'), rR = $('reelR'), pL = $('packL'), pR = $('packR'), cas = $('cassette');
    if (!rL || !rR || !pL || !pR) return null;
    var calm = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
    var v = 0, pos = 0, shown = -1, aL = 0, aR = 0, beat = 0, last = 0, raf = 0, sim = null;
    function radius(p) { return Math.sqrt(441 + (3364 - 441) * p); }   /* 21…58: площадь рулона растёт равномерно, как у настоящей плёнки */
    function pack(g, cx, r) {
      g.setAttribute('transform', 'translate(' + cx + ',26)');
      g.querySelector('.z').setAttribute('r', r.toFixed(2));
      [].forEach.call(g.querySelectorAll('.n'), function (c, i) { c.setAttribute('r', (19 + (r - 19) * (i + 1) / 8.5).toFixed(2)); });
      var x = r * 0.5, y = r * 0.87, f = function (n) { return n.toFixed(1); };
      g.querySelector('.s').setAttribute('d', 'M0 0L' + f(x - r * 0.22) + ' ' + f(-y - r * 0.05) + 'L' + f(x + r * 0.12) + ' ' + f(-y + r * 0.1) + 'ZM0 0L' + f(-x + r * 0.22) + ' ' + f(y + r * 0.05) + 'L' + f(-x - r * 0.12) + ' ' + f(y - r * 0.1) + 'Z');
    }
    function target() {
      if (sim != null) return sim;
      if (state.rewinding) return 0;
      if (!state.playing) return state.callme ? pos : 0;
      var t = elapsed() / MAX_SECONDS;
      return t > 0 ? Math.min(1, t) : 0;   /* заодно отсекает NaN */
    }
    function step(now) {
      raf = 0;
      var dt = Math.min(0.05, Math.max(0, (now - last) / 1000)), tg = target(), run = state.playing && !state.ad, goal, k; last = now;
      if (state.rewinding) { goal = -7; k = 6; }
      else if (run) { goal = 1; k = 3; }
      else if (Math.abs(v) < 0.05 && pos > tg + 0.004 || v < -0.05 && pos > tg + 0.004) { goal = -5; k = 6; }   /* после «Стоп» плёнка сама возвращается в начало */
      else { goal = 0; k = v < 0 ? 9 : 2.5; }
      v += (goal - v) * Math.min(1, dt * k); if (Math.abs(goal - v) < 0.01) v = goal;
      if (state.scanning) pos = tg;
      else if (tg > pos || v < 0 || run) { pos += (tg - pos) * Math.min(1, dt * 5); if (Math.abs(tg - pos) < 0.0004) pos = tg; }
      var l = radius(1 - pos), r = radius(pos);
      if (Math.abs(pos - shown) > 0.001 || (pos === tg && pos !== shown)) { shown = pos; pack(pL, 26, l); pack(pR, 150, r); }
      aL = (aL + dt * v * 150 * 36 / l) % 360; aR = (aR + dt * v * 150 * 36 / r) % 360;
      rL.style.transform = 'rotate(' + aL.toFixed(2) + 'deg)'; rR.style.transform = 'rotate(' + aR.toFixed(2) + 'deg)';
      if (cas && !calm) {   /* отдельное свойство translate: не мешает анимациям вставки и выброса кассеты */
        var s = Math.max(0, Math.min(1, v)); beat = (beat + dt / 0.46) % 2;
        cas.style.translate = s > 0.02 ? (0.35 * s * Math.sin(beat * Math.PI)).toFixed(2) + 'px ' + (0.8 * s * Math.max(0, Math.sin(beat * 2 * Math.PI))).toFixed(2) + 'px' : '';
      }
      if (run || state.rewinding || v !== 0 || pos > tg + 0.004) kick();
    }
    function kick() { if (raf) return; raf = requestAnimationFrame(function (n) { if (n - last > 200) last = n; step(n); }); }
    pack(pL, 26, radius(1)); pack(pR, 150, radius(0));
    return { kick: kick, get: function () { return { v: v, pos: pos, aL: aL, aR: aR }; }, sim: function (p) { sim = p; kick(); } };
  })();
  if (DEBUG) window.HSReels = { get: function () { return reels.get(); }, sim: reels.sim, set: function (o) { for (var i in o) state[i] = o[i]; render(); } };

  function stopTick() { clearInterval(tickTimer); tickTimer = null; }
  function adOff() { clearInterval(YTA.adIv); if (YTA.adMode) { YTA.adMode = false; try { YTA.player.unMute(); YTA.player.setVolume(100); } catch (e) {} } state.ad = false; ringOff(); }

  function keepAwake(on) {
    try {
      if (on && 'wakeLock' in navigator && !wakeLock) {
        navigator.wakeLock.request('screen').then(function (l) { wakeLock = l; l.addEventListener('release', function () { wakeLock = null; }); }).catch(function () {});
      } else if (!on && wakeLock && !party.on) { wakeLock.release(); wakeLock = null; }
    } catch (e) {}
  }

  function ready() {
    if (!song) { say('Сначала отсканируйте карту', 2500); return false; }
    if (!cur || !cur.ready) { say('Кассета загружается…', 2000); return false; }
    return true;
  }

  /* ---------- клавиши ---------- */
  /* касания, от которых плеер RUTUBE «просыпается» (пока песни нет): «Пропустить», камера, меню, табличка */
  document.addEventListener('click', function (e) {
    var intro = $('intro');
    if (intro && !intro.hidden && !(e.target.closest && e.target.closest('#introSkip'))) return;
    RT.wake();
  }, true);
  setTimeout(function () { RT.preload(); }, 1500);

  function canPause() { return !party.on && state.playing && !!state.progress && !state.callme && !state.ad && !state.rewinding; }
  /* пауза: место в песне сохраняется, следующее нажатие продолжает с него */
  function doPause() {
    sfx('stop'); tape(false); haltUntil = Date.now() + 5000; RT.auto = false;
    clearTimeout(autoTimer); clearTimeout(watchTimer); clearTimeout(callTimer);
    try { cur.pause(); } catch (e) {}
    state.playing = false; state.paused = true; state.progress = false; stopTick(); keepAwake(false); render();
  }

  function doPlay() {
    if (state.scanning) closeScan();
    if (!ready()) return;
    sfx('play');
    if (!state.playing) tape(true);
    clearTimeout(rewindTimer); state.rewinding = false;
    if (elapsed() >= MAX_SECONDS) cur.seek(startAt());
    state.paused = false; haltUntil = 0; cur.play(); watchStart();
    state.playing = true; render();
  }

  function doStop(quiet) {
    adOff(); haltUntil = Date.now() + 5000; RT.auto = false;
    state.callme = false; clearTimeout(callTimer);
    if (quiet !== true) sfx('stop');
    tape(false); clearTimeout(autoTimer); clearTimeout(watchTimer);
    clearTimeout(rewindTimer);
    state.playing = false; state.rewinding = false; state.paused = false; render(); stopTick(); keepAwake(false);
    if (cur && cur.ready) { cur.pause(); cur.seek(startAt()); }
    els.time.textContent = '0:00';
  }

  function doRewind() {
    if (radio.on) { if (!radio.tuning) { sfx('play'); radioNext(); } return; }   /* в радио эта клавиша — «Дальше» */
    if (state.scanning) closeScan();
    if (!ready()) return;
    clearTimeout(rewindTimer);
    tape(false); sfx('rewind');
    cur.pause(); cur.seek(startAt());
    state.playing = false; state.rewinding = true; state.paused = false; render(); stopTick();
    els.time.textContent = '0:00';
    rewindTimer = setTimeout(function () {
      state.rewinding = false;
      haltUntil = 0; cur.play();
      render();
    }, REWIND_MS);
  }

  function doAlt() {
    if (!song) { say('Сначала отсканируйте карту', 2500); return; }
    var total = song.sources ? song.sources.length : 0;
    if (total < 2) { say('Другого источника для этой карты нет', 2500); return; }
    doStop(true);
    srcIdx = (srcIdx + 1) % total;
    activate(false);
    say('Источник: ' + srcName(source()) + '. Нажмите «Пуск»', 2500);
  }
  function revealOn(e) { if (e) e.preventDefault(); if (!song || state.scanning) return; deck.classList.add('revealed'); els.reveal.classList.add('down'); }
  function revealOff() { clearTimeout(showT); deck.classList.remove('revealed'); els.reveal.classList.remove('down'); }
  /* клавиша ответа: держишь — ответ виден, пока держишь; коротко нажал — виден 4 секунды; нажал ещё раз — спрятался */
  var showT = null, showAt = 0, SHOW_MS = 4000;
  function revealDown(e) {
    if (deck.classList.contains('revealed')) { if (e) e.preventDefault(); showAt = 0; revealOff(); return; }
    revealOn(e); showAt = deck.classList.contains('revealed') ? Date.now() : 0;
  }
  function revealUp() {
    if (!showAt) return; var held = Date.now() - showAt; showAt = 0;
    if (held > 400) { revealOff(); return; }
    els.reveal.classList.remove('down'); clearTimeout(showT); showT = setTimeout(revealOff, SHOW_MS);
  }

  /* Нажатие клавиш видно и на телефоне: класс press держится, пока палец на клавише,
     и не меньше 140 мс, чтобы короткое касание тоже было заметно. */
  Array.prototype.forEach.call(document.querySelectorAll('.key'), function (k) {
    var t0 = 0, tm = null;
    k.addEventListener('pointerdown', function () { clearTimeout(tm); t0 = Date.now(); k.classList.add('press'); });
    ['pointerup', 'pointercancel', 'pointerleave'].forEach(function (ev) {
      k.addEventListener(ev, function () {
        clearTimeout(tm); tm = setTimeout(function () { k.classList.remove('press'); }, Math.max(0, 140 - (Date.now() - t0)));
      });
    });
  });

  /* в игре на телефонах «Пуск» и «Стоп» — одна клавиша */
  els.play.addEventListener('click', function () { if (party.on && state.playing && state.progress && !state.callme && !state.ad) doStop(); else if (canPause()) doPause(); else doPlay(); });
  els.stop.addEventListener('click', doStop);
  els.rewind.addEventListener('click', doRewind);
  els.alt.addEventListener('click', doAlt);
  els.scan.addEventListener('click', function () { state.scanning ? closeScan() : openScan(); });
  els.reveal.addEventListener('pointerdown', revealDown);
  els.reveal.addEventListener('click', function (e) { if (e.detail === 0) { revealDown(); revealUp(); } });   /* с клавиатуры */
  ['pointerup', 'pointercancel', 'pointerleave'].forEach(function (ev) { els.reveal.addEventListener(ev, revealUp); });
  els.reveal.addEventListener('contextmenu', function (e) { e.preventDefault(); });
  document.addEventListener('keydown', function (e) { if (e.code === 'KeyA' && !e.repeat && !party.on) revealOn(); });
  document.addEventListener('keyup', function (e) { if (e.code === 'KeyA' && !party.on) revealOff(); });

  /* ---------- сканер QR ---------- */
  var stream = null, scanLoop = null, canvas = document.createElement('canvas'), ctx = canvas.getContext('2d', { willReadFrequently: true });
  var detector = null;
  try { if ('BarcodeDetector' in window) detector = new BarcodeDetector({ formats: ['qr_code'] }); } catch (e) { detector = null; }

  function openScan() {
    if (radio.on) setRadio(false, true);
    doStop(true); revealOff();
    YTA.unlock();
    sfx('eject'); clearTimeout(camSfxTimer); camSfxTimer = setTimeout(function () { if (state.scanning) sfx('camera'); }, 1150);
    state.scanning = true; render();
    els.camHint.textContent = 'Наведите камеру на QR-код';
    if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
      els.camHint.textContent = 'Камера недоступна в этом браузере'; return;
    }
    navigator.mediaDevices.getUserMedia({ video: { facingMode: { ideal: 'environment' } }, audio: false })
      .then(function (s) {
        if (!state.scanning) { s.getTracks().forEach(function (t) { t.stop(); }); return; }
        stream = s; els.camVideo.srcObject = s;
        var p = els.camVideo.play(); if (p && p.catch) p.catch(function () {});
        scanLoop = setTimeout(scanFrame, 300);
      })
      .catch(function () { els.camHint.textContent = 'Нет доступа к камере. Разрешите его в браузере'; });
  }

  function closeScan(found) {
    clearTimeout(scanLoop); scanLoop = null;
    clearTimeout(camSfxTimer); sfx('insert');
    if (stream) { stream.getTracks().forEach(function (t) { t.stop(); }); stream = null; }
    els.camVideo.srcObject = null;
    state.scanning = false; render();
    els.cassette.classList.remove('insert'); void els.cassette.offsetWidth; els.cassette.classList.add('insert');
  }

  function handleText(text) {
    var own = window.HSCodec && HSCodec.fromText(text);
    var code = own ? null : codeFromText(text);
    var s = ytFirst(own) || (code && findSong(code));
    if (!s) { els.camHint.textContent = 'Эта карта не из колоды'; return false; }
    closeScan(true);
    var q = own ? '?k=' + String(text).match(/[?&]k=([0-9A-Za-z_-]+)/)[1] : '?c=' + encodeURIComponent(s.code);
    try { history.replaceState(null, '', q + (DEBUG ? '&debug=1' : '')); } catch (e) {}
    log('scan: ' + s.code); showSong(s, true);
    return true;
  }

  function scanFrame() {
    if (!state.scanning || !stream) return;
    var v = els.camVideo;
    if (v.readyState < 2 || !v.videoWidth) { scanLoop = setTimeout(scanFrame, 200); return; }
    if (detector) {
      detector.detect(v).then(function (codes) {
        if (codes && codes.length && handleText(codes[0].rawValue)) return;
        scanLoop = setTimeout(scanFrame, 150);
      }).catch(function () { detector = null; scanLoop = setTimeout(scanFrame, 150); });
      return;
    }
    var w = 480, h = Math.round(v.videoHeight * w / v.videoWidth);
    canvas.width = w; canvas.height = h;
    ctx.drawImage(v, 0, 0, w, h);
    var r = null;
    try { r = window.jsQR(ctx.getImageData(0, 0, w, h).data, w, h, { inversionAttempts: 'dontInvert' }); } catch (e) {}
    if (r && r.data && handleText(r.data)) return;
    scanLoop = setTimeout(scanFrame, 150);
  }


  /* ---------- режим радио: нажатие на табличку HITSTAR RUS ----------
     Песни выбранной колоды идут подряд вперемешку, карты сканировать не нужно.
     Год и исполнитель спрятаны до кнопки ответа. Между песнями — шорох настройки. */
  var badgeEl = $('badge'), modeEl = $('lcdMode');
  var actx = null;
  function noise(ms) {
    try {
      actx = actx || new (window.AudioContext || window.webkitAudioContext)();
      if (actx.state === 'suspended') actx.resume();
      var n = Math.floor(actx.sampleRate * ms / 1000), b = actx.createBuffer(1, n, actx.sampleRate), d = b.getChannelData(0);
      for (var i = 0; i < n; i++) d[i] = (Math.random() * 2 - 1) * Math.sin(i / n * Math.PI) * (0.6 + 0.4 * Math.sin(i / 900));
      var src = actx.createBufferSource(); src.buffer = b;
      var f = actx.createBiquadFilter(); f.type = 'bandpass'; f.Q.value = 0.8;
      f.frequency.setValueAtTime(600, actx.currentTime); f.frequency.linearRampToValueAtTime(2600, actx.currentTime + ms / 1000);
      var g = actx.createGain(); g.gain.value = 0.22;
      src.connect(f); f.connect(g); g.connect(actx.destination); src.start();
    } catch (e) {}
  }
  function radioSongs() {
    if (radio.year) return radio.year.songs();
    var d = window.HSDeckMenu && HSDeckMenu.current();
    var nm = d ? [d.name, d.short] : ['100 лет хитов'];
    var list = songs.filter(function (s) { return nm.indexOf(s.deck) >= 0 && s.sources && s.sources.length; });
    return list.length ? list : songs.filter(function (s) { return s.sources && s.sources.length; });
  }
  function radioNext() {
    if (!radio.on || radio.tuning) return;
    radio.tuning = true; clearTimeout(radio.timer);
    if (cur && cur.ready) { try { cur.pause(); } catch (e) {} }
    stopTick(); tape(false); revealOff();
    if (!radio.queue.length) {
      radio.queue = radioSongs().slice();
      for (var i = radio.queue.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = radio.queue[i]; radio.queue[i] = radio.queue[j]; radio.queue[j] = t; }
      if (song && radio.queue.length > 1 && radio.queue[radio.queue.length - 1] === song) radio.queue.unshift(radio.queue.pop());
    }
    var next = radio.queue.pop();
    /* «настройка» приёмника: шорох и бегущая частота */
    if (radio.year) radio.year.tuning(); else noise(900);
    var f0 = 87.5 + Math.random() * 20, steps = 7, k = 0;
    var spin = setInterval(function () {
      k++; radio.freq = (87.5 + Math.random() * 20.5).toFixed(1); render();
      if (k >= steps) { clearInterval(spin); radio.freq = f0.toFixed(1); render(); }
    }, 110);
    radio.timer = setTimeout(function () { radio.tuning = false; if (radio.on && next) showSong(next, true); }, 850);
  }
  function setRadio(on, quiet) {
    if (radio.year) radio.year.close(true);
    radio.on = on;
    badgeEl.classList.toggle('pressed', on);
    badgeEl.setAttribute('aria-pressed', on ? 'true' : 'false');
    deck.classList.toggle('radio-on', on);
    els.rewind.setAttribute('aria-label', on ? 'Дальше: следующая песня' : 'Повтор');
    modeEl.innerHTML = on ? '<i></i>Радио' : 'Игра';
    clearTimeout(radio.timer); radio.tuning = false;
    if (window.HSYears) HSYears.radio(on);
    if (on) {
      if (state.scanning) closeScan();
      YTA.unlock();
      radio.queue = [];
      say('Радио: песни колоды подряд. Свой год — нажмите на экранчик', 4500);
      radioNext();
    } else {
      doStop(true); render();
      if (!quiet) say('Режим игры', 2000);
    }
  }
  function toggleRadio() { if (party.on) return; sfx('stop'); setRadio(!radio.on); }
  badgeEl.addEventListener('click', toggleRadio);
  badgeEl.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); toggleRadio(); } });

  /* ---------- смена вида кассеты при выборе колоды ---------- */
  var swapTimer = null;
  var LOOKS = ['kino', 'tv', 'neon', 'rock', 'pop', 'bazar', 'post', 'joke', 'world', 'pixel', 'castle'];
  function applyLook(look) { LOOKS.forEach(function (l) { deck.classList.toggle(l, l === look); }); }
  function currentLook() { var c = 'classic'; LOOKS.forEach(function (l) { if (deck.classList.contains(l)) c = l; }); return c; }
  function setLook(look, animate) {
    look = look || 'classic';
    if (currentLook() === look && !els.cassette.classList.contains('swapOut')) return;
    clearTimeout(swapTimer);
    if (!animate || state.scanning) { els.cassette.classList.remove('swapOut'); applyLook(look); return; }
    sfx('eject');
    els.cassette.classList.remove('insert'); els.cassette.classList.add('swapOut');
    swapTimer = setTimeout(function () {
      applyLook(look);
      els.cassette.classList.remove('swapOut'); void els.cassette.offsetWidth;
      els.cassette.classList.add('insert'); sfx('insert');
    }, 1150);
  }


  /* ---------- видео-подсказка «Как играть» ---------- */
  (function () {
    var box = $('intro'), v = $('introVid'), skip = $('introSkip'), snd = $('introSnd'), help = $('helpGo');
    if (!box || !v) return;
    var KEY = 'hs-intro-seen', timer = null;
    /* волна снизу вверх: клавиши по очереди приподнимаются к зрителю, чтобы глаз пробежал по всему плееру */
    function wave() {
      var d = $('deck'), keys = document.querySelectorAll('.keys'); if (!d) return;
      var rows = [[].slice.call(keys[1] ? keys[1].children : []), [].slice.call(keys[0] ? keys[0].children : []),
        [document.querySelector('.grille')], [$('cassette')], [$('pdfKey'), $('badge'), document.querySelector('.lcd')]];
      var all = [];
      rows.forEach(function (r, i) { r.forEach(function (el, k) {
        if (!el) return; el.classList.add('wv'); if (i === 2 || i === 3) el.classList.add('big');
        el.style.setProperty('--d', (i * 0.2 + k * 0.07) + 's'); all.push(el);
      }); });
      d.classList.remove('wave'); void d.offsetWidth; d.classList.add('wave');
      setTimeout(function () { d.classList.remove('wave'); all.forEach(function (el) { el.classList.remove('wv', 'big'); }); }, 2200);
    }
    var VID = 'hs-video-2';   /* новое видео показываем на устройстве один раз, потом оно в меню */
    function seen() { try { sessionStorage.setItem(KEY, '1'); localStorage.setItem(VID, '1'); } catch (e) {} }
    function close() {
      seen(); if (box.hidden) return;
      box.classList.add('out'); try { v.pause(); } catch (e) {}
      if (!document.querySelector('.pt-ask')) setTimeout(wave, 350);
      clearTimeout(timer); timer = setTimeout(function () { box.hidden = true; box.classList.remove('out'); }, 520);
    }
    function play(sound) {
      v.muted = !sound; snd.hidden = sound;
      try { v.currentTime = 0; } catch (e) {}
      var p = v.play(); if (p && p.catch) p.catch(function (e) { if (sound) play(false); else if (e && e.name === 'NotAllowedError') close(); });
    }
    function show(sound) {
      clearTimeout(timer); box.classList.remove('out'); box.hidden = false; play(sound);
      /* медленный интернет: видео не пошло за 7 секунд — не держим человека на чёрном экране */
      if (!sound) timer = setTimeout(function () { if (!box.hidden && v.currentTime < 0.1) close(); }, 7000);
      if (window.hsCount) window.hsCount('intro', sound ? 'Подсказка из меню' : 'Подсказка при первом открытии');
    }
    v.addEventListener('ended', close);
    v.addEventListener('error', close);
    skip.addEventListener('click', function (e) { e.stopPropagation(); close(); });
    function unmute(e) { e.stopPropagation(); if (v.muted) play(true); }
    snd.addEventListener('click', unmute);
    v.addEventListener('click', unmute);
    if (help) help.addEventListener('click', function (e) {
      e.preventDefault(); e.stopPropagation();
      var m = $('pdfMenu'), k = $('pdfKey');
      if (m) m.hidden = true;
      if (k) { k.classList.remove('down'); k.setAttribute('aria-expanded', 'false'); }
      show(true);
    });
    /* при каждом открытии приложения (один раз за сеанс), но не если открыли по ссылке с карты */
    var first = true;
    try { first = !sessionStorage.getItem(KEY); } catch (e) {}
    var fromCard = (window.HSCodec && HSCodec.fromText(location.search)) || codeFromText(location.search);
    window.HSIntro = function (sound) {
      var old = false; try { old = !!localStorage.getItem(VID); } catch (e) {}
      if (first && !old) { first = false; show(sound); return true; }
      return false;
    };
    window.HSWave = function () { setTimeout(wave, 300); };
    /* самое первое открытие: видео про оба способа, под ним уже ждёт вопрос «Как играем?» */
    window.HSAsk = first && !fromCard && !/[?&](nointro=1|zvuk=)/.test(location.search);
  })();

  /* ---------- карты для печати (PDF) ---------- */
  (function () {
    var key = $('pdfKey'), menu = $('pdfMenu'), list = $('pdfList'), go = $('pdfGo'),
        toast = $('dlToast'), ttl = $('dlTitle');
    if (!key) return;
    var decks = [], pick = null, doneTimer = null;
    /* открыта карта — в меню отмечена её колода */
    function syncTo(s) {
      var nm = s.deck || '';
      decks.some(function (x) { if (x.name === nm || x.short === nm) { pick = x; return true; } return false; });
      if (decks.length) draw();
    }
    /* карта ещё не открыта — на кнопке название выбранной колоды */
    function keyName(d) {
      if (song || !d) return;
      var t = d.short || d.name;
      els.cardInfo.innerHTML = '<div></div><div></div>';
      els.cardInfo.children[0].textContent = t;
      els.cardInfo.children[0].style.fontSize = t.length > 11 ? '8.5px' : '';
    }
    function choose(d, still) { pick = d; draw(); try { localStorage.setItem('hitstar-deck', d.id); } catch (e) {} setLook(d.look, !still); keyName(d); }
    window.HSDeckMenu = { sync: syncTo, current: function () { return pick; }, list: function () { return decks.filter(function (d) { return d.ready; }); }, choose: choose, close: function () { open(false); } };
    function draw() {
      list.innerHTML = '';
      decks.forEach(function (d) {
        var b = document.createElement('button');
        b.type = 'button'; b.className = 'pm-item'; b.setAttribute('role', 'radio');
        b.setAttribute('aria-checked', d === pick ? 'true' : 'false');
        if (!d.ready) b.disabled = true;
        var rd = new Image(); rd.className = 'th'; rd.alt = ''; rd.width = 78; rd.height = 49; rd.src = 'assets/covers/' + (d.look || 'classic') + '.webp?v=' + BUILD;
        var tx = document.createElement('span');
        var nm = document.createElement('b'); nm.textContent = d.name;
        var inf = document.createElement('small'); inf.textContent = d.ready ? (d.info || '') : 'в работе';
        tx.appendChild(nm); tx.appendChild(inf); b.appendChild(rd); b.appendChild(tx);
        b.addEventListener('click', function () {
          var changed = pick !== d; pick = d; draw();
          if (changed) {
            try { localStorage.setItem('hitstar-deck', d.id); } catch (e) {}
            setLook(d.look, true); keyName(d);
            if (radio.year) radio.year.close(true);
            if (radio.on) { radio.queue = []; radio.tuning = false; clearTimeout(radio.timer); radioNext(); }
          }
        });
        list.appendChild(b);
      });
    }
    /* PDF заранее загружаем в память: тогда телефон сохраняет его как файл, а не открывает просмотр */
    var blobs = {};
    function getBlob(d) {
      if (!blobs[d.pdf]) blobs[d.pdf] = fetch(d.pdf).then(function (r) { if (!r.ok) throw 0; return r.blob(); })
        .then(function (b) { return new Blob([b], { type: 'application/octet-stream' }); })
        .catch(function (e) { delete blobs[d.pdf]; throw e; });
      return blobs[d.pdf];
    }
    var isIOS = /iP(hone|ad|od)/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
    function open(v) {
      if (v && pick && pick.ready) getBlob(pick).catch(function () {});
      menu.hidden = !v; key.classList.toggle('down', v);
      if (v) {   /* на невысоком экране меню не помещается целиком: прокручиваем его */
        menu.classList.remove('long'); menu.style.maxHeight = ''; var r = menu.getBoundingClientRect(), room = window.innerHeight - 8 - r.top;
        if (r.height > room) { menu.style.maxHeight = Math.floor(room * menu.offsetHeight / r.height) + 'px'; menu.classList.add('long'); menu.scrollTop = 0; }
      }
      key.setAttribute('aria-expanded', v ? 'true' : 'false');
    }
    key.addEventListener('click', function (e) { e.stopPropagation(); if (!key.classList.contains('done')) open(menu.hidden); });
    menu.addEventListener('click', function (e) { e.stopPropagation(); });
    document.addEventListener('click', function () { if (!menu.hidden) open(false); });
    go.addEventListener('click', function () {
      if (!pick || !pick.ready) return;
      var d = pick, name = d.pdf.split('/').pop();
      open(false);
      getBlob(d).then(function (blob) {
        var file = null;
        try { file = new File([blob], name, { type: 'application/pdf' }); } catch (e) {}
        /* iPhone: системное меню «Поделиться» → «Сохранить в Файлы» */
        if (isIOS && file && navigator.canShare && navigator.canShare({ files: [file] })) {
          return navigator.share({ files: [file], title: d.name }).catch(function () {});
        }
        var url = URL.createObjectURL(blob), a = document.createElement('a');
        a.href = url; a.download = name;
        document.body.appendChild(a); a.click(); a.remove();
        setTimeout(function () { URL.revokeObjectURL(url); }, 60000);
      }).catch(function () {
        var a = document.createElement('a');
        a.href = d.pdf; a.download = name;
        document.body.appendChild(a); a.click(); a.remove();
      });
      if (window.hsCount) hsCount('skachan-pdf', 'Скачан PDF: ' + d.name);
      ttl.textContent = d.name + ' — PDF скачивается';
      key.classList.add('down', 'done'); toast.classList.add('on');
      clearTimeout(doneTimer);
      doneTimer = setTimeout(function () { toast.classList.remove('on'); key.classList.remove('down', 'done'); }, 3500);
    });
    fetch('data/decks.json', { cache: 'no-cache' }).then(function (r) { return r.json(); }).then(function (d) {
      decks = d.decks || [];
      var saved = null; try { saved = localStorage.getItem('hitstar-deck'); } catch (e) {}
      decks.some(function (x) { if (x.ready && x.id === saved) { pick = x; return true; } return false; });
      if (!pick) decks.some(function (x) { if (x.ready) { pick = x; return true; } return false; });
      if (song) syncTo(song); else if (pick) { setLook(pick.look, false); keyName(pick); }
      draw();
    }).catch(function () {});
  })();


  /* ---------- «Пройдено»: сколько игр сыграно (GoatCounter, обновляется раз в ~4 часа) ---------- */
  var playedBase = null, playedPlus = 0;
  function playedShow() {
    var el = $('playedN'); if (!el) return;
    if (playedBase === null) { el.textContent = playedPlus ? String(playedPlus) : '—'; return; }
    el.textContent = String(playedBase + playedPlus).replace(/\B(?=(\d{3})+(?!\d))/g, '\u00a0');
  }
  function playedMine() { playedPlus = 1; playedShow(); }
  fetch('https://vinograddd.goatcounter.com/counter/' + encodeURIComponent('igra-pesnya') + '.json', { cache: 'no-cache' })
    .then(function (r) { if (r.status === 404) return { count: '0' }; if (!r.ok) throw 0; return r.json(); })
    .then(function (d) { var n = parseInt(String(d.count || '0').replace(/\D/g, ''), 10); playedBase = isNaN(n) ? 0 : n; playedShow(); })
    .catch(function () { playedShow(); });

  /* ---------- для «Машины времени» (js/radio-years.js) ---------- */
  window.HSRadio = {
    state: radio, songs: function () { return songs.filter(function (s) { return s.sources && s.sources.length; }); },
    next: function () { radio.queue = []; radio.tuning = false; clearTimeout(radio.timer); radioNext(); },
    /* крутят колесо: песня смолкает сразу */
    hush: function () { clearTimeout(radio.timer); radio.tuning = false; doStop(true); },
    /* назад к обычному радио: песни забыли, вид кассеты — по выбранной колоде */
    forget: function () { song = null; var d = window.HSDeckMenu && HSDeckMenu.current(); if (d) HSDeckMenu.choose(d, true); }
  };

  /* ---------- для игры на телефонах (js/party-host.js) ---------- */
  var songsReady, songsLoaded = new Promise(function (ok) { songsReady = ok; });
  window.HSPlayer = {
    party: party, state: state, loaded: songsLoaded, sfx: sfx,
    songsOf: function (d) { var nm = [d.name, d.short]; return songs.filter(function (s) { return nm.indexOf(s.deck) >= 0 && s.sources && s.sources.length; }); },
    play: function (s, auto) { deck.classList.remove('revealed'); showSong(s, auto); }, find: findSong, pause: doPause, unlock: function () { RT.wake(); YTA.unlock(); },   /* find, pause, unlock — для js/party-sound.js */
    stop: function () { doStop(true); }, start: doPlay, alt: doAlt, render: render, awake: function (on) { keepAwake(on); },
    hasAlt: function () { return !!(song && song.sources && song.sources.length > 1); },
    reveal: function (on) { deck.classList.toggle('revealed', !!on); },
    enter: function () { if (state.scanning) closeScan(); if (radio.on) setRadio(false, true); doStop(true); revealOff(); party.on = true; song = null; render(); },
    leave: function () { doStop(true); revealOff(); party.on = false; party.n = 0; song = null; keepAwake(false); render(); if (window.HSDeckMenu && HSDeckMenu.current()) HSDeckMenu.choose(HSDeckMenu.current()); say('Нажмите кнопку камеры и отсканируйте карту'); }
  };

  /* ---------- старт ---------- */
  render();
  /* все колоды: у каждой свой файл; песня помнит, из какой она колоды */
  var DECK_FILES = ['data/songs.json', 'data/songs-2.json','data/songs-4.json','data/songs-5.json','data/songs-6.json','data/songs-7.json','data/songs-8.json','data/songs-9.json','data/songs-10.json','data/songs-11.json','data/songs-12.json'];
  Promise.all(DECK_FILES.map(function (f, i) {
    return fetch(f, { cache: 'no-cache' }).then(function (r) { if (!r.ok) throw 0; return r.json(); })
      .catch(function (e) { if (i === 0) throw e; return { songs: [] }; });
  }))
    .then(function (list) {
      var d = list[0]; deckName = d.deck || '';
      songs = [];
      list.forEach(function (x) { (x.songs || []).forEach(function (s) { if (!s.deck && (x.deck_short || x.deck)) s.deck = x.deck_short || x.deck; if (!s.look && x.look) s.look = x.look; songs.push(ytFirst(s)); }); });
      songsReady();
      var own = window.HSCodec && HSCodec.fromText(location.search);
      var code = own ? null : codeFromText(location.search);
      var s = ytFirst(own) || (code && findSong(code));
      if (s) { showSong(s); say('Нажмите «Пуск»', 3000); }
      else if (code) { say('Карта не найдена. Нажмите кнопку камеры'); idleOk = true; render(); }
      else { say('Нажмите кнопку камеры и отсканируйте карту'); idleOk = true; render(); }
      idleOk = true;
      if (!s || cur !== YTA) {
        /* Заранее готовим плеер YouTube, чтобы после сканирования песня стартовала сразу */
        var first = null;
        songs.some(function (x) { return (x.sources || []).some(function (y) { if (y.type === 'youtube') { first = y.id; return true; } return false; }); });
        if (first) YTA.load(first, 0, false);
      }
    })
    .catch(function () { say('Не удалось загрузить список песен'); });
})();
