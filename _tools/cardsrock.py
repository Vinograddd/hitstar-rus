# PDF колоды 5 «Русский рок»: карты 66 мм, стиль «Концерт». Сначала чёрно-белые листы, потом цветные.
# Запуск: python3 _tools/cardsrock.py  →  print/hitstar-rus-koloda-5.pdf   (шрифт Rubik Dirt, OFL, лежит в _tools/fonts)
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cards100 import *
S5=sorted(json.load(open(ROOT+'/data/songs-5.json'))['songs'],key=lambda s:s['card'])
RD=''.join(f'@font-face{{font-family:"rubik-dirt";unicode-range:{u};src:url(data:font/woff2;base64,{base64.b64encode(open(f"{ROOT}/_tools/fonts/rubik-dirt-{n}.woff2","rb").read()).decode()}) format("woff2")}}' for n,u in(('latin','U+0-2FF,U+2000-206F'),('cyrillic','U+400-4FF')))
SKY='<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d1b45"/><stop offset="1" stop-color="#e8603c"/></linearGradient><radialGradient id="sg" cx=".5" cy="1" r="1"><stop offset="0" stop-color="#ff5a1f"/><stop offset=".35" stop-color="#b3161f"/><stop offset=".8" stop-color="#2a0810"/><stop offset="1" stop-color="#14060a"/></radialGradient></defs>'
def guitar(x,y,k,rot,b,p,n,w):
  return f'<g transform="translate({x} {y}) rotate({rot}) scale({k})"><path d="M-1 -6V-26H1V-6z" fill="{n}"/><path d="M-1.3 -26L-1.9 -32.4L.6 -33.6L2 -31.6L1.3 -26z" fill="{b}"/><path d="M-1.6 -6.5C-2.4 -9.8 -5.8 -10.4 -6.6 -7.8C-7.2 -5.4 -5 -3.6 -5 -1C-5 1.4 -7.4 2.6 -7.4 6C-7.4 10.4 -3.6 12 0 12C3.8 12 7.4 10.2 7.4 5.8C7.4 2.6 5 1.6 5 -1C5 -3.4 6.6 -5 5.8 -7.2C5 -9.2 2.6 -8.6 1.6 -5.6z" fill="{b}"/><path d="M-3 -3.4C-3.6 0 -4.6 2.4 -4 5.6C-2 8 2.4 7.6 4.6 5C3.4 2 3.4 -1 3 -3.4z" fill="{p}"/><path d="M-1 -5V2H1V-5z" fill="{n}"/><rect x="-2.4" y="1.6" width="4.8" height="1.2" fill="{b}"/><rect x="-2.4" y="4.2" width="4.8" height="1.2" fill="{b}"/><rect x="-2" y="7.6" width="4" height="1" fill="{w}"/><path d="M-1.9 -31.6h-1.1M-1.7 -29.6h-1.1M-1.5 -27.6h-1.1" stroke="{b}" stroke-width=".7"/></g>'
def ink(s,ac,yc,tc,font,ys='',nb='#fff',nc=K,tt='top:39.4mm;height:11.4mm;',at='top:3.4mm;'):
  A,T=s['artist'],'«'+s['title']+'»'
  return f'<div class="a ar" style="{at}padding:0 6mm;color:{ac};font-size:{fs(A,[(13,6.4),(17,5),(26,4.7),(99,4)])}mm">{A}</div><div class="a yy" style="color:{yc};font-family:{font};{ys}"><span>{s["year"]}</span></div><div class="a ti" style="{tt}padding:0 5mm;font-weight:600;color:{tc};font-size:{fs(T,[(18,5.7),(22,5.1),(36,4.5),(99,4)])}mm">{T}</div><div class="nn" style="background:{nb};color:{nc}">№ {s["card"]}</div>'
