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


# --- стиль «неон 80-х» (deck['style'] == 'neon'): перспективная сетка и закатное солнце ---
STYLE = deck.get('style', '')
NCARD = 'M28 2H464A26 26 0 0 1 490 28V464A26 26 0 0 1 464 490H28A26 26 0 0 1 2 464V28A26 26 0 0 1 28 2Z'
NGID = [0]
def nfloor(y0, sun=False):
    NGID[0] += 1; g = NGID[0]; h = 490 - y0; vx = 246
    rays = ''.join(f'<line x1="{vx+(x-vx)*0.12:.1f}" y1="{y0}" x2="{x}" y2="490"/>' for x in range(-394, 900, 80))
    hs = ''.join(f'<line x1="0" y1="{y0+h*t*t:.1f}" x2="492" y2="{y0+h*t*t:.1f}"/>' for t in [.22, .38, .55, .74, .92])
    sn = ''
    if sun:
        r = 46; bars = ''.join(f'<rect x="{vx-r}" y="{y0-r*0.62+i*11}" width="{2*r}" height="{2.2+i*1.1}" fill="#fff"/>' for i in range(5))
        sn = f'<clipPath id="sn{g}"><rect x="{vx-r}" y="{y0-r}" width="{2*r}" height="{r}"/></clipPath><g clip-path="url(#sn{g})"><circle cx="{vx}" cy="{y0}" r="{r}" fill="#000"/>{bars}</g>'
    return (f'<clipPath id="cl{g}"><path d="{NCARD}"/></clipPath><g clip-path="url(#cl{g})">{sn}<rect x="0" y="{y0}" width="492" height="{h}" fill="#fff"/>'
            f'<g stroke="#000" stroke-width="2.4">{rays}{hs}</g><line x1="0" y1="{y0}" x2="492" y2="{y0}" stroke="#000" stroke-width="4.5"/></g>')
NBORDER = f'<path d="{NCARD}" fill="none" stroke="#000" stroke-width="4"/>'
def neon_front(s):
    n, d = qr_path(s['code'])
    return (f'<div class="c"><svg class="bg" viewBox="0 0 492 492">{nfloor(410)}{NBORDER}</svg><div class="nfr"><div class="hd">{REELS}<span>HITSTAR RUS</span></div>'
            f'<svg class="nqr" viewBox="0 0 {n} {n}" shape-rendering="crispEdges"><path d="{d}"/></svg>'
            f'<div class="nft">{html.escape(LABEL.upper())} · № {s["card"]}</div></div></div>')
def neon_back(s):
    e = html.escape; y = s['year']
    ti = e(s['title']) if s.get('title_plain') else '«' + e(s['title']) + '»'
    return (f'<div class="c nb"><svg class="bg" viewBox="0 0 492 492">{nfloor(408, True)}{NBORDER}</svg>'
            f'<div class="nar fit" data-max="2">{e(s["artist"])}</div>'
            f'<div class="nyr"><span class="l1">{y}</span><span class="l2">{y}</span><span class="l3">{y}</span></div>'
            f'<div class="nti fit" data-max="2">{ti}</div></div>')
if STYLE == 'neon':
    front, back = neon_front, neon_back

# --- стиль «старый забор» (deck['style'] == 'fence'): год намалёван кистью на покосившемся заборе ---
import random as _rnd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fence_gen import old_fence
FCARD = NCARD
def fclip(inner, key):
    return f'<clipPath id="fc{key}"><path d="{FCARD}"/></clipPath><g clip-path="url(#fc{key})">{inner}</g>'
def fdigits(y):
    rr = _rnd.Random(y * 7 + 3); o = ''
    for c in str(y):
        d = ''
        if rr.random() < .6:
            d = (f'<i style="position:absolute;left:{rr.uniform(38,58):.0f}%;top:{rr.uniform(88,91):.0f}%;width:{rr.choice([.6,.8,1])}mm;'
                 f'height:{rr.uniform(2,5):.1f}mm;background:#000;border-radius:0 0 .3mm .3mm"></i>')
        o += (f"<b style='display:inline-block;position:relative;font-weight:700;transform:translateY({rr.uniform(-.6,.6):.1f}mm) "
              f"rotate({rr.uniform(-5,5):.1f}deg)'>{c}{d}</b>")
    return o
def fence_front(s):
    n, d = qr_path(s['code']); k = 'f' + str(s['card'])
    bg = fclip(old_fence(1000 + s['card'], 432, 500, False)[0], k)
    return (f'<div class="c"><svg class="bg" viewBox="0 0 492 492">{bg}{NBORDER}</svg><div class="ffr"><div class="hd">{REELS}<span>HITSTAR RUS</span></div>'
            f'<svg class="fqr" viewBox="0 0 {n} {n}" shape-rendering="crispEdges"><path d="{d}"/></svg>'
            f'<div class="ft">{html.escape(LABEL.upper())} · № {s["card"]}</div></div></div>')
