#!/usr/bin/env python3
"""Собирает PDF колоды для домашней ч/б печати (A4, 12 карт 65x65 мм, двусторонний).
Запуск из корня репозитория:  python3 _tools/make_pdf.py
Другая колода:  DATA=data/songs-2.json python3 _tools/make_pdf.py
Если у песен есть поле film, оборот рисуется «киноплёнкой» с названием фильма.
Нужно: pip install qrcode playwright; шрифты Oswald и PT Serif установлены в системе."""
import json, html, qrcode, sys, os
from qrcode.image.svg import SvgPathImage
from playwright.sync_api import sync_playwright

BASE = 'https://vinograddd.github.io/hitstar-rus/?c='
deck = json.load(open(os.environ.get('DATA', 'data/songs.json'), encoding='utf-8'))
songs = sorted(deck['songs'], key=lambda s: s['card'])
DECK_NO = str(deck.get('deck_no', '1'))  # номер колоды (имя файла PDF)
LABEL = deck.get('label') or f'Колода {DECK_NO}'  # подпись на лицевой стороне карты
OUT = sys.argv[1] if len(sys.argv) > 1 else f'print/hitstar-rus-koloda-{DECK_NO}.pdf'
CARD_MM = 60  # сторона карты в мм (дизайн нарисован на 65 мм и масштабируется)
Z = CARD_MM / 65
GX = (210 - 3 * CARD_MM) / 2; GY = (297 - 4 * CARD_MM) / 2

def qr_path(code):
    img = qrcode.make(BASE + code, image_factory=SvgPathImage, box_size=10, border=0)
    q = qrcode.QRCode(border=0); q.add_data(BASE + code); q.make(fit=True)
    n = q.modules_count
    d = ''.join(f'M{x},{y}h1v1h-1z' for y, row in enumerate(q.modules) for x, v in enumerate(row) if v)
    return n, d

REELS = '<svg width="56" height="35" viewBox="0 0 64 40" fill="none" stroke="#000" stroke-width="2.5"><rect x="2" y="2" width="60" height="36" rx="5"/><circle cx="20" cy="19" r="7"/><circle cx="44" cy="19" r="7"/><path d="M27 19h10"/><path d="M14 38l4-7h28l4 7"/></svg>'
CORNER = '''<g fill="none" stroke="#000" stroke-width="2" stroke-linecap="round"><path d="M22 118 C22 60 60 22 118 22"/><path d="M40 70 C52 66 62 58 66 44"/></g>
<g fill="#000"><path d="M48 52 C40 40 44 28 56 24 C58 36 56 44 48 52Z"/><path d="M52 48 C64 40 76 44 80 56 C68 58 60 56 52 48Z"/><path d="M34 84 C24 78 22 66 28 58 C36 66 38 74 34 84Z"/><path d="M84 34 C78 24 66 22 58 28 C66 36 74 38 84 34Z"/>
<circle cx="30" cy="30" r="7"/><circle cx="42" cy="22" r="3.5"/><circle cx="22" cy="42" r="3.5"/><circle cx="118" cy="22" r="3"/><circle cx="22" cy="118" r="3"/></g><circle cx="28" cy="28" r="2" fill="#fff"/>'''
CORNERS = ''.join(f'<g transform="{t}">{CORNER}</g>' for t in
                  ['', 'translate(492 0) scale(-1 1)', 'translate(0 492) scale(1 -1)', 'translate(492 492) scale(-1 -1)'])
BORDER = '<rect x="2" y="2" width="488" height="488" rx="26" fill="none" stroke="#000" stroke-width="4"/>'

def front(s):
    n, d = qr_path(s['code'])
    return f'''<div class="c"><svg class="bg" viewBox="0 0 492 492">{CORNERS}{BORDER}</svg>
<div class="fr"><div class="hd">{REELS}<span>HITSTAR RUS</span></div>
<svg class="qr" viewBox="0 0 {n} {n}" shape-rendering="crispEdges"><path d="{d}"/></svg>
<div class="ft">{html.escape(LABEL.upper())} · № {s['card']}</div></div></div>'''

def vperf(n=8):
    st = 100 / n
    return ('<svg class="vp" viewBox="0 0 10 100" preserveAspectRatio="none">' +
            ''.join(f'<rect x="2.6" y="{i*st+st*.22:.2f}" width="4.8" height="{st*.56:.2f}" rx="1" fill="#fff"/>' for i in range(n)) + '</svg>')

def back(s):
    e = html.escape
    if s.get('film'):
        return f'''<div class="c b fm"><div class="side l">{vperf()}</div><div class="side r">{vperf()}</div>
<div class="ar fit" data-max="2">{e(s['artist'])}</div>
<div class="yr"><i></i><span>{s['year']}</span><i></i></div>
<div class="ti fit" data-max="2">{e(s['title']) if s.get('title_plain') else '«'+e(s['title'])+'»'}</div>
<div class="fl fit" data-max="2"><b>{e(s.get('film_kind','к/ф'))}</b> «{e(s['film'])}»</div></div>'''
    return f'''<div class="c b"><div class="ar fit" data-max="2">{e(s['artist'])}</div>
<div class="yr"><i></i><span>{s['year']}</span><i></i></div>
<div class="ti fit" data-max="2">{e(s['title']) if s.get('title_plain') else '«'+e(s['title'])+'»'}</div></div>'''

EMPTY = '<div class="c e"></div>'
pages = []
for p in range(0, len(songs), 12):
    chunk = songs[p:p + 12]
    fr = [front(s) for s in chunk] + [EMPTY] * (12 - len(chunk))
    bk_cells = [back(s) for s in chunk] + [EMPTY] * (12 - len(chunk))
    # переворот по длинному краю: в каждом ряду колонки идут в обратном порядке
    bk = [bk_cells[r * 3 + (2 - c)] for r in range(4) for c in range(3)]
    pages.append(('Лицо', fr)); pages.append(('Оборот', bk))