def ft(c,t='55.6mm',f='Oswald',z=6.4): return f'<div class="a" style="top:{t};height:9.6mm;display:flex;align-items:center;justify-content:center;color:{c};font:700 {z}mm {f};text-transform:uppercase;letter-spacing:.6mm">Русский рок</div>'
def crowd2(c,seed,y,n,k,flame=None,arms=.6,avoid=()):
  r=random.Random(seed);o=fl='';st=70/n
  for i in range(n):
    x=-1+i*st+r.uniform(-.5,.5);hy=y+r.uniform(-1.1,1.1);R=1.6*k
    o+=f'<ellipse cx="{x:.2f}" cy="{hy:.2f}" rx="{R*.88:.2f}" ry="{R*1.08:.2f}" fill="{c}"/><path d="M{x-2.9*k:.2f} 68V{hy+4.3*k:.2f}C{x-2.8*k:.2f} {hy+2.4*k:.2f} {x-.9*k:.2f} {hy+2.3*k:.2f} {x-.7*k:.2f} {hy+1*k:.2f}H{x+.7*k:.2f}C{x+.9*k:.2f} {hy+2.3*k:.2f} {x+2.8*k:.2f} {hy+2.4*k:.2f} {x+2.9*k:.2f} {hy+4.3*k:.2f}V68z" fill="{c}"/>'
    if r.random()>arms or any(a<x<b for a,b in avoid): continue
    sd=r.choice((-1,1));sx,sy=x+sd*2.3*k,hy+3.7*k;ex,ey=x+sd*r.uniform(3,3.7)*k,hy-.2*k;hx,h=x+sd*r.uniform(1.8,3)*k,hy-r.uniform(3.6,5.4)*k
    o+=f'<path d="M{sx:.2f} {sy:.2f}L{ex:.2f} {ey:.2f}L{hx:.2f} {h:.2f}" stroke="{c}" stroke-width="{1.35*k:.2f}" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'
    m=r.random()
    if flame and m<.38:
      o+=f'<circle cx="{hx:.2f}" cy="{h:.2f}" r="{.95*k:.2f}" fill="{c}"/><rect x="{hx-.42*k:.2f}" y="{h-1.9*k:.2f}" width="{.84*k:.2f}" height="{1.5*k:.2f}" fill="{c}"/>'
      fl+=(f'<circle cx="{hx:.2f}" cy="{h-3*k:.2f}" r="2.2" fill="{flame[1]}" opacity=".3"/>' if flame[1] else '')+f'<path d="M{hx:.2f} {h-4.6*k:.2f}C{hx+1.25*k:.2f} {h-3.2*k:.2f} {hx+.8*k:.2f} {h-2.05*k:.2f} {hx:.2f} {h-2.05*k:.2f}C{hx-.8*k:.2f} {h-2.05*k:.2f} {hx-1.1*k:.2f} {h-3.2*k:.2f} {hx:.2f} {h-4.6*k:.2f}z" fill="{flame[0]}" {flame[2]}/>'
    elif m<.8: # «коза»
      o+=f'<circle cx="{hx:.2f}" cy="{h:.2f}" r="{1.0*k:.2f}" fill="{c}"/>'+''.join(f'<path d="M{hx+q*k:.2f} {h-.3*k:.2f}L{hx+q*1.35*k:.2f} {h-2.5*k:.2f}" stroke="{c}" stroke-width="{.62*k:.2f}" stroke-linecap="round"/>' for q in(-.66,.66))
    else: o+=f'<rect x="{hx-1*k:.2f}" y="{h-1.1*k:.2f}" width="{2*k:.2f}" height="{2*k:.2f}" rx="{.6*k:.2f}" fill="{c}"/>'
  return o+fl
