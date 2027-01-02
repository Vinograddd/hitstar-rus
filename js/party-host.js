/* Игра на телефонах: экран ведущего. Вопрос «Как играем?», создание игры, комната, песни, ответы, победа.
   Песни играет обычный плеер (window.HSPlayer из app.js), правила — party-core.js, связь — party-net.js. */
(function () {
  'use strict';
  var H = window.HSPlayer, C = window.HSParty, V = window.HSView, N = window.HSNet, esc = V.esc;
  if (!H || !C || !V || !N || /[?&]zvuk=/.test(location.search)) return;   /* zvuk — телефон играет музыку для телевизора: js/party-sound.js */
  /* Игра открыта для всех. Спрятать обратно: OPEN = false, тогда её видно только по ссылке с ?novoe=1. */
  var OPEN = true, see = OPEN;
  try { if (/[?&]novoe=1/.test(location.search)) localStorage.setItem('hs-novoe', '1'); see = OPEN || localStorage.getItem('hs-novoe') === '1'; } catch (e) {}
  if (!see) { if (window.HSAsk && window.HSIntro) HSIntro(false); return; }
  var deck = document.getElementById('deck'), panel = deck.querySelector('.panel'), bay = deck.querySelector('.bay'), keys = deck.querySelector('.keys'), menu = document.getElementById('pdfMenu');
  var STORE = 'hs-party', TKEY = 'hs-party-target', CKEY = 'hs-party-timer', ME = 'host', KEEP_MS = 6 * 3600 * 1000;
  var P = null, by = {}, scr = null, conn = null, target = 10, timer = 0, dialBox = null, mine = null, lost = null, sendT = null, shown = '', lastYear = null, qrLib = null, failed = false;
  try { target = +localStorage.getItem(TKEY) || 10; } catch (e) {} if (C.TARGETS.indexOf(target) < 0) target = 10;
  try { timer = +localStorage.getItem(CKEY) || 0; } catch (e) {} if (C.TIMERS.indexOf(timer) < 0) timer = 0;
  var SONGS_HINT = { 5: '4–5', 10: '9–13', 15: '14–23', 20: '19–36' };

  /* ---------- разметка ---------- */
  function add(html, where, ref) { var t = document.createElement('div'); t.innerHTML = html; var e = t.firstElementChild; ref.insertAdjacentElement(where, e); return e; }
  var main = add('<div class="pt-main" hidden></div>', 'afterend', bay);
  var alt = add('<button type="button" class="pt-key pt-only" hidden></button>', 'beforeend', keys);
  var go = add('<button type="button" class="pt-key y pt-only" hidden></button>', 'beforeend', keys);
  var bar = add('<div class="pt-net" role="status" hidden></div>', 'beforeend', panel);
  var sw = add('<div class="pt-sw" role="radiogroup" aria-label="Как играем"><button type="button" role="radio">Карты</button><button type="button" role="radio">Телефоны</button><button type="button">Телевизор</button></div>', 'afterbegin', menu);
  var extra = add('<div class="pt-menu"></div>', 'afterend', sw);
  extra.innerHTML = '<button type="button" class="pm-maker pm-help" data-a="qr"><span class="mi"><svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path fill="#1b1916" fill-rule="evenodd" d="M2 2h9v9H2zm2.500 2.500v4h4v-4zM13 2h9v9h-9zm2.500 2.500v4h4v-4zM2 13h9v9H2zm2.500 2.500v4h4v-4zM13 13h4v4h-4zM18 18h4v4h-4zM18 13h4v3h-4zM13 19h3v3h-3z"/></svg></span><span><b>QR-код для гостей</b><small>Если кто-то пришёл позже</small></span><span class="go" aria-hidden="true">›</span></button>' +
    '<button type="button" class="pm-maker pm-help" data-a="rules"><span class="mi"><b style="font-size:21px;letter-spacing:0;color:#1b1916">?</b></span><span><b>Правила</b><small>Игра на телефонах</small></span><span class="go" aria-hidden="true">›</span></button><a class="pm-maker pm-help tgGo" href="https://t.me/igorales" target="_blank" rel="noopener"><span class="mi"><svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M21.500 3.200L2.600 10.600c-.9.4-.9 1.300 0 1.600l4.700 1.500 1.900 5.700c.2.700 1 .9 1.500.3l2.600-2.500 4.600 3.400c.6.4 1.400.1 1.500-.7L22.700 4.200c.2-.8-.5-1.300-1.200-1zM9.300 13.900l8.300-6.100-6.400 7.100-.4 2.600z" fill="#2c2a27"/></svg></span><span><b>Обратная связь</b><small>Написать разработчику в Telegram</small></span><span class="go" aria-hidden="true">›</span></a>';
  function menuSync() { [].forEach.call(sw.children, function (b, i) { if (i > 1) return; var on = (i === 1) === H.party.on; b.classList.toggle('on', on); b.setAttribute('aria-checked', on ? 'true' : 'false'); }); extra.querySelector('[data-a=qr]').hidden = !(P && P.room); }
  sw.children[0].addEventListener('click', function () { if (!H.party.on) return; HSDeckMenu.close(); askLeave(); });
  sw.children[1].addEventListener('click', function () { if (H.party.on) return; HSDeckMenu.close(); phones(); });
  sw.children[2].addEventListener('click', function () { HSDeckMenu.close(); showTv(); });
  /* обратная связь: в сообщении сразу видно, из какой колоды и игры пишут */
  [].forEach.call(document.querySelectorAll('.tgGo'), function (l) { l.addEventListener('click', function () { var d = HSDeckMenu.current(); l.href = l.href.split('?')[0] + '?text=' + encodeURIComponent('Hitstar RUS' + (d ? ', колода «' + d.name + '»' : '') + (H.party.on ? ', игра на телефонах' : '') + ': '); }); });
  extra.addEventListener('click', function (e) { var b = e.target.closest('button'); if (!b) return; HSDeckMenu.close(); if (b.dataset.a === 'qr') qrDialog(); else rules(); });

  /* ---------- окошки ---------- */
  var box = null;
  function dialog(html, acts) {
    shut(); box = add('<div class="pt-dim"><div class="pt-dlg" role="dialog" aria-modal="true">' + html + '</div></div>', 'beforeend', panel);
    [].forEach.call(box.querySelectorAll('[data-a]'), function (b) { b.addEventListener('click', function () { var f = acts && acts[b.dataset.a]; if (f && f() === false) return; shut(b); }); });
    box.addEventListener('click', function (e) { if (e.target === box && box.querySelector('[data-a=no]')) shut(); });
    var f = box.querySelector('input') || box.querySelector('button'); if (f) try { f.focus({ preventScroll: true }); } catch (e) {}
    return box;
  }
  function shut(btn) { if (box && (!btn || box.contains(btn))) { box.remove(); box = null; } }
  function rules() {
    dialog('<h2>Правила</h2><ol><li>У каждого на шкале есть одна карта с годом.</li><li>Играет песня. Поставь на своём телефоне год, когда она вышла.</li><li>Угадал точно в год: 2 пункта.</li><li>Не точно, но верно выбрал место между своими картами: 1 пункт. За ошибку всего на один год тоже 1 пункт.</li><li>Промах: 0 пунктов.</li><li>Угаданная песня становится твоей картой на шкале.</li><li>Изменить отправленный ответ нельзя.</li><li>Кто первым наберёт нужное число пунктов, тот победил.</li></ol><div class="bt"><button type="button" data-a="no">Понятно</button></div>');
  }
  function url() { return new URL('igra/?' + P.room, location.href.split(/[?#]/)[0]).href; }
  function qrSvg(size) {
    if (!window.qrcode || !P || !P.room) return '<div class="pt-qr" style="width:' + size + 'px;height:' + size + 'px"></div>';
    var q = window.qrcode(0, 'M'); q.addData(url()); q.make(); var n = q.getModuleCount(), d = '';
    for (var r = 0; r < n; r++) for (var c = 0; c < n; c++) if (q.isDark(r, c)) d += 'M' + (c + 3) + ' ' + (r + 3) + 'h1v1h-1z';
    return '<svg class="pt-qr" width="' + size + '" height="' + size + '" viewBox="0 0 ' + (n + 6) + ' ' + (n + 6) + '" shape-rendering="crispEdges" role="img" aria-label="QR-код для входа в игру"><path d="' + d + '" fill="#000"/></svg>';
  }
  function loadQr() { if (qrLib || window.qrcode) return; qrLib = document.createElement('script'); qrLib.src = 'js/qrcode.js'; qrLib.onload = function () { shown = ''; render(); }; qrLib.onerror = function () { qrLib = null; }; document.head.appendChild(qrLib); }
  function qrDialog() { dialog('<h2>Вход для гостей</h2>' + qrSvg(240) + '<p style="margin-top:12px">Наведите камеру телефона.<br>Код игры: <b>' + esc(P.room) + '</b></p><div class="bt"><button type="button" data-a="no">Готово</button></div>'); }

  /* ---------- игра на телевизоре: подсказка, как её открыть ---------- */
  var TV = '<svg width="250" height="150" viewBox="0 0 250 150" role="img" aria-label="Телевизор"><path d="M78 134h94l10 10H68z" fill="#3b3b40"/><rect x="108" y="122" width="34" height="14" fill="#2a2a2e"/><rect x="14" y="4" width="222" height="122" rx="9" fill="#17171a" stroke="#8b8b92" stroke-width="2"/><rect x="21" y="11" width="208" height="106" rx="3" fill="#26231f"/><rect x="31" y="25" width="116" height="76" rx="6" fill="#1c2c5c" stroke="#d6ae4f" stroke-width="2"/><rect x="40" y="34" width="98" height="48" rx="3" fill="#f3ecdc"/><rect x="40" y="34" width="98" height="13" fill="#b8323a"/><rect x="54" y="52" width="70" height="24" rx="12" fill="#17171a"/><circle cx="68" cy="64" r="8" fill="#f3ecdc"/><circle cx="110" cy="64" r="8" fill="#f3ecdc"/><circle cx="68" cy="64" r="3.200" fill="#17171a"/><circle cx="110" cy="64" r="3.200" fill="#17171a"/><g fill="#141312"><rect x="157" y="25" width="62" height="16" rx="3"/><rect x="157" y="45" width="62" height="16" rx="3"/><rect x="157" y="65" width="62" height="16" rx="3"/><rect x="157" y="85" width="62" height="16" rx="3"/></g><g font-family="PT Sans Narrow" font-size="13" font-weight="700" text-anchor="middle" fill="#2a1d08"><rect x="188" y="27" width="28" height="12" rx="2" fill="#ffd34d"/><text x="202" y="37.500">1987</text><rect x="188" y="47" width="28" height="12" rx="2" fill="#a6e36e"/><text x="202" y="57.500">1985</text><rect x="188" y="67" width="28" height="12" rx="2" fill="#ff9c8a"/><text x="202" y="77.500">1999</text><rect x="188" y="87" width="28" height="12" rx="2" fill="#a6e36e"/><text x="202" y="97.500">1989</text></g><g fill="#c3b596"><rect x="161" y="31" width="20" height="4" rx="2"/><rect x="161" y="51" width="16" height="4" rx="2"/><rect x="161" y="71" width="22" height="4" rx="2"/><rect x="161" y="91" width="18" height="4" rx="2"/></g></svg>';
  function showTv() {
    var adr = new URL('tv', location.href.split(/[?#]/)[0]).href.replace(/^https?:\/\//, ''), i = adr.indexOf('/') + 1;
    var el = add('<div class="pt-ask pt-tv" role="dialog" aria-label="Игра на телевизоре"><h1>На телевизоре</h1>' + TV +
      '<ol><li><b>Откройте браузер на телевизоре</b><dl><dt>LG, Samsung</dt><dd>он уже встроен</dd><dt>Android TV</dt><dd>TV Bro из Google Play</dd><dt>Fire TV</dt><dd>Silk</dd></dl></li>' +
      '<li><b>Наберите адрес</b><span class="adr">' + esc(adr.slice(0, i)) + '<wbr>' + esc(adr.slice(i)) + '</span></li>' +
      '<li><b>Наведите камеру на код с экрана</b><span>Управление пультом, ответы на телефонах. Если телевизор не играет музыку, её сыграет телефон.</span></li></ol>' +
      '<div class="pt-sp"></div><a href="tv/">Открыть здесь, если это ноутбук у телевизора</a><button type="button" class="pt-key y">Понятно</button></div>', 'beforeend', panel);
    el.querySelector('button').addEventListener('click', function () { el.classList.add('out'); setTimeout(function () { el.remove(); }, 260); });
    if (window.hsCount) hsCount('rezhim-tv', 'На телевизоре: подсказка');
  }

  /* ---------- вопрос при открытии ---------- */
  var ask = null;
  function showAsk(saved) {
    ask = add('<div class="pt-ask" role="dialog" aria-label="Как играем?"><div class="badge"><div class="n">Hitstar RUS</div><div class="by">by Igor Ales</div></div><h1>Как играем?</h1>' +
      (saved ? '<button type="button" class="pt-key y cont" data-a="cont">Продолжить игру</button>' : '') +
      '<button type="button" class="mcard" data-a="cards"><svg width="262" height="158" viewBox="16 16 248 150" role="img" aria-label="Веер бумажных карт"><g transform="translate(140 196) rotate(-21) translate(-44.0 -176)"><rect x="1.500" y="3" width="88" height="124" rx="8" fill="#000" fill-opacity=".28"/><rect width="88" height="124" rx="8" fill="#fffdf6" stroke="#b9b09c" stroke-width="1"/><defs><pattern id="ptrub" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="10" height="10" fill="#b8202b"/><rect x="2" y="2" width="6" height="6" fill="none" stroke="#ffe9e2" stroke-width="1.300"/></pattern></defs><rect x="6" y="6" width="76" height="112" rx="4" fill="url(#ptrub)" stroke="#b8202b" stroke-width="2"/><circle cx="44" cy="62" r="17" fill="#fffdf6" stroke="#b8202b" stroke-width="2.500"/><g transform="translate(44 62.500) scale(1.500)"><path d="M0 6.500C-5 3-7 .5-7-2.300-7-4.600-5.300-6-3.500-6-2-6-.8-5.200 0-4 .8-5.200 2-6 3.500-6 5.300-6 7-4.600 7-2.300 7 .5 5 3 0 6.500z" fill="#c4242e"/></g></g><g transform="translate(140 196) rotate(21) translate(-44.0 -176)"><rect x="1.500" y="3" width="88" height="124" rx="8" fill="#000" fill-opacity=".28"/><rect width="88" height="124" rx="8" fill="#fffdf6" stroke="#b9b09c" stroke-width="1"/><g><text x="74" y="21" text-anchor="middle" font-size="19" font-weight="700" font-family="PT Sans Narrow" fill="#1b1916">A</text><g transform="translate(74 32)"><path d="M0-7C4-3 7-1 7 2 7 4 5.500 5.300 3.800 5.300 2.600 5.300 1.500 4.700.8 3.800L2.200 7.500H-2.200L-.8 3.800C-1.500 4.700-2.600 5.300-3.800 5.300-5.500 5.300-7 4-7 2-7-1-4-3 0-7z" fill="#1b1916"/></g></g><g transform="rotate(180 44.0 62.0)"><text x="74" y="21" text-anchor="middle" font-size="19" font-weight="700" font-family="PT Sans Narrow" fill="#1b1916">A</text><g transform="translate(74 32)"><path d="M0-7C4-3 7-1 7 2 7 4 5.500 5.300 3.800 5.300 2.600 5.300 1.500 4.700.8 3.800L2.200 7.500H-2.200L-.8 3.800C-1.500 4.700-2.600 5.300-3.800 5.300-5.500 5.300-7 4-7 2-7-1-4-3 0-7z" fill="#1b1916"/></g></g><g transform="translate(52 64) scale(2.5)"><path d="M0-7C4-3 7-1 7 2 7 4 5.500 5.300 3.800 5.300 2.600 5.300 1.500 4.700.8 3.800L2.200 7.500H-2.200L-.8 3.800C-1.500 4.700-2.600 5.300-3.800 5.300-5.500 5.300-7 4-7 2-7-1-4-3 0-7z" fill="#1b1916"/></g></g><g transform="translate(140 198) rotate(0) translate(-44.0 -176)"><rect x="1.500" y="3" width="88" height="124" rx="8" fill="#000" fill-opacity=".28"/><rect width="88" height="124" rx="8" fill="#fffdf6" stroke="#b9b09c" stroke-width="1"/><g><text x="13" y="21" text-anchor="middle" font-size="19" font-weight="700" font-family="PT Sans Narrow" fill="#c4242e"></text><g transform="translate(13 15)"><path d="M0 6.500C-5 3-7 .5-7-2.300-7-4.600-5.300-6-3.500-6-2-6-.8-5.200 0-4 .8-5.200 2-6 3.500-6 5.300-6 7-4.600 7-2.300 7 .5 5 3 0 6.500z" fill="#c4242e"/></g></g><g transform="rotate(180 44.0 62.0)"><text x="13" y="21" text-anchor="middle" font-size="19" font-weight="700" font-family="PT Sans Narrow" fill="#c4242e"></text><g transform="translate(13 15)"><path d="M0 6.500C-5 3-7 .5-7-2.300-7-4.600-5.300-6-3.500-6-2-6-.8-5.200 0-4 .8-5.200 2-6 3.500-6 5.300-6 7-4.600 7-2.300 7 .5 5 3 0 6.500z" fill="#c4242e"/></g></g><g fill="#1b1916" shape-rendering="crispEdges"><path transform="translate(17 35) scale(2.5714)" d="M0 0h1v1h-1zM1 0h1v1h-1zM2 0h1v1h-1zM3 0h1v1h-1zM4 0h1v1h-1zM5 0h1v1h-1zM6 0h1v1h-1zM8 0h1v1h-1zM10 0h1v1h-1zM11 0h1v1h-1zM12 0h1v1h-1zM14 0h1v1h-1zM15 0h1v1h-1zM16 0h1v1h-1zM17 0h1v1h-1zM18 0h1v1h-1zM19 0h1v1h-1zM20 0h1v1h-1zM0 1h1v1h-1zM6 1h1v1h-1zM14 1h1v1h-1zM20 1h1v1h-1zM0 2h1v1h-1zM2 2h1v1h-1zM3 2h1v1h-1zM4 2h1v1h-1zM6 2h1v1h-1zM9 2h1v1h-1zM11 2h1v1h-1zM12 2h1v1h-1zM14 2h1v1h-1zM16 2h1v1h-1zM17 2h1v1h-1zM18 2h1v1h-1zM20 2h1v1h-1zM0 3h1v1h-1zM2 3h1v1h-1zM3 3h1v1h-1zM4 3h1v1h-1zM6 3h1v1h-1zM8 3h1v1h-1zM10 3h1v1h-1zM11 3h1v1h-1zM12 3h1v1h-1zM14 3h1v1h-1zM16 3h1v1h-1zM17 3h1v1h-1zM18 3h1v1h-1zM20 3h1v1h-1zM0 4h1v1h-1zM2 4h1v1h-1zM3 4h1v1h-1zM4 4h1v1h-1zM6 4h1v1h-1zM10 4h1v1h-1zM14 4h1v1h-1zM16 4h1v1h-1zM17 4h1v1h-1zM18 4h1v1h-1zM20 4h1v1h-1zM0 5h1v1h-1zM6 5h1v1h-1zM9 5h1v1h-1zM10 5h1v1h-1zM12 5h1v1h-1zM14 5h1v1h-1zM20 5h1v1h-1zM0 6h1v1h-1zM1 6h1v1h-1zM2 6h1v1h-1zM3 6h1v1h-1zM4 6h1v1h-1zM5 6h1v1h-1zM6 6h1v1h-1zM8 6h1v1h-1zM10 6h1v1h-1zM12 6h1v1h-1zM14 6h1v1h-1zM15 6h1v1h-1zM16 6h1v1h-1zM17 6h1v1h-1zM18 6h1v1h-1zM19 6h1v1h-1zM20 6h1v1h-1zM9 7h1v1h-1zM11 7h1v1h-1zM2 8h1v1h-1zM4 8h1v1h-1zM5 8h1v1h-1zM6 8h1v1h-1zM8 8h1v1h-1zM10 8h1v1h-1zM11 8h1v1h-1zM12 8h1v1h-1zM13 8h1v1h-1zM17 8h1v1h-1zM20 8h1v1h-1zM0 9h1v1h-1zM2 9h1v1h-1zM4 9h1v1h-1zM5 9h1v1h-1zM7 9h1v1h-1zM8 9h1v1h-1zM12 9h1v1h-1zM13 9h1v1h-1zM14 9h1v1h-1zM15 9h1v1h-1zM17 9h1v1h-1zM18 9h1v1h-1zM20 9h1v1h-1zM2 10h1v1h-1zM4 10h1v1h-1zM6 10h1v1h-1zM7 10h1v1h-1zM8 10h1v1h-1zM9 10h1v1h-1zM10 10h1v1h-1zM12 10h1v1h-1zM13 10h1v1h-1zM15 10h1v1h-1zM19 10h1v1h-1zM0 11h1v1h-1zM1 11h1v1h-1zM2 11h1v1h-1zM5 11h1v1h-1zM9 11h1v1h-1zM13 11h1v1h-1zM14 11h1v1h-1zM15 11h1v1h-1zM16 11h1v1h-1zM19 11h1v1h-1zM0 12h1v1h-1zM6 12h1v1h-1zM7 12h1v1h-1zM9 12h1v1h-1zM11 12h1v1h-1zM12 12h1v1h-1zM13 12h1v1h-1zM14 12h1v1h-1zM15 12h1v1h-1zM20 12h1v1h-1zM8 13h1v1h-1zM9 13h1v1h-1zM14 13h1v1h-1zM15 13h1v1h-1zM17 13h1v1h-1zM18 13h1v1h-1zM20 13h1v1h-1zM0 14h1v1h-1zM1 14h1v1h-1zM2 14h1v1h-1zM3 14h1v1h-1zM4 14h1v1h-1zM5 14h1v1h-1zM6 14h1v1h-1zM11 14h1v1h-1zM12 14h1v1h-1zM13 14h1v1h-1zM14 14h1v1h-1zM16 14h1v1h-1zM17 14h1v1h-1zM0 15h1v1h-1zM6 15h1v1h-1zM8 15h1v1h-1zM10 15h1v1h-1zM12 15h1v1h-1zM15 15h1v1h-1zM20 15h1v1h-1zM0 16h1v1h-1zM2 16h1v1h-1zM3 16h1v1h-1zM4 16h1v1h-1zM6 16h1v1h-1zM8 16h1v1h-1zM10 16h1v1h-1zM12 16h1v1h-1zM14 16h1v1h-1zM16 16h1v1h-1zM18 16h1v1h-1zM20 16h1v1h-1zM0 17h1v1h-1zM2 17h1v1h-1zM3 17h1v1h-1zM4 17h1v1h-1zM6 17h1v1h-1zM10 17h1v1h-1zM12 17h1v1h-1zM15 17h1v1h-1zM17 17h1v1h-1zM18 17h1v1h-1zM19 17h1v1h-1zM0 18h1v1h-1zM2 18h1v1h-1zM3 18h1v1h-1zM4 18h1v1h-1zM6 18h1v1h-1zM8 18h1v1h-1zM10 18h1v1h-1zM14 18h1v1h-1zM16 18h1v1h-1zM18 18h1v1h-1zM20 18h1v1h-1zM0 19h1v1h-1zM6 19h1v1h-1zM9 19h1v1h-1zM10 19h1v1h-1zM12 19h1v1h-1zM16 19h1v1h-1zM18 19h1v1h-1zM19 19h1v1h-1zM20 19h1v1h-1zM0 20h1v1h-1zM1 20h1v1h-1zM2 20h1v1h-1zM3 20h1v1h-1zM4 20h1v1h-1zM5 20h1v1h-1zM6 20h1v1h-1zM10 20h1v1h-1zM11 20h1v1h-1zM14 20h1v1h-1zM17 20h1v1h-1zM18 20h1v1h-1zM20 20h1v1h-1z"/></g></g></svg><b>С картами</b><small>Нужны бумажные карты</small></button>' +
      '<button type="button" class="mcard y" data-a="phones"><svg width="270" height="150" viewBox="0 0 270 150" role="img" aria-label="Три смартфона"><g transform="translate(58 80) rotate(-10) scale(0.88)"><rect x="-37.500" y="-24" width="3" height="13" rx="1.500" fill="#3b3b40"/><rect x="34.500" y="-20" width="3" height="20" rx="1.500" fill="#3b3b40"/><rect x="-36" y="-70" width="72" height="140" rx="14" fill="#17171a"/><rect x="-36" y="-70" width="72" height="140" rx="14" fill="none" stroke="#8b8b92" stroke-width="2"/><rect x="-31" y="-65" width="62" height="130" rx="10" fill="#fff"/><path d="M-31 -55a10 10 0 0 1 10 -10H21a10 10 0 0 1 10 10V-22H-31z" fill="#1f6d6b"/><rect x="-10" y="-61" width="20" height="6" rx="3" fill="#17171a"/><path d="M-3 -29.500v-15l11-3v14" fill="none" stroke="#fff" stroke-width="2.600"/><circle cx="-6" cy="-29.500" r="3.600" fill="#fff"/><circle cx="5" cy="-32.500" r="3.600" fill="#fff"/><text y="9" text-anchor="middle" font-size="27" font-weight="700" font-family="PT Sans Narrow" fill="#1b1916">1987</text><rect x="-23" y="24" width="46" height="18" rx="9" fill="#1f6d6b"/><path d="M-6 33l4 4 8-8" fill="none" stroke="#fff" stroke-width="2.800" stroke-linecap="round" stroke-linejoin="round"/><rect x="-11" y="57" width="22" height="3" rx="1.500" fill="#17171a"/></g><g transform="translate(212 80) rotate(10) scale(0.88)"><rect x="-37.500" y="-24" width="3" height="13" rx="1.500" fill="#3b3b40"/><rect x="34.500" y="-20" width="3" height="20" rx="1.500" fill="#3b3b40"/><rect x="-36" y="-70" width="72" height="140" rx="14" fill="#17171a"/><rect x="-36" y="-70" width="72" height="140" rx="14" fill="none" stroke="#8b8b92" stroke-width="2"/><rect x="-31" y="-65" width="62" height="130" rx="10" fill="#fff"/><path d="M-31 -55a10 10 0 0 1 10 -10H21a10 10 0 0 1 10 10V-22H-31z" fill="#3a4c8f"/><rect x="-10" y="-61" width="20" height="6" rx="3" fill="#17171a"/><path d="M-3 -29.500v-15l11-3v14" fill="none" stroke="#fff" stroke-width="2.600"/><circle cx="-6" cy="-29.500" r="3.600" fill="#fff"/><circle cx="5" cy="-32.500" r="3.600" fill="#fff"/><text y="9" text-anchor="middle" font-size="27" font-weight="700" font-family="PT Sans Narrow" fill="#1b1916">2004</text><rect x="-23" y="24" width="46" height="18" rx="9" fill="#3a4c8f"/><path d="M-6 33l4 4 8-8" fill="none" stroke="#fff" stroke-width="2.800" stroke-linecap="round" stroke-linejoin="round"/><rect x="-11" y="57" width="22" height="3" rx="1.500" fill="#17171a"/></g><g transform="translate(135 75) rotate(0) scale(1)"><rect x="-37.500" y="-24" width="3" height="13" rx="1.500" fill="#3b3b40"/><rect x="34.500" y="-20" width="3" height="20" rx="1.500" fill="#3b3b40"/><rect x="-36" y="-70" width="72" height="140" rx="14" fill="#17171a"/><rect x="-36" y="-70" width="72" height="140" rx="14" fill="none" stroke="#8b8b92" stroke-width="2"/><rect x="-31" y="-65" width="62" height="130" rx="10" fill="#fff"/><path d="M-31 -55a10 10 0 0 1 10 -10H21a10 10 0 0 1 10 10V-22H-31z" fill="#b8323a"/><rect x="-10" y="-61" width="20" height="6" rx="3" fill="#17171a"/><path d="M-3 -29.500v-15l11-3v14" fill="none" stroke="#fff" stroke-width="2.600"/><circle cx="-6" cy="-29.500" r="3.600" fill="#fff"/><circle cx="5" cy="-32.500" r="3.600" fill="#fff"/><text y="9" text-anchor="middle" font-size="27" font-weight="700" font-family="PT Sans Narrow" fill="#1b1916">1999</text><rect x="-23" y="24" width="46" height="18" rx="9" fill="#b8323a"/><path d="M-6 33l4 4 8-8" fill="none" stroke="#fff" stroke-width="2.800" stroke-linecap="round" stroke-linejoin="round"/><rect x="-11" y="57" width="22" height="3" rx="1.500" fill="#17171a"/></g></svg><b>На телефонах</b><small>Карты не нужны, у каждого свой телефон</small></button>' +
      '<button type="button" class="mcard" data-a="tv"><span class="new">Новое</span>' + TV + '<b>На телевизоре</b><small>Большой экран, ответы на телефонах</small></button>' +
      '<p>Переключить можно и потом:<br>кнопка колоды слева вверху</p></div>', 'beforeend', panel);
    ask.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return; var a = b.dataset.a;
      if (a === 'tv') { showTv(); return; }
      try { sessionStorage.setItem('hs-intro-seen', '1'); } catch (x) {}
      var el = ask; ask = null; el.classList.add('out'); setTimeout(function () { el.remove(); }, 260);
      if (a === 'cont') resume(saved); else { if (saved) drop(); if (a === 'phones') phones(); else if (window.HSWave) HSWave(); }
      if (window.hsCount) hsCount('rezhim-' + a, a === 'cards' ? 'С картами' : a === 'phones' ? 'На телефонах' : 'Продолжить игру');
    });
  }

  /* ---------- память: игра переживает перезагрузку страницы ---------- */
  function save() { if (!P || !P.g) return; P.t = Date.now(); try { localStorage.setItem(STORE, JSON.stringify(P)); } catch (e) {} }
  function drop() { try { localStorage.removeItem(STORE); } catch (e) {} }
  function saved() { try { var s = JSON.parse(localStorage.getItem(STORE)); if (s && s.g && s.g.v === 1 && s.room && Date.now() - s.t < KEEP_MS) return s; } catch (e) {} return null; }

  /* ---------- режим ---------- */
  function phones() {
    H.enter(); deck.classList.add('party'); N.wake(); loadQr(); go.hidden = false; main.hidden = false; H.awake(true); H.party.fail = fail; H.party.change = tick;
    P = null; scr = 'new'; render();
  }
  function leave(quiet) {
    shut(); closeDial(); clearTimeout(lost); bar.hidden = true;
    if (conn) { if (!quiet) conn.send({ t: 'close' }); var c = conn; conn = null; setTimeout(function () { c.stop(); }, 150); }
    count(null); drop(); P = null; scr = null; shown = ''; H.party.fail = H.party.change = null;
    deck.classList.remove('party', 'pt-nobay', 'pt-new'); deck.removeAttribute('data-scr'); main.hidden = go.hidden = alt.hidden = true; main.innerHTML = ''; H.leave(); menuSync();
  }
  function askLeave() {
    if (!P || !P.room) { leave(); return; }
    dialog('<h2>Закончить игру?</h2><p>Набранные пункты пропадут, и вернётся плеер для бумажных карт.</p><div class="bt"><button type="button" data-a="no">Играть дальше</button><button type="button" class="r" data-a="yes">Закончить</button></div>', { yes: function () { leave(); return false; } });
  }
  function useDeck(d) { by = {}; H.songsOf(d).forEach(function (s) { by[s.code] = s; }); }
  function songs() { return Object.keys(by).map(function (k) { return by[k]; }); }
  function fresh(d) { return C.create({ deck: d.id, deckName: d.name, look: d.look, target: target, timer: timer, songs: songs() }); }

  function createGame() {
    var d = HSDeckMenu.current(); if (!d) return; useDeck(d); if (!songs().length) return;
    var old = P, g = fresh(d);
    if (old) { g.players = old.g.players.map(function (p) { return { id: p.id, name: p.name, on: p.on, cards: [], ans: null, res: null, seen: 0, hit: 0 }; }); old.g = g; }
    else P = { g: g, key: N.id(24), room: null };
    scr = 'lobby'; if (!conn) connect(); changed();
    if (window.hsCount && !old) hsCount('igra-telefony', 'Создана игра на телефонах');
  }
  function resume(s) {
    H.enter(); deck.classList.add('party'); loadQr(); go.hidden = false; main.hidden = false; H.awake(true); H.party.fail = fail; H.party.change = tick;
    P = s; s.g.cd = null; if (s.g.phase === 'win') fest = s.g.r; target = s.g.target; timer = s.g.timer || 0;
    var d = HSDeckMenu.list().filter(function (x) { return x.id === s.g.deck; })[0]; if (!d) { leave(); return; }
    HSDeckMenu.choose(d, true); useDeck(d);
    var g = P.g, lostSong = g.players.some(function (p) { return p.cards.some(function (c) { return !by[c.c]; }); }) || (g.cur && !by[g.cur]);
    if (lostSong) { leave(); return; }   /* колоду с тех пор изменили */
    scr = g.phase === 'lobby' ? 'lobby' : g.phase; H.party.n = g.n;
    if (g.phase === 'song' || g.phase === 'answer') { H.play(by[g.cur], false); if (g.phase === 'answer') { H.reveal(true); H.state.callme = false; H.render(); } }
    connect(); render();
  }

  /* ---------- связь ---------- */
  function connect() {
    conn = N.connect({
      hello: function () { return { t: 'host', key: P.key, room: P.room || undefined }; },
      state: function (s, why) {
        clearTimeout(lost);
        if (s === 'open') { bar.hidden = true; return; }
        if (s === 'lost') { lost = setTimeout(function () { if (P && P.room) { bar.textContent = 'Связь пропала, подключаемся снова…'; bar.hidden = false; } }, 1500); return; }
        conn = null;
        if (why === 'other') dialog('<h2>Игра открыта в другом окне</h2><p>Здесь она остановлена.</p><div class="bt"><button type="button" data-a="ok">Понятно</button></div>', { ok: function () { leave(true); return false; } });
        else dialog('<h2>Не получилось</h2><p>Сервер сейчас занят. Попробуйте ещё раз чуть позже.</p><div class="bt"><button type="button" data-a="ok">Понятно</button></div>', { ok: function () { leave(true); return false; } });
      },
      on: function (m) {
        if (!P) return; var g = P.g, p;
        if (m.t === 'hosted') {
          var moved = P.room && P.room !== m.room; P.room = m.room;
          g.players.forEach(function (x) { x.on = x.id === ME || m.on.indexOf(x.id) >= 0; });
          changed(); if (moved && scr !== 'lobby') qrDialog(); return;
        }
        if (m.t === 'join' || (m.t === 'msg' && m.d && m.d.a === 'hi')) {
          p = C.join(g, String(m.id), m.t === 'join' ? m.name : m.d.name);
          if (!p) { conn.send({ t: 'to', id: m.id, d: { phase: 'full' } }); return; }
          changed(); return;
        }
        if (m.t === 'off') { p = C.find(g, m.id); if (p) { p.on = false; changed(); } return; }
        if (m.t === 'msg' && m.d) {
          if (m.d.a === 'answer') C.answer(g, m.id, m.d.y, m.d.r); else return;
          changed();
        }
      }
    });
  }
  function changed() { save(); render(); clearTimeout(sendT); sendT = setTimeout(sendViews, 40); }
  function sendViews() { if (!conn || !P) return; P.g.players.forEach(function (p) { if (p.id !== ME && p.on) conn.send({ t: 'to', id: p.id, d: C.viewFor(P.g, p.id, by) }); }); }

  /* ---------- ход игры ---------- */
  function begin() {
    var g = P.g; g.players = g.players.filter(function (p) { return p.on; }); if (!g.players.length) return;
    shut(); C.start(g, C.quiet(songs())); playNow();
  }
  function playNow() {
    var g = P.g; failed = false; closeDial(); shut(); count(null);
    if (g.phase === 'win') { H.stop(); H.reveal(false); scr = 'win'; changed(); return; }
    scr = 'song'; H.party.n = g.n; H.play(by[g.cur], true); changed();
  }
  function showAnswer() {
    var w = C.waiting(P.g);
    if (w.length && !(P.g.end && Date.now() > P.g.end + 2000)) { dialog('<h2>Показать ответ?</h2><p>Ещё думают: ' + esc(w.map(function (p) { return p.name; }).join(', ')) + '.</p><div class="bt"><button type="button" data-a="no">Подождать</button><button type="button" class="w" data-a="yes">Показать</button></div>', { yes: open }); return; }
    open();
  }
  function open() { if (P.g.phase !== 'song') return; count(null); C.reveal(P.g, by); closeDial(); H.reveal(true); H.sfx('stop'); scr = 'answer'; changed(); mySum(); }
  /* ведущий тоже играет: после переворота кассеты показываем ему его пункты */
  function mySum() {
    var g = P.g, r = g.r, p = C.find(g, ME), s = by[g.cur]; if (!p || !p.res) return;
    var why = C.why(p.cards.filter(function (c) { return c.c !== g.cur; }).map(function (c) { return by[c.c].year; }), p.ans, s.year, p.res);
    setTimeout(function () { if (P && P.g.r === r && scr === 'answer' && !box) V.pop(panel, { res: p.res, why: why }); }, 1700);
  }
  function fail() { failed = true; if (scr === 'song') trouble(); }
  function trouble() {
    dialog('<h2>' + (failed ? 'Песня не играет' : 'Песня не играет?') + '</h2><p>Можно включить другую запись или взять другую песню.</p><div class="bt v">' + (H.hasAlt() ? '<button type="button" data-a="alt">Другая запись</button>' : '') + '<button type="button" data-a="skip">Другая песня</button><button type="button" class="w" data-a="no">Назад</button></div>',
      { alt: function () { failed = false; H.state.progress = false; P.g.end = null; H.alt(); changed(); }, skip: function () { C.skip(P.g); playNow(); return false; } });
  }
  function playerDialog(id) {
    var p = C.find(P.g, id); if (!p) return;
    dialog('<h2>' + esc(p.name) + '</h2><p>Убрать этого игрока из игры?</p><div class="bt"><button type="button" data-a="no">Оставить</button><button type="button" class="r" data-a="yes">Убрать</button></div>', { yes: function () { C.leave(P.g, id); if (id !== ME && conn) conn.send({ t: 'kick', id: id }); changed(); } });
  }
  function meToo() {
    var last = ''; try { last = localStorage.getItem('hs-party-me') || ''; } catch (e) {}
    dialog('<h2>Как тебя зовут?</h2><p>Ты будешь отвечать на этом телефоне.</p><input class="pt-in" maxlength="' + C.NAME_MAX + '" autocomplete="given-name" aria-label="Имя" value="' + esc(last) + '"><div class="bt"><button type="button" class="w" data-a="no">Назад</button><button type="button" data-a="yes">Играю</button></div>',
      { yes: function () { var n = C.cleanName(box.querySelector('input').value); if (!n) { box.querySelector('input').focus(); return false; } try { localStorage.setItem('hs-party-me', n); } catch (e) {} C.join(P.g, ME, n); changed(); } });
    box.querySelector('input').addEventListener('keydown', function (e) { if (e.key === 'Enter') box.querySelector('[data-a=yes]').click(); });
  }
  function myYear(g) { return lastYear == null ? V.middle(g.range) : Math.max(g.range[0], Math.min(g.range[1], lastYear)); }
  function openDial() {
    var g = P.g, p = C.find(g, ME); closeDial(); var y = myYear(g);
    dialBox = add('<div class="pt-mine"></div>', 'beforeend', panel);
    mine = V.dial(dialBox, { name: p.name, n: g.n, pts: C.points(p), target: g.target, range: g.range, cards: C.tape(p, by), year: y, onback: closeDial, onanswer: function (v) { lastYear = v; C.answer(g, ME, v, g.r); closeDial(); changed(); } });
  }
  function closeDial() { if (dialBox) { dialBox.remove(); dialBox = null; mine = null; } }

  /* таймер идёт с того момента, как песня зазвучала (реклама не считается) */
  setInterval(function () {
    if (scr !== 'song' || !P || !P.g.timer) return; var g = P.g, now = Date.now(), h;
    if (!g.end) { if (H.state.playing && H.state.progress) { g.end = now + g.timer * 1000; changed(); } return; }
    if (mine) mine.time(g.end - now, g.timer * 1000);
    h = C.find(g, ME); if (now >= g.end && h && h.ans == null) { C.answer(g, ME, mine ? mine.get() : myYear(g), g.r); closeDial(); changed(); return; }
    line();
  }, 250);

  /* ответили все (или вышло время) — отсчёт 3, 2, 1, и ответ открывается сам на всех телефонах */
  var CD = 3000, cdBox = null;
  function count(n) {
    if (n == null) { if (cdBox) { cdBox.remove(); cdBox = null; } return; }
    if (!cdBox) cdBox = add('<div class="pt-cd host" role="status"><b></b></div>', 'beforeend', bay);
    var b = cdBox.firstChild; if (b.textContent !== String(n)) { b.textContent = n; b.style.animation = 'none'; void b.offsetWidth; b.style.animation = ''; }
  }
  setInterval(function () {
    if (scr !== 'song' || !P) return; var g = P.g, now = Date.now(), late = !!g.end && now > g.end + 2000;
    var ready = !box && (late || (!C.waiting(g).length && g.players.some(function (p) { return p.ans != null; })));
    if (ready !== !!g.cd) { g.cd = ready ? now + CD : null; if (!ready) count(null); changed(); }
    if (g.cd) { if (now >= g.cd) open(); else count(Math.max(1, Math.ceil((g.cd - now) / 1000))); }
  }, 100);

  /* ---------- экраны ---------- */
  var fest = null;   /* праздник победителя показываем один раз */
  function put(k, html) { if (shown === k) return false; shown = k; main.innerHTML = html; return true; }
  function key(b, text, off, pulse) { b.hidden = !text; b.textContent = text || ''; b.disabled = !!off; b.classList.toggle('pulse', !!pulse); }
  function q(s) { return main.querySelector(s); }
  function tick() { if (scr === 'song') deck.classList.toggle('pt-play', H.state.playing); }

  function render() {
    if (!scr) return; var g = P && P.g; deck.dataset.scr = scr; deck.classList.toggle('pt-nobay', scr === 'lobby' || scr === 'win'); menuSync();
    if (scr === 'new') {
      var ds = HSDeckMenu.list(), d = HSDeckMenu.current(), i = Math.max(0, ds.indexOf(d));
      put('new' + (d ? d.id : '') + target + '-' + timer, '<div class="pt-pick"><button type="button" class="pt-back" data-d="-1" aria-label="Предыдущая колода">‹</button><div><b>' + esc(d ? d.name : '') + '</b><span>' + esc(d ? d.info : '') + '</span></div><button type="button" class="pt-back" data-d="1" aria-label="Следующая колода">›</button></div>' +
        '<h1 class="pt-h" style="font-size:24px;margin-top:6px">Сколько пунктов для победы?</h1><div class="pt-keys t" role="radiogroup" aria-label="Пунктов для победы">' + C.TARGETS.map(function (t) { return '<button type="button" role="radio" aria-checked="' + (t === target) + '" class="pt-key' + (t === target ? ' on' : '') + '" data-t="' + t + '">' + t + '</button>'; }).join('') + '</div>' +
        '<div class="pt-hint">Обычно это ' + SONGS_HINT[target] + ' песен' + '</div>' +
        '<div class="pt-seg"><span>Время на ответ</span><div role="radiogroup" aria-label="Время на ответ">' + C.TIMERS.map(function (t) { return '<button type="button" role="radio" aria-checked="' + (t === timer) + '" class="' + (t === timer ? 'on' : '') + '" data-c="' + t + '">' + (t ? t + ' с' : 'любое') + '</button>'; }).join('') + '</div></div>' + (P ? '' : '<a class="pt-link" href="igra/">У меня есть код игры</a>'));
      [].forEach.call(main.querySelectorAll('[data-d]'), function (b) { b.onclick = function () { HSDeckMenu.choose(ds[(i + +b.dataset.d + ds.length) % ds.length]); render(); }; });
      [].forEach.call(main.querySelectorAll('[data-t]'), function (b) { b.onclick = function () { target = +b.dataset.t; try { localStorage.setItem(TKEY, target); } catch (e) {} render(); }; });
      [].forEach.call(main.querySelectorAll('[data-c]'), function (b) { b.onclick = function () { timer = +b.dataset.c; try { localStorage.setItem(CKEY, timer); } catch (e) {} render(); }; });
      key(alt, ''); key(go, P ? 'К игрокам' : 'Создать игру');
      return;
    }
    if (scr === 'lobby') {
      var ready = !!P.room, mine = C.find(g, ME);
      if (!ready) { put('wait', '<div class="pt-sp"></div><h1 class="pt-h c">Создаём игру…</h1><p class="pt-sub">Сервер просыпается, это может занять до минуты</p><div class="pt-sp"></div>'); key(alt, ''); key(go, 'Начать игру', true); return; }
      put('lobby' + P.room + !!window.qrcode, '<h1 class="pt-h c">Наведите камеру телефона</h1>' + qrSvg(212) + '<p class="pt-sub">Код игры: <b>' + P.room + '</b></p><div class="pt-lamps"></div><button type="button" class="pt-link" data-me>Я тоже играю на этом телефоне</button><div class="pt-sp"></div>');
      q('.pt-lamps').innerHTML = lamps(false); q('[data-me]').hidden = !!mine || g.players.length >= C.MAX_PLAYERS; q('[data-me]').onclick = meToo; tapPlayers();
      key(alt, ''); key(go, g.players.length ? 'Начать игру' : 'Ждём игроков…', !g.players.some(function (p) { return p.on; }));
      return;
    }
    if (scr === 'song') {
      var left = C.waiting(g), h = C.find(g, ME);
      put('song' + g.r + (g.players.length > 8), '<div class="pt-line"><h1 class="pt-h">Какой это год?</h1><span></span></div><div class="pt-lamps' + (g.players.length > 8 ? ' many' : '') + '"></div><button type="button" class="pt-link">Песня не играет?</button>');
line(); q('.pt-lamps').innerHTML = lamps(true); q('.pt-link').onclick = function () { trouble(); }; tapPlayers();
      key(alt, ''); var my = h && h.ans == null; key(go, my ? 'Мой ответ' : 'Показать ответ', false, !my && !left.length); tick();
      return;
    }
    if (scr === 'answer') {
      put('ans' + g.n + g.players.length, '<div class="pt-line"><h1 class="pt-h" style="font-size:25px">Кто сколько получил</h1><span>победа: ' + g.target + '</span></div><div class="pt-res' + (g.players.length > 6 ? ' two' : '') + '" style="max-height:' + (g.players.length > 6 ? Math.ceil(g.players.length / 2) : g.players.length) * 53 + 'px">' +
        C.board(g).map(function (p) { var w = p.res === 'gold' ? 2 : p.res === 'card' ? 1 : 0, n = C.points(p); return '<div class="pt-r ' + (p.res || 'none') + '"><div class="a"><span><em>' + esc(p.name) + '</em><u>' + n + '</u></span>' + V.cells(n, g.target, w, w === 2) + '</div><span class="yr">' + (p.ans == null ? '' : p.ans) + '</span><span class="s">' + (p.res ? V.RES[p.res] : 'новый') + '</span></div>'; }).join('') + '</div>');
      key(alt, ''); key(go, g.winners.length ? 'Кто победил?' : 'Дальше', false, !!g.winners.length);
      return;
    }
    if (scr === 'win') {
      var F = C.facts(g, by), win = g.players.filter(function (p) { return g.winners.indexOf(p.id) >= 0; });
      put('win' + g.n + g.players.length, '<div class="pt-sub">Сыграно песен: ' + g.n + '</div><h1 class="pt-big gold">' + esc((win.length > 1 ? 'Побеждают ' : 'Побеждает ') + win.map(function (p) { return p.name; }).join(' и ') + '!') + '</h1>' + (win.length === 1 ? V.wall(C.tape(win[0], by)) : '') +
        V.board(C.board(g).map(function (p) { return { name: p.name, pts: C.points(p), win: g.winners.indexOf(p.id) >= 0, me: p.id === ME, f: F[p.id] }; }), g.target));
      key(alt, 'Другая колода'); key(go, 'Ещё раз');
      if (g.winners.indexOf(ME) >= 0 && fest !== g.r) V.victory(panel, C.find(g, ME).name); fest = g.r;
    }
  }
  function line() {
    var e = q('.pt-line span'), g = P.g; if (scr !== 'song' || !e) return;
    var left = C.waiting(g).length, got = g.players.filter(function (p) { return p.ans != null; }).length, ms = g.end ? g.end - Date.now() : null;
    e.textContent = (g.cd ? 'открываем ответ' : left ? 'ответили ' + got + ' из ' + (got + left) : 'ответили все') + (ms != null && left && !g.cd ? ' · ' + V.clock(ms) : ''); e.classList.toggle('hurry', !!left && ms != null && ms < 6000);
  }
  function lamps(song) {
    var g = P.g, bars = song && g.players.length <= 8;
    return g.players.map(function (p) { return '<button type="button" class="pt-lamp' + ((song ? p.ans != null : p.on) ? ' on' : '') + (p.on ? '' : ' off') + '" data-p="' + esc(p.id) + '"><span><i class="l"></i><em>' + esc(p.name) + '</em>' + (song ? '<u>' + C.points(p) + '</u>' : '') + '</span>' + (bars ? V.cells(C.points(p), g.target) : '') + '</button>'; }).join('');
  }
  function tapPlayers() { [].forEach.call(main.querySelectorAll('[data-p]'), function (b) { b.onclick = function () { playerDialog(b.dataset.p); }; }); }

  go.addEventListener('click', function () {
    if (scr === 'new') createGame();
    else if (scr === 'lobby') begin();
    else if (scr === 'song') { var h = C.find(P.g, ME); if (h && h.ans == null) openDial(); else showAnswer(); }
    else if (scr === 'answer') { C.advance(P.g); playNow(); }
    else if (scr === 'win') begin();
  });
  alt.addEventListener('click', function () { if (scr === 'win') { scr = 'new'; H.party.n = 0; H.render(); render(); } });

  menuSync();
  var s0 = saved(), card = /[?&][ck]=/.test(location.search);
  if (window.HSAsk || (s0 && !card)) { showAsk(null); if (window.HSAsk && !s0 && window.HSIntro) HSIntro(false); }
  if (s0 && ask) H.loaded.then(function () { if (!ask) return; ask.remove(); ask = null; (function wait(n) { if (HSDeckMenu.list().length || n > 40) showAsk(s0); else setTimeout(wait, 100, n + 1); })(0); });
})();
