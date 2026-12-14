/* Hitstar RUS — «самодостаточные» карты: всё содержимое карты зашифровано в QR-ссылке ?k=...
   Шифр простой (XOR + base64url): он не защищает от взлома, а лишь прячет ответ
   от обычной камеры телефона, которая показывает текст QR-кода. */
(function (g) {
  var KEY = 'HitstarRUS-byIgorAles';
  var BASE = 'https://vinograddd.github.io/hitstar-rus/';
  function xor(bytes) { for (var i = 0; i < bytes.length; i++) bytes[i] ^= KEY.charCodeAt(i % KEY.length); return bytes; }
  function toB64u(bytes) { var s = ''; for (var i = 0; i < bytes.length; i++) s += String.fromCharCode(bytes[i]); return btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''); }
  function fromB64u(s) { s = s.replace(/-/g, '+').replace(/_/g, '/'); while (s.length % 4) s += '='; var b = atob(s), out = new Uint8Array(b.length); for (var i = 0; i < b.length; i++) out[i] = b.charCodeAt(i); return out; }
  function encode(card) {
    var o = { d: card.deck || '', n: card.card || 0, a: card.artist || '', t: card.title || '', y: card.year || '', v: card.youtube || '' };
    if (card.rutube) o.r = card.rutube;
    return toB64u(xor(new TextEncoder().encode(JSON.stringify(o))));
  }
  function decode(k) {
    try {
      var o = JSON.parse(new TextDecoder().decode(xor(fromB64u(k))));
      var src = [];
      if (o.v) src.push({ type: 'youtube', id: o.v });
      if (o.r) src.push({ type: 'rutube', id: o.r });
      if (!src.length || !o.a) return null;
      return { code: 'k', deck: o.d || 'Своя колода', card: o.n || '', year: o.y, artist: o.a, title: o.t, sources: src };
    } catch (e) { return null; }
  }
  function fromText(text) { var m = String(text || '').match(/[?&]k=([0-9A-Za-z_-]+)/); return m ? decode(m[1]) : null; }
  g.HSCodec = { encode: encode, decode: decode, fromText: fromText, url: function (c) { return BASE + '?k=' + encode(c); } };
})(window);