def hero(x,y,k,c,g,g2):  # гитарист: ноги врозь, гриф вверх
  return f'<g transform="translate({x} {y}) scale({k})"><g stroke="{c}" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M-.9 -8L-3.4 -4L-4.3 0H-5.6M.9 -8L3.2 -4.2L4.6 0H5.9" stroke-width="1.9"/><path d="M-2 -14.6L-4.6 -11.6L-1.6 -10" stroke-width="1.35"/><path d="M2 -14.6L5 -13.2L5.9 -14.6" stroke-width="1.35"/></g><path d="M-2.7 -15.4Q0 -16.6 2.7 -15.4L1.9 -7.4H-1.9z" fill="{c}"/><path d="M-1.9 -19.4C-2 -21.6 2 -21.8 2 -19.3C2.8 -18.4 2.4 -16.6 3 -15.6C1.6 -15.8 1.4 -16.2 1 -16.2H-1C-1.4 -16 -2 -15.6 -3 -15.8C-2.2 -16.8 -2.6 -18.4 -1.9 -19.4z" fill="{c}"/></g>'+guitar(x-1.3*k,y-9.6*k,.36*k,58,g,g2,g,g2)
def stack(x,y,c,l,flip=1): # колонка-стек
  return f'<rect x="{x}" y="{y}" width="8" height="4" rx=".4" fill="{c}"/><rect x="{x}" y="{y+4.3}" width="8" height="9" rx=".4" fill="{c}"/>'+''.join(f'<circle cx="{x+a}" cy="{y+b}" r="1.55" fill="none" stroke="{l}" stroke-width=".4"/>' for a in(2.2,5.8) for b in(6.6,10.4))+f'<path d="M{x+1} {y+2.6}h6" stroke="{l}" stroke-width=".4"/>'+''.join(f'<circle cx="{x+1.4+i*1.3}" cy="{y+1.4}" r=".3" fill="{l}"/>' for i in range(5))
def lamp(x,y,rot,c,l): return f'<path d="M{x} -1V{y}" stroke="{c}" stroke-width=".7"/><g transform="translate({x} {y}) rotate({rot})"><path d="M-1.3 -1.2H1.3L2.1 2.6H-2.1z" fill="{c}"/><path d="M-2.1 2.6H2.1" stroke="{l}" stroke-width=".9"/></g>'
def scene(col,seed,back):
  o=SKY.replace('</defs>','<linearGradient id="bm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe2a0" stop-opacity=".5"/><stop offset=".45" stop-color="#ffcf6b" stop-opacity=".16"/><stop offset="1" stop-color="#ffcf6b" stop-opacity="0"/></linearGradient><radialGradient id="hl2" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffc23f"/><stop offset=".4" stop-color="#ff7a1f" stop-opacity=".8"/><stop offset="1" stop-color="#ff4a1f" stop-opacity="0"/></radialGradient></defs>')+'<rect width="66" height="66" fill="url(#sg)"/>' if col else ''
  if col: o+='<path d="M4.2 4L7 62L33 62z" fill="url(#bm)"/><path d="M61.8 4L33 62L59 62z" fill="url(#bm)"/>'+'<ellipse cx="33" cy="56" rx="21" ry="13" fill="url(#hl2)"/>'*back
  return o
def BK(s,col,big):
  d='#0c0507' if col else K
  sv=scene(col,0,1)+lamp(5,2.6,-24,d if col else K,'#ffe9a8' if col else '#fff')+lamp(61,2.6,24,d if col else K,'#ffe9a8' if col else '#fff')
  sv+=stack(11.2,51.2,'#2a0a10' if col else K,'#a8323a' if col else '#fff')+stack(46.8,51.2,'#2a0a10' if col else K,'#a8323a' if col else '#fff')
  sv+=hero(33,63.4,.62,d,d if col else K,'#ffcf6b' if col else '#fff')
  fl=('#ffe06b','#ffb52e','') if col else ('#fff','','stroke="#000" stroke-width=".35"')
  sv+=(crowd2('#4a0d14',11+s['card'],61.6,15,.62,None,.0) if col else '')+crowd2(d,s['card']*7+3,63.6,15,.8,fl,1,((8,22.6),(25,41),(43.6,70)))
  ys='-webkit-text-stroke:.34mm currentColor;'+('text-shadow:.5mm .6mm 0 #5a0a10,.25mm .3mm 0 #5a0a10;' if col else '')
  return card(sv,ink(s,'#fff' if col else K,'#ffd23f' if col else K,'#fff' if col else K,'rubik-dirt',ys,'#0c0507' if col else '#fff','#fff' if col else K,at='top:3.6mm;'),'#14060a' if col else '#fff','#0c0507' if col else K)
