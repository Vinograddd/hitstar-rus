# PDF колоды 7 «Восточный базар»: карты 66 мм, стиль «Ковёр». Сначала чёрно-белые листы, потом цветные.
# Запуск: python3 _tools/cardsbazar.py  →  print/hitstar-rus-koloda-7.pdf   (шрифт Yeseva One, OFL, лежит в _tools/fonts)
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cardsrock import *
S7=sorted(json.load(open(ROOT+'/data/songs-7.json'))['songs'],key=lambda s:s['card'])
YF=''.join(f'@font-face{{font-family:"yes";unicode-range:{u};src:url(data:font/woff2;base64,{base64.b64encode(open(f"{ROOT}/_tools/fonts/yeseva-{n}.woff2","rb").read()).decode()}) format("woff2")}}' for n,u in(('cyrillic','U+0400-04FF,U+2116'),('latin','U+0000-00FF,U+2000-206F')))
def P(pts): return 'M'+'L'.join(f'{a:.2f} {b:.2f}' for a,b in pts)+'z'
def T(x,y,z,t,c,f='yes',st='',ls=0): return f'<text x="{x}" y="{y}" font-family="{f}" font-size="{z}" fill="{c}" text-anchor="middle" letter-spacing="{ls}" {st}>{t}</text>'
def step(cx,cy,w,h,n,sx,sy):  # ступенчатый медальон, как в килимах
  q=[];x=w/2-n*sx;y=-h/2;q.append((x,y))
  for i in range(n): y+=sy;q.append((x,y));x+=sx;q.append((x,y))
  Q1=q;R=Q1+[(a,-b) for a,b in Q1[::-1]];L=[(-a,b) for a,b in R[::-1]]
  return P([(cx+a,cy+b) for a,b in R+L])
def dia(x,y,a,b): return P([(x,y-b),(x+a,y),(x,y+b),(x-a,y)])
def pom(x,y,k,c,L,w): return f'<g transform="translate({x} {y}) scale({k})" stroke="{L}" stroke-width=".5" stroke-linejoin="round"><path d="M-1.3 -3.6L-2 -6L-.8 -5L0 -6.4L.8 -5L2 -6L1.3 -3.6z" fill="{c}"/><circle r="3.9" fill="{c}"/><path d="M0 -2.6C2.2 -2 2.6 1.6 0 2.8C-2.6 1.6 -2.2 -2 0 -2.6z" fill="{w}"/>'+''.join(f'<circle cx="{a}" cy="{b}" r=".5" fill="{c}" stroke="none"/>' for a,b in((0,-1.3),(-.8,-.1),(.8,-.1),(0,1.1)))+'</g>'
def pot(x,y,k,c,L,d): # чайник
  return f'<g transform="translate({x} {y}) scale({k})" stroke="{L}" stroke-width=".5" stroke-linejoin="round" stroke-linecap="round"><path d="M4 -1.6C7.6 -3.6 8 3 3.6 2.6" fill="none" stroke-width="1.5"/><path d="M4 -1.6C7.6 -3.6 8 3 3.6 2.6" fill="none" stroke="{c}" stroke-width=".7"/><path d="M-3.8 1.6C-6 1 -5.8 -2 -8 -3.2L-6.6 -3.8C-4.4 -3 -4.6 -1 -3.2 -1z" fill="{c}"/><path d="M-4.4 .6C-4.4 -4.4 4.4 -4.4 4.4 .6C4.4 3 3 4.2 2.6 4.6H-2.6C-3 4.2 -4.4 3 -4.4 .6z" fill="{c}"/><path d="M-2.6 -3.2C-2 -4.6 2 -4.6 2.6 -3.2z" fill="{d}"/><circle cy="-5" r=".8" fill="{d}"/><path d="{dia(0,.4,1.5,2)}" fill="{d}"/></g>'
def border(x0,y0,x1,y1,w,cs,n):
  # кайма: ромбы и треугольники вдоль каждой стороны
  bg,a,b,c=cs;o=f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="{bg}"/>'
  def run(L,tr):
    s=L/n;q=''
    for i in range(n):
      m=(i+.5)*s;q+=f'<path d="{dia(m,w/2,s*.36,w*.36)}" fill="{a if i%2 else b}"/><path d="{dia(m,w/2,s*.15,w*.15)}" fill="{bg}"/>'
    for i in range(n+1):
      m=i*s;q+=f'<path d="{P([(m-s*.17,0),(m+s*.17,0),(m,w*.32)])}{P([(m-s*.17,w),(m+s*.17,w),(m,w*.68)])}" fill="{c}"/>'
    return f'<g transform="{tr}">{q}</g>'
  W,H=x1-x0,y1-y0;hh=H-2*w;ww=W-2*w
  o+=run(ww,f'translate({x0+w} {y0})')+run(ww,f'translate({x0+w} {y1-w})')+run(hh,f'translate({x0+w} {y0+w}) rotate(90)')+run(hh,f'translate({x1} {y0+w}) rotate(90)')
  for X in(x0,x1-w):
    for Y in(y0,y1-w): o+=f'<rect x="{X+w*.12}" y="{Y+w*.12}" width="{w*.76}" height="{w*.76}" fill="{a}"/><path d="{dia(X+w/2,Y+w/2,w*.34,w*.34)}" fill="{bg}"/><path d="{dia(X+w/2,Y+w/2,w*.16,w*.16)}" fill="{b}"/>'
  return o