def fence_back(s):
    e = html.escape; k = 'b' + str(s['card'])
    bg, ov = old_fence(2000 + s['card'], 140, 338, True)
    ti = e(s['title']) if s.get('title_plain') else '«' + e(s['title']) + '»'
    return (f'<div class="c fb"><svg class="bg" viewBox="0 0 492 492">{fclip(bg, k)}{NBORDER}</svg>'
            f'<div class="far fit" data-max="2">{e(s["artist"])}</div>'
            f'<div class="fyr"><span class="sp">{fdigits(s["year"])}</span></div>'
            f'<svg class="gap" viewBox="0 0 492 492">{fclip(ov, k + "o")}</svg>'
            f'<div class="fti fit" data-max="2">{ti}</div></div>')
if STYLE == 'fence':
    front, back = fence_front, fence_back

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
.lbl{position:absolute;left:GXmm;top:6mm;font-size:2.6mm;color:#666;letter-spacing:.3mm}
.nfr{position:absolute;inset:0;padding:5.3mm 0 0;display:flex;flex-direction:column;align-items:center}
.nqr{width:30.5mm;height:30.5mm;display:block;margin-top:3.6mm}.nft{margin-top:2.4mm;font-size:2.1mm;letter-spacing:.4mm}
.nb{padding:4.6mm 4mm 0;display:flex;flex-direction:column;align-items:center;text-align:center}
.nb>div{position:relative}
.nar{height:10mm;display:flex;align-items:center;justify-content:center;width:100%;font-weight:600;font-size:4.6mm;line-height:1.12;text-transform:uppercase;letter-spacing:.25mm}
.nyr{height:20mm;margin-top:1mm;width:100%}
.nyr span{position:absolute;left:0;right:0;top:0;text-align:center;font-weight:700;font-size:19mm;line-height:1;letter-spacing:.6mm}
.l1{color:#000;-webkit-text-stroke:1.5mm #000}.l2{color:#fff;-webkit-text-stroke:.35mm #fff}.l3{color:transparent;-webkit-text-stroke:.22mm #000}

.ffr{position:absolute;inset:0;padding:5.3mm 0 10mm;display:flex;flex-direction:column;align-items:center;justify-content:space-between}
.fqr{width:29mm;height:29mm;display:block}
.fb{padding:8mm 5mm 0;display:flex;flex-direction:column;align-items:center;text-align:center}.fb>div{position:relative}
.far{height:10mm;display:flex;align-items:center;justify-content:center;width:100%;font-weight:600;font-size:4.6mm;line-height:1.12;text-transform:uppercase;letter-spacing:.25mm}
.fyr{height:23mm;margin-top:2mm;width:100%;display:flex;align-items:center;justify-content:center}
.fyr .sp{font-weight:700;font-size:20mm;line-height:1;filter:url(#brush);transform:rotate(-3deg);display:inline-block;letter-spacing:.4mm}
.gap{position:absolute;inset:0;width:65mm;height:65mm;pointer-events:none}
.fti{height:9mm;margin-top:3.5mm;display:flex;align-items:center;justify-content:center;width:100%;font-family:"PT Serif",serif;font-style:italic;font-size:4.4mm;line-height:1.15}
.nti{height:9mm;margin-top:1.2mm;display:flex;align-items:center;justify-content:center;width:100%;font-family:"PT Serif",serif;font-style:italic;font-size:4.4mm;line-height:1.15}'''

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
doc = f'<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS}</style></head><body><svg width="0" height="0" style="position:absolute"><defs><filter id="brush" x="-10%" y="-30%" width="120%" height="160%"><feTurbulence type="fractalNoise" baseFrequency="0.12" numOctaves="2" seed="3" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="3.5" xChannelSelector="R" yChannelSelector="G" result="d"/><feTurbulence type="fractalNoise" baseFrequency="0.035 0.7" numOctaves="2" seed="8" result="g"/><feColorMatrix in="g" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -2.2 2.25" result="holes"/><feComposite in="d" in2="holes" operator="in"/></filter></defs></svg>{body}{FIT}</body></html>'
open('/tmp/deck_print.html', 'w', encoding='utf-8').write(doc)

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome') if len(sys.argv) < 3 else p.chromium.launch()
    pg = b.new_page()
    pg.goto('file:///tmp/deck_print.html'); pg.wait_for_selector('body[data-ready="1"]')
    pg.evaluate('document.fonts.ready')
    pg.pdf(path=OUT, format='A4', print_background=True, margin={'top': '0', 'bottom': '0', 'left': '0', 'right': '0'})
    b.close()
print('PDF:', OUT, len(pages), 'стр.')