def FR(s,col):
  d='#0c0507' if col else K;fl=('#ffe06b','#ffb52e','') if col else ('#fff','','stroke="#000" stroke-width=".35"')
  sv=scene(col,0,0)+lamp(5,2.6,-24,d,'#ffe9a8' if col else '#fff')+lamp(61,2.6,24,d,'#ffe9a8' if col else '#fff')
  a,l=('#2a0a10','#a8323a') if col else (K,'#fff')
  sv+=stack(1.6,33,a,l)+stack(56.4,33,a,l)
  sv+=crowd2(d,5,50.6,12,.95,fl,0)+f'<rect y="54.4" width="66" height="13" fill="{d}"/>'
  return card(sv,hd('#fff' if col else K,'2.7mm')+Q(s,'10.4mm','' if col else 'border:.6mm solid #000;')+ft('#ffd23f' if col else '#fff','55mm','rubik-dirt',7).replace('letter-spacing','-webkit-text-stroke:.12mm currentColor;letter-spacing'),'#14060a' if col else '#fff',d)
def sheet5(cards,front_,col,n,tot):
  cells=bg=m=''
  for i,s in enumerate(cards):
    r,c=divmod(i,3); c=c if front_ else 2-c   # оборот зеркально: переворот по длинному краю
    pos=f'left:{GX+c*CARD}mm;top:{GY+r*CARD}mm'
    if col: bg+=f'<div style="position:absolute;left:{GX+c*CARD-BL}mm;top:{GY+r*CARD-BL}mm;width:{CARD+2*BL}mm;height:{CARD+2*BL}mm;background:linear-gradient(#14060a,#2a0810 30%,#7a1219 75%,#0c0507 94%)"></div>'
    cells+=f'<div style="position:absolute;{pos}">{FR(s,col) if front_ else BK(s,col,1)}</div>'
  for i in range(4):
    x=GX+i*CARD
    for t in (GY-BL-5,GY+4*CARD+BL+1): m+=f'<i style="left:{x-.1}mm;top:{t}mm;width:.2mm;height:4mm"></i>'
  for i in range(5):
    y=GY+i*CARD
    for l in (.5,207): m+=f'<i style="top:{y-.1}mm;left:{l}mm;height:.2mm;width:2.5mm"></i>'
  return f'<section class="{"neon" if col else "bw"}">{bg}{cells}{m}<div class="lb">HITSTAR RUS · Русский рок · {"цветные" if col else "чёрно-белые"} · лист {n} из {tot} · {"Лицо" if front_ else "Оборот"}</div></section>'
async def main5():
  P=[S5[i:i+12] for i in range(0,len(S5),12)]
  html=''.join(sheet5(c,f,col,i+1,len(P)) for col in (0,1) for i,c in enumerate(P) for f in (True,False))
  css=FCSS+RD+CSS+'@page{size:210mm 297mm;margin:0}section{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always;background:#fff}section:last-child{page-break-after:auto}section>i{position:absolute;background:#555}.lb{position:absolute;left:20mm;top:5.5mm;font:400 2.6mm Oswald;color:#666;letter-spacing:.3mm}.neon .c,.neon .bd{border-radius:0}'
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=await b.new_page(viewport={'width':900,'height':1200})
    await pg.set_content(f'<!doctype html><html lang="ru"><meta charset="utf-8"><title>Hitstar RUS — Русский рок</title><style>{css}</style><body>{html}</body></html>',timeout=120000)
    await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(1500);await pg.evaluate(FIT);await pg.wait_for_timeout(500)
    print('не влезло:',sorted(set(await pg.evaluate(CHK))))
    await pg.pdf(path=ROOT+'/print/hitstar-rus-koloda-5.pdf',width='210mm',height='297mm',print_background=True,prefer_css_page_size=True);await b.close()
if __name__=='__main__': asyncio.run(main5())