PA=[('#8e1b2b','#7c1424','#17305c'),('#17605f','#0f5150','#8e1b2b'),('#23356e','#1b2a5a','#a02a2c'),('#9c4a14','#8a3e0e','#17505a'),('#6a2358','#5a1a4a','#17505a')]
def carpet(s,col):
  f,f2,b=PA[s['card']%5] if col else ('#fff','#fff','#fff');G,C=('#e7b23e','#f6e3bd') if col else (K,K)
  o=f'<rect x="-3" y="-3" width="72" height="72" fill="{"#e9d3a4" if col else "#fff"}"/>'
  o+='<g stroke="%s" stroke-width=".42" stroke-linecap="round">'%('#a3762f' if col else K)+''.join(f'<path d="M{2.6+i*1.17:.2f} 3.6L{2.6+i*1.17+(.25 if i%2 else -.25):.2f} .9M{2.6+i*1.17:.2f} 62.4L{2.6+i*1.17+(.25 if i%2 else -.25):.2f} 65.1"/>' for i in range(53))+'</g>'
  if col:
    o+=border(1.8,3.4,64.2,62.6,4.6,(b,G,'#d8503a' if b!='#a02a2c' and b!='#8e1b2b' else '#2fa39a',C),11)
    o+=f'<rect x="6.4" y="8" width="53.2" height="50" fill="{f}" stroke="{G}" stroke-width=".7"/>'
    for j in range(9):
      for i in range(10):
        x=6.4+i*5.32+(2.66 if j%2 else 0);y=8+j*5.6+2.8
        if x+2.9<59: o+=f'<path d="{dia(x+1.3,y,1.5,1.7)}" fill="{f2}"/>'
  else:
    o+=border(1.8,3.4,64.2,62.6,4.6,('#fff',K,K,K),11)+f'<rect x="1.8" y="3.4" width="62.4" height="59.2" fill="none" stroke="#000" stroke-width=".5"/><rect x="6.4" y="8" width="53.2" height="50" fill="#fff" stroke="#000" stroke-width=".7"/>'
  return o,G,C,f,b
def corner(G,f):
  o=''
  for sx,x in((1,6.8),(-1,59.2)):
    for sy,y in((1,8.4),(-1,57.6)):
      o+=f'<g transform="translate({x} {y}) scale({sx} {sy})"><path d="M0 0H6.4V1.6H4.8V3.2H3.2V4.8H1.6V6.4H0z" fill="{G}"/><path d="{dia(2,2,1,1)}" fill="{f}"/></g>'
  return o
def Abk(s,col):
  o,G,C,f,b=carpet(s,col);L='#2a0f12' if col else K
  o+=corner(G,f if col else '#fff')
  o+=f'<path d="{step(33,31.2,52.4,20.6,3,1.5,2.2)}" fill="{G}"/><path d="{step(33,31.2,50,18.2,3,1.5,2.1)}" fill="{C if col else "#fff"}"/><path d="{step(33,31.2,48.2,16.4,3,1.5,2)}" fill="none" stroke="{b if col else K}" stroke-width=".45"/>'
  o+=pot(19.6,53.4,.62,G if col else '#fff',L,f if col else K)+pom(46.4,53.4,.66,'#d23b34' if col else '#fff',L,C if col else '#fff')+f'<path d="{dia(26.8,53.6,.9,1.2)}{dia(39.2,53.6,.9,1.2)}" fill="{G}"/>'
  A,TT=s['artist'],'«'+s['title']+'»'
  r=f'<div class="a ar2" style="top:9.4mm;left:12.4mm;right:12.4mm;height:9.8mm;display:flex;align-items:center;justify-content:center;line-height:1.02;color:{C};font:700 {fs(A,[(10,5.6),(14,4.7),(20,4.1),(34,3.6),(99,2.95)])}mm/1.05 Oswald;text-transform:uppercase"><span>{A}</span></div>'
  r+=f'<div class="a" style="top:21.2mm;height:20mm;display:flex;align-items:center;justify-content:center;font:400 15.6mm/1 yes;color:{b if col else K};">{s["year"]}</div>'
  r+=f'<div class="a" style="top:42.5mm;left:8.4mm;right:8.4mm;height:6.8mm;display:flex;align-items:center;justify-content:center;color:{"#fff" if col else K};font:600 {fs(TT,[(16,5.2),(21,4.6),(25,3.9),(99,3.5)])}mm/1 Oswald;white-space:nowrap">{TT}</div>'
  r+=f'<div class="nn" style="right:auto;left:50%;transform:translateX(-50%);bottom:10.2mm;background:{G};color:{"#2a0f12" if col else "#fff"}">№ {s["card"]}</div>'
  return card(o,r,'#e9d3a4' if col else '#fff','#6b4a1c' if col else K)