CSS = '''@page{size:A4;margin:0}
*{box-sizing:border-box}body{margin:0;font-family:Oswald,sans-serif;color:#000}
.pg{width:210mm;height:297mm;position:relative;page-break-after:always;overflow:hidden}
.grid{position:absolute;left:GXmm;top:GYmm;zoom:ZZ;display:grid;grid-template-columns:repeat(3,65mm);grid-template-rows:repeat(4,65mm)}
.c{width:65mm;height:65mm;position:relative;overflow:hidden}
.c>.in{position:absolute;inset:0}
.e{}
.bg{position:absolute;inset:0;width:65mm;height:65mm}
.fr{position:absolute;inset:0;padding:5.3mm 0 4.5mm;display:flex;flex-direction:column;align-items:center;justify-content:space-between}
.hd{display:flex;align-items:center;gap:1.6mm;font-weight:700;font-size:3.7mm;letter-spacing:.4mm}
.hd svg{width:7.4mm;height:4.6mm}
.qr{width:31.7mm;height:31.7mm}
.ft{font-size:2.1mm;letter-spacing:.4mm}
.b{border:.53mm solid #000;border-radius:3.7mm;padding:4.5mm 4mm 4mm;display:flex;flex-direction:column;align-items:center;justify-content:space-between;text-align:center}
.ar{height:11mm;display:flex;align-items:center;justify-content:center;font-weight:600;font-size:4.8mm;line-height:1.15;text-transform:uppercase;letter-spacing:.25mm;width:100%}
.yr{width:100%;display:flex;align-items:center;gap:2.4mm}.yr i{flex:1;height:.4mm;background:#000}
.yr span{font-weight:700;font-size:19.8mm;line-height:1}
.ti{height:11.6mm;display:flex;align-items:center;justify-content:center;font-family:"PT Serif",serif;font-style:italic;font-size:4.8mm;line-height:1.2;width:100%}
.fm{padding:3.8mm 10.5mm 3.2mm}
.fm .side{position:absolute;top:0;bottom:0;width:8mm;background:#000}.fm .side.l{left:0}.fm .side.r{right:0}
.vp{display:block;width:100%;height:100%}
.fm .ar{height:9mm;font-size:4.2mm;line-height:1.12;letter-spacing:.2mm}
.fm .yr{gap:2mm}.fm .yr span{font-size:15.5mm}
.fm .ti{height:9.6mm;font-size:4.3mm;line-height:1.15}
.fl{height:9.4mm;width:100%;display:flex;align-items:center;justify-content:center;font-weight:500;font-size:4.2mm;line-height:1.1;text-transform:uppercase;letter-spacing:.15mm;border-top:.35mm solid #000;padding-top:.8mm}
.fl b{font-weight:400;font-size:.8em;margin-right:.6mm}
.mk{position:absolute;background:#999}
.lbl{position:absolute;left:GXmm;top:6mm;font-size:2.6mm;color:#666;letter-spacing:.3mm}'''

def marks():
    m = ''
    xs = [GX + CARD_MM * i for i in range(4)]; ys = [GY + CARD_MM * i for i in range(5)]
    for x in xs:
        m += f'<div class="mk" style="left:{x-0.1}mm;top:{GY-7}mm;width:.2mm;height:5mm"></div><div class="mk" style="left:{x-0.1}mm;top:{297-GY+2}mm;width:.2mm;height:5mm"></div>'
    for y in ys:
        m += f'<div class="mk" style="top:{y-0.1}mm;left:{GX-7}mm;height:.2mm;width:5mm"></div><div class="mk" style="top:{y-0.1}mm;left:{210-GX+2}mm;height:.2mm;width:5mm"></div>'
    return m

body = ''
for i, (kind, cells) in enumerate(pages):
    body += f'<div class="pg"><div class="lbl">HITSTAR RUS · {html.escape(LABEL)} · лист {i//2+1} · {kind}</div>{marks()}<div class="grid">{"".join(cells)}</div></div>'

FIT = '''<script>
document.querySelectorAll('.fit').forEach(el=>{
  const lines=+el.dataset.max; let fs=parseFloat(getComputedStyle(el).fontSize);
  const lh=()=>parseFloat(getComputedStyle(el).lineHeight);
  const box=el.clientHeight; const t=document.createElement('span'); t.innerHTML=el.innerHTML; el.innerHTML=''; el.appendChild(t);
  while(t.offsetHeight>lh()*lines+1 && fs>7){fs-=0.5;el.style.fontSize=fs+'px';}
  // одно длинное слово шире карты
  while((el.scrollWidth>el.clientWidth+1 || t.offsetWidth>el.clientWidth+1) && fs>7){fs-=0.5;el.style.fontSize=fs+'px';}
});
document.body.dataset.ready='1';
</script>'''
CSS = CSS.replace('GXmm', f'{GX}mm').replace('GYmm', f'{GY}mm').replace('ZZ', f'{Z:.5f}')
doc = f'<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}{FIT}</body></html>'
open('/tmp/deck_print.html', 'w', encoding='utf-8').write(doc)

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome') if len(sys.argv) < 3 else p.chromium.launch()
    pg = b.new_page()
    pg.goto('file:///tmp/deck_print.html'); pg.wait_for_selector('body[data-ready="1"]')
    pg.evaluate('document.fonts.ready')
    pg.pdf(path=OUT, format='A4', print_background=True, margin={'top': '0', 'bottom': '0', 'left': '0', 'right': '0'})
    b.close()
print('PDF:', OUT, len(pages), 'стр.')