def Afr(s,col):
  o,G,C,f,b=carpet(dict(s,card=0),col)
  o+=corner(G,f if col else '#fff')
  o+=f'<path d="{step(33,33,50.8,47.4,3,2,2)}" fill="{G}"/><rect x="13.4" y="13.4" width="39.2" height="39.2" fill="#fff" stroke="{b if col else K}" stroke-width=".7"/>'
  o+=T(33,12.3,2.9,'HITSTAR RUS',b if col else '#fff','Oswald','font-weight="700"',.35)
  o+=T(33,56.0,3.05,'ВОСТОЧНЫЙ БАЗАР',b if col else '#fff','Oswald','font-weight="700"',.2)
  return card(o,f'<div class="q" style="left:16mm;top:16mm;width:34mm;height:34mm">{qr(s["code"],34)}</div>','#e9d3a4' if col else '#fff','#6b4a1c' if col else K)
def sheet7(cards,front_,col,n,tot):
  cells=bg=m=''
  for i,s in enumerate(cards):
    r,c=divmod(i,3); c=c if front_ else 2-c   # оборот зеркально: переворот по длинному краю
    pos=f'left:{GX+c*CARD}mm;top:{GY+r*CARD}mm'
    if col: bg+=f'<div style="position:absolute;left:{GX+c*CARD-BL}mm;top:{GY+r*CARD-BL}mm;width:{CARD+2*BL}mm;height:{CARD+2*BL}mm;background:#e9d3a4"></div>'
    cells+=f'<div style="position:absolute;{pos}">{Afr(s,col) if front_ else Abk(s,col)}</div>'
  for i in range(4):
    x=GX+i*CARD
    for t in (GY-BL-5,GY+4*CARD+BL+1): m+=f'<i style="left:{x-.1}mm;top:{t}mm;width:.2mm;height:4mm"></i>'
  for i in range(5):
    y=GY+i*CARD
    for l in (.5,207): m+=f'<i style="top:{y-.1}mm;left:{l}mm;height:.2mm;width:2.5mm"></i>'
  return f'<section class="{"neon" if col else "bw"}">{bg}{cells}{m}<div class="lb">HITSTAR RUS · Восточный базар · {"цветные" if col else "чёрно-белые"} · лист {n} из {tot} · {"Лицо" if front_ else "Оборот"}</div></section>'
async def main7():
  P=[S7[i:i+12] for i in range(0,len(S7),12)]
  html=''.join(sheet7(c,f,col,i+1,len(P)) for col in (0,1) for i,c in enumerate(P) for f in (True,False))
  css=YF+FCSS+RD+CSS+'@page{size:210mm 297mm;margin:0}section{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always;background:#fff}section:last-child{page-break-after:auto}section>i{position:absolute;background:#555}.lb{position:absolute;left:20mm;top:5.5mm;font:400 2.6mm Oswald;color:#666;letter-spacing:.3mm}.neon .c,.neon .bd{border-radius:0}'
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=await b.new_page(viewport={'width':900,'height':1200})
    await pg.set_content(f'<!doctype html><html lang="ru"><meta charset="utf-8"><title>Hitstar RUS — Восточный базар</title><style>{css}</style><body>{html}</body></html>',timeout=120000)
    await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(1500);await pg.evaluate(FIT);await pg.wait_for_timeout(500)
    print('выходит за рамку:',await pg.evaluate('''()=>[...document.querySelectorAll(".a")].filter(e=>e.scrollWidth>e.clientWidth+1||e.scrollHeight>e.clientHeight+3||[...e.children].some(c=>c.offsetWidth>e.clientWidth)).map(e=>e.textContent)'''))
    print('не влезло:',sorted(set(await pg.evaluate(CHK))))
    await pg.pdf(path=ROOT+'/print/hitstar-rus-koloda-7.pdf',width='210mm',height='297mm',print_background=True,prefer_css_page_size=True);await b.close()
if __name__=='__main__': asyncio.run(main7())
