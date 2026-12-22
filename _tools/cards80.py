# PDF колоды 4 «Зарубежные 80-е»: карты 66 мм, в одном файле сначала чёрно-белые листы (диско-шар), потом цветные («Неон»).
# Запуск: python3 _tools/cards80.py  →  print/hitstar-rus-koloda-4.pdf   (нужны segno, playwright, шрифт Oswald)
import os,asyncio,json,math,random,segno,io,base64,re,subprocess
from playwright.async_api import async_playwright
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S=json.load(open(ROOT+'/data/songs-4.json'))['songs']
by={s['card']:s for s in S}
URL='https://vinograddd.github.io/hitstar-rus/?c='
def qr(code,mm):
  q=segno.make(URL+code,error='m',micro=False);b=io.BytesIO();q.save(b,kind='svg',border=0,dark='#000',xmldecl=False,svgns=True,omitsize=True)
  return f'<img style="width:{mm}mm;height:{mm}mm;display:block" src="data:image/svg+xml;base64,{base64.b64encode(b.getvalue()).decode()}">'
def grid(col,y0=54,w=.28,bg=''):
  o=f'<g stroke="{col}" stroke-width="{w}" fill="none">'
  for i in range(-14,15): o+=f'<path d="M{33+i*4} {y0}L{33+i*13} 67"/>'
  y=y0;d=.9
  while y<66: o+=f'<path d="M0 {y:.2f}H66"/>';y+=d;d*=1.42
  return o+'</g>'
def sun(cx,cy,r,fill):
  o=f'<clipPath id="sc{int(cy*10)}"><rect x="0" y="0" width="66" height="{cy}"/></clipPath><g clip-path="url(#sc{int(cy*10)})"><circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}"/>'
  return o+'</g>'
def cuts(cx,cy,r,col,n=4):
  return ''.join(f'<rect x="{cx-r}" y="{cy-1.1-i*r/5.2:.2f}" width="{2*r}" height="{.75-.13*i:.2f}" fill="{col}"/>' for i in range(n))
def ball(cx,cy,r,seed=3,rows=15):
  rr=random.Random(seed);o=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#15182e"/>'
  pal=['#ff5fd2','#58e1ff','#ffd95a','#a98bff','#ffffff']
  for i in range(rows):
    a0=-math.pi/2+math.pi*i/rows;a1=-math.pi/2+math.pi*(i+1)/rows
    n=max(4,int(2*rows*math.cos((a0+a1)/2)))
    for k in range(n):
      b0=-math.pi/2+math.pi*k/n;b1=-math.pi/2+math.pi*(k+1)/n;g=.06
      P=lambda a,b:(cx+r*math.cos(a)*math.sin(b),cy+r*math.sin(a))
      q=[P(a0+g*.35,b0+g*.35),P(a0+g*.35,b1-g*.35),P(a1-g*.35,b1-g*.35),P(a1-g*.35,b0+g*.35)]
      am,bm=(a0+a1)/2,(b0+b1)/2
      l=max(0,-.55*math.sin(am)-.5*math.sin(bm)*math.cos(am)+.55*math.cos(am)*math.cos(bm));l=.25+.6*l+rr.uniform(-.13,.13)
      v=int(max(40,min(255,60+l*210)));c=f'rgb({int(v*.88)},{int(v*.92)},{min(255,v+14)})'
      if rr.random()<.17: c=rr.choice(pal)
      o+=f'<path d="M'+'L'.join(f'{x:.2f} {y:.2f}' for x,y in q)+f'z" fill="{c}"/>'
  return o
def star(x,y,s,c='#fff'): return f'<path transform="translate({x} {y}) scale({s})" d="M0-3Q.25-.25 3 0Q.25.25 0 3Q-.25.25-3 0Q-.25-.25 0-3" fill="{c}"/>'
def tiles(y0):
  rr=random.Random(5);o='';pal=['#ff3fb4','#3fd0ff','#ffd13f','#8a5cff','#3fe08c','#ff7a3f'];ys=[y0,y0+2,y0+5,67]
  for r in range(3):
    for i in range(-7,7):
      f=lambda y,i:33+i*(5+(y-y0)*.75)
      a,b=ys[r],ys[r+1];o+=f'<path d="M{f(a,i):.1f} {a}L{f(a,i+1):.1f} {a}L{f(b,i+1):.1f} {b}L{f(b,i):.1f} {b}z" fill="{pal[(i*2+r*3)%6]}" stroke="#0b0d20" stroke-width=".35"/>'
  return o
CAS='<svg viewBox="0 0 74 46" style="width:8.4mm;height:5.2mm"><g fill="none" stroke="currentColor" stroke-width="4"><rect x="2" y="2" width="70" height="42" rx="6"/><circle cx="24" cy="22" r="7"/><circle cx="50" cy="22" r="7"/><path d="M31 29h12M18 44l5-9h28l5 9"/></g></svg>'
DEF='<defs><linearGradient id="gs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd23f"/><stop offset=".55" stop-color="#ff6a3d"/><stop offset="1" stop-color="#ff2f8f"/></linearGradient><linearGradient id="gn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a0b3d"/><stop offset=".8" stop-color="#5a1470"/><stop offset="1" stop-color="#c22b7d"/></linearGradient><radialGradient id="gd" cx=".5" cy=".9" r="1"><stop offset="0" stop-color="#3d3a9c"/><stop offset=".6" stop-color="#1a1d52"/><stop offset="1" stop-color="#0d0f2b"/></radialGradient></defs>'
CSS='''*{box-sizing:border-box;margin:0}body{background:transparent}
.c{width:66mm;height:66mm;position:relative;overflow:hidden;border-radius:4mm;font-family:Oswald;color:#000;background:#fff}
.c>svg.b{position:absolute;inset:0;width:66mm;height:66mm}
.bd{position:absolute;inset:0;border:.5mm solid #000;border-radius:4mm}
.a{position:absolute;left:0;right:0;text-align:center}
.hd{top:3.6mm;display:flex;justify-content:center;align-items:center;gap:1.8mm;font-weight:700;font-size:4.5mm;line-height:1;letter-spacing:.45mm}
.q{position:absolute;left:14mm;top:11.2mm;width:38mm;height:38mm}
.pl{background:#fff;border-radius:2.4mm;padding:2.4mm;left:11.6mm;top:10.4mm;width:42.8mm;height:42.8mm}.ti,.ar{text-wrap:balance}
.no{top:50.3mm;font-weight:600;font-size:3mm;line-height:4.6mm;letter-spacing:.3mm;text-transform:uppercase}
.no b{font-size:4.6mm;font-weight:700;margin-left:1.2mm}
.ar{top:4mm;height:12mm;padding:0 4mm;display:flex;align-items:center;justify-content:center;font-weight:700;text-transform:uppercase;letter-spacing:.2mm;line-height:1.08}
.yr{top:15.2mm;font-weight:700;font-size:23.5mm;line-height:23mm;letter-spacing:.5mm}
.ti{top:39.4mm;height:11.4mm;padding:0 4mm;display:flex;align-items:center;justify-content:center;font-weight:500;line-height:1.1}
.t1{-webkit-text-stroke:2mm #000;color:#000}.t2{-webkit-text-stroke:.7mm #fff;color:#fff}.t3{-webkit-text-stroke:.3mm #000;color:transparent}'''
def fs(t,sizes): 
  for n,s in sizes:
    if len(t)<=n: return s
  return sizes[-1][1]
def front(v,s):
  q=qr(s['code'],38);H=lambda col:f'<div class="a hd" style="color:{col}">{CAS}HITSTAR RUS</div>'
  N=lambda col,top='':f'<div class="a no" style="color:{col};{top}">Зарубежные 80-е<b>№ {s["card"]}</b></div>'
  if v==1: return f'<div class="c"><svg class="b" viewBox="0 0 66 66">{grid("#000",56.4,.3)}<path d="M0 56.4H66" stroke="#000" stroke-width=".9"/></svg>{H("#000")}<div class="q">{q}</div>{N("#000")}<div class="bd"></div></div>'
  if v==2: return f'<div class="c"><svg class="b" viewBox="0 0 66 66">{DEF}<rect width="66" height="66" fill="url(#gn)"/>{"".join(star(x,y,k) for x,y,k in((5,14,.35),(60,20,.45),(7,33,.3),(59,41,.3),(4,46,.4)))}<rect y="60.2" width="66" height="8" fill="#1a0533"/>{grid("#ff4fd2",60.2,.35)}</svg>{H("#fff")}<div class="q pl" style="top:9.9mm;box-shadow:0 0 0 .6mm #29e3ff,0 0 3mm 1mm rgba(41,227,255,.75)">{q}</div>{N("#fff","top:54.2mm")}</div>'
  if v==3: return f'<div class="c"><svg class="b" viewBox="0 0 66 66">{DEF}{grid("#ff2f8f",57,.35)}<path d="M0 57H66" stroke="#ff2f8f" stroke-width=".9"/></svg>{H("#5b1a8c")}<div class="q">{q}</div>{N("#5b1a8c","top:50.6mm")}<div class="bd" style="border-color:#5b1a8c"></div></div>'
  rays=''.join(f'<path d="M33 32L{33+80*math.cos(a):.1f} {32+80*math.sin(a):.1f}L{33+80*math.cos(a+.16):.1f} {32+80*math.sin(a+.16):.1f}z" fill="{c}" opacity=".32"/>' for a,c in [(i*math.pi/6,['#ff5fd2','#58e1ff','#ffd95a','#a98bff'][i%4]) for i in range(12)])
  return f'<div class="c"><svg class="b" viewBox="0 0 66 66">{DEF}<rect width="66" height="66" fill="url(#gd)"/>{rays}{ball(33,32,30.5,3,19)}{star(8,12,.9)}{star(57,50,.8)}{star(59,13,.5)}<rect width="66" height="9.6" fill="#0d0f2b" opacity=".82"/><rect y="54.6" width="66" height="12" fill="#0d0f2b" opacity=".88"/></svg><div class="a hd" style="color:#fff;top:2.4mm">{CAS}HITSTAR RUS</div><div class="q pl" style="top:11mm">{q}</div>{N("#fff","top:58mm")}</div>'
def back(v,s):
  a,t,y=s['artist'],'«'+s['title']+'»',s['year']
  A=lambda col:f'<div class="a ar" style="color:{col};font-size:{fs(a,[(14,6.4),(19,5.6),(99,4.6)])}mm">{a}</div>'
  T=lambda col,x='':f'<div class="a ti" style="color:{col};font-size:{fs(t,[(18,5.9),(23,5.3),(99,4.6)])}mm;{x}">{t}</div>'
  if v==1: return f'<div class="c"><svg class="b" viewBox="0 0 66 66">{sun(33,57.5,6,"#000")}{cuts(33,57.5,6,"#fff",3)}{grid("#000",57.5,.3)}<path d="M0 57.5H66" stroke="#000" stroke-width=".9"/></svg>{A("#000")}<div class="a yr t1">{y}</div><div class="a yr t2">{y}</div><div class="a yr t3">{y}</div>{T("#000")}<div class="bd"></div></div>'
  if v==2: return f'<div class="c"><svg class="b" viewBox="0 0 66 66">{DEF}<rect width="66" height="66" fill="url(#gn)"/>{sun(33,58,7.6,"url(#gs)")}{cuts(33,58,7.6,"#7a1a77",3)}<rect y="58" width="66" height="9" fill="#1a0533"/>{grid("#ff4fd2",58,.35)}</svg>{A("#8ff3ff")}<div class="a yr" style="color:#ffeafa;text-shadow:0 0 .8mm #ff3cc8,0 0 2.2mm #ff3cc8,0 0 4mm #ff3cc8">{y}</div>{T("#fff","top:39mm;height:10.6mm")}</div>'
  if v==3: return f'<div class="c"><svg class="b" viewBox="0 0 66 66">{DEF}{sun(33,58,7,"url(#gs)")}{cuts(33,58,7,"#fff",3)}{grid("#ff2f8f",58,.35)}<path d="M0 58H66" stroke="#ff2f8f" stroke-width=".9"/></svg>{A("#5b1a8c")}<div class="a yr" style="background:linear-gradient(#ffb52e,#ff5a3d 50%,#e81e86);-webkit-background-clip:text;color:transparent">{y}</div>{T("#5b1a8c")}<div class="bd" style="border-color:#5b1a8c"></div></div>'
  rays=''.join(f'<path d="M33 66L{33+90*math.cos(a):.1f} {66+90*math.sin(a):.1f}L{33+90*math.cos(a+.13):.1f} {66+90*math.sin(a+.13):.1f}z" fill="{c}" opacity=".3"/>' for a,c in [(-math.pi+.15+i*.38,['#ff5fd2','#58e1ff','#ffd95a','#a98bff'][i%4]) for i in range(8)])
  return f'<div class="c"><svg class="b" viewBox="0 0 66 66">{DEF}<rect width="66" height="66" fill="url(#gd)"/>{rays}{ball(33,68,17,4,15)}{star(7,55,.9)}{star(59,57,.7)}{star(55,49,.4)}</svg>{A("#fff")}<div class="a yr" style="color:#ffd95a;text-shadow:0 .7mm 0 #c2367f">{y}</div>{T("#fff","top:38.4mm;height:11.4mm")}</div>'

def bball(cx,cy,r,rows=13,seed=2):
  rr=random.Random(seed);o=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#000"/>'
  for i in range(rows):
    a0=-math.pi/2+math.pi*i/rows;a1=a0+math.pi/rows;n=max(4,int(2*rows*math.cos((a0+a1)/2)))
    for k in range(n):
      b0=-math.pi/2+math.pi*k/n;b1=b0+math.pi/n;g=.022
      P=lambda a,b:(cx+r*.985*math.cos(a)*math.sin(b),cy+r*.985*math.sin(a))
      am,bm=(a0+a1)/2,(b0+b1)/2;l=-.55*math.sin(am)-.5*math.sin(bm)*math.cos(am)+.6*math.cos(am)*math.cos(bm)+rr.uniform(-.38,.38)
      if l<.12: continue
      q=[P(a0+g,b0+g),P(a0+g,b1-g),P(a1-g,b1-g),P(a1-g,b0+g)]
      o+='<path d="M'+'L'.join(f'{x:.2f} {y:.2f}' for x,y in q)+'z" fill="#fff"/>'
  return o
def sq(pts): return ' '.join(f'{x},{y}' for x,y in pts)
def zig(x,y,n,w,h,sw=.9,rot=0): return f'<polyline transform="rotate({rot} {x} {y})" points="{sq([(x+i*w,y+(h if i%2 else 0)) for i in range(n)])}" fill="none" stroke="#000" stroke-width="{sw}" stroke-linejoin="miter"/>'
def dots(x,y,c,r,st=1.9,d=.42): return ''.join(f'<circle cx="{x+i*st}" cy="{y+j*st}" r="{d}"/>' for i in range(c) for j in range(r))
def reel(cx,cy,r): return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="#000" stroke-width=".7"/><circle cx="{cx}" cy="{cy}" r="{r*.5}" fill="none" stroke="#000" stroke-width=".5"/>'+''.join(f'<rect x="{cx-.45}" y="{cy-r*.5}" width=".9" height="{r*.24}" transform="rotate({k*60} {cx} {cy})"/>' for k in range(6))
SV=lambda x:f'<svg class="b" viewBox="0 0 66 66">{x}</svg>'
BD='<div class="bd"></div>'
HH=lambda st='':f'<div class="a hd" style="{st}">{CAS}HITSTAR RUS</div>'
def NN(s,st=''): return f'<div class="a no" style="{st}">Зарубежные 80-е<b>№ {s["card"]}</b></div>'
def AT(s,a='',t=''):
  A,T=s['artist'],'«'+s['title']+'»'
  return f'<div class="a ar" style="font-size:{fs(A,[(14,6.4),(19,5.6),(99,4.6)])}mm;{a}">{A}</div><div class="a ti" style="font-size:{fs(T,[(18,5.9),(23,5.3),(99,4.6)])}mm;{t}">{T}</div>'
def wrays(cx,cy,n,a0,a1,gap=.5,R=90):
  st=(a1-a0)/n
  return ''.join(f'<path d="M{cx} {cy}L{cx+R*math.cos(a0+i*st):.1f} {cy+R*math.sin(a0+i*st):.1f}L{cx+R*math.cos(a0+(i+gap)*st):.1f} {cy+R*math.sin(a0+(i+gap)*st):.1f}z" fill="url(#ht)"/>' for i in range(n))
HT='<defs><pattern id="ht" width="1.5" height="1.5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><circle cx=".75" cy=".75" r=".27"/></pattern><pattern id="hl" width="1.3" height="1.3" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)"><rect width=".5" height="1.3"/></pattern></defs>'
def bulbs(x,y,w,h,n1,n2,r=.95):
  p=[(x+w*i/n1,y) for i in range(n1+1)]+[(x+w*i/n1,y+h) for i in range(n1+1)]+[(x,y+h*i/n2) for i in range(1,n2)]+[(x+w,y+h*i/n2) for i in range(1,n2)]
  return ''.join(f'<circle cx="{a:.2f}" cy="{b:.2f}" r="{r}" fill="#fff" stroke="#000" stroke-width=".45"/>' for a,b in p)
def lines(cx,cy,r0,r1,angs,w=.55): return ''.join(f'<path d="M{cx+r0*math.cos(a):.1f} {cy+r0*math.sin(a):.1f}L{cx+r1*math.cos(a):.1f} {cy+r1*math.sin(a):.1f}" stroke="#000" stroke-width="{w}" stroke-linecap="round"/>' for a in angs)
BIG=lambda s:AT(s,"top:3.6mm;font-weight:700","top:39mm;height:12mm;font-weight:600")
def yr(s): return f'<div class="a yr" style="font-size:24.5mm">{s["year"]}</div>'
def A1(s): # чистый фон, короткие лучики только вокруг шара
  an=[-math.pi+.12+i*(math.pi-.24)/12 for i in range(13)]
  an=[a for a in an if abs(a+math.pi/2)>.5]
  return f'<div class="c">{SV(bball(33,67.5,14.6,13,5)+lines(33,67.5,16.6,20.5,an)+star(7.5,55,.95,"#000")+star(59,56,.75,"#000")+star(13,61.5,.4,"#000")+star(53.5,61,.45,"#000"))}{BIG(s)}{yr(s)}{BD}</div>'
def FF(s,rays):
  R=lines(33,30.2,30.2,33,[i*math.pi/18 for i in range(36)],.5) if not rays else ''
  return f'<div class="c">{SV(R+bball(33,30.2,28.6,17)+star(5,50.5,.75,"#000")+star(61.5,50,.6,"#000")+star(60.6,11.8,.45,"#000")+star(5,12.4,.5,"#000")+"<rect x=.4 width=65.2 y=.4 height=8.6 fill=#fff /><rect x=.4 y=54.8 width=65.2 height=10.8 fill=#fff />")}{HH("top:2.4mm")}<div class="q pl" style="top:10.6mm;border:.5mm solid #000">{qr(s["code"],37)}</div>{NN(s,"top:56.6mm;font-size:3.5mm").replace("<b>",'<b style="font-size:5.4mm">')}{BD}</div>'

CARD=66;GX=6;GY=16.5;BL=2.5
def neon_bg():  # фон с запасом под обрезку
  return f'<svg style="position:absolute;left:-{BL}mm;top:-{BL}mm;width:{CARD+2*BL}mm;height:{CARD+2*BL}mm" viewBox="-{BL} -{BL} {CARD+2*BL} {CARD+2*BL}">{DEF}<rect x="-{BL}" y="-{BL}" width="{CARD+2*BL}" height="{CARD+2*BL}" fill="url(#gn)"/><rect x="-{BL}" y="58" width="{CARD+2*BL}" height="12" fill="#1a0533"/></svg>'
def sheet(cards,face,mode,n,tot):
  cells='';bg=''
  for i,s in enumerate(cards):
    r,c=divmod(i,3); c=2-c if face=='Оборот' else c   # оборот зеркально: печать с переворотом по длинному краю
    pos=f'left:{GX+c*CARD}mm;top:{GY+r*CARD}mm'
    h=(FF(s,True) if face=='Лицо' else A1(s)) if mode=='bw' else (front(2,s) if face=='Лицо' else back(2,s))
    if mode=='neon': bg+=f'<div style="position:absolute;{pos}">{neon_bg()}</div>'
    cells+=f'<div style="position:absolute;{pos}">{h}</div>'
  m=''
  for i in range(4):
    x=GX+i*CARD
    for t in (GY-BL-5,GY+4*CARD+BL+1): m+=f'<i style="left:{x-.1}mm;top:{t}mm;width:.2mm;height:4mm"></i>'
  for i in range(5):
    y=GY+i*CARD
    for l in (.5,207): m+=f'<i style="top:{y-.1}mm;left:{l}mm;height:.2mm;width:2.5mm"></i>'
  nm='чёрно-белые' if mode=='bw' else 'цветные «Неон»'
  return f'<section class="{mode}">{bg}{cells}{m}<div class="lb">HITSTAR RUS · Зарубежные 80-е · {nm} · лист {n} из {tot} · {face}</div></section>'
async def main():
  P=[S[i:i+12] for i in range(0,len(S),12)]
  html=''.join(sheet(c,f,mode,i+1,len(P)) for mode in ('bw','neon') for i,c in enumerate(P) for f in ('Лицо','Оборот'))
  css=CSS+'@page{size:210mm 297mm;margin:0}section{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always;background:#fff}section:last-child{page-break-after:auto}section>i{position:absolute;background:#555}.lb{position:absolute;left:20mm;top:5.5mm;font:400 2.6mm Oswald;color:#666;letter-spacing:.3mm}.neon .c{border-radius:0}'
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=await b.new_page(viewport={'width':900,'height':1200})
    await pg.set_content(f'<!doctype html><html lang="ru"><meta charset="utf-8"><title>Hitstar RUS — Зарубежные 80-е</title><style>{css}</style><body>{html}</body></html>');await pg.wait_for_timeout(1500)
    bad=await pg.evaluate("""()=>{const o=[];document.querySelectorAll('.ar,.ti').forEach(e=>{const r=document.createRange();r.selectNodeContents(e);const a=r.getBoundingClientRect(),b=e.closest('.c').getBoundingClientRect(),k=b.width/66;if(a.left<b.left+2.5*k||a.right>b.right-2.5*k||a.height>12.2*k)o.push(e.className+' '+e.textContent+' '+(a.height/k).toFixed(1))});return o}""")
    print('не влезло:',bad)
    await pg.pdf(path=ROOT+'/print/hitstar-rus-koloda-4.pdf',width='210mm',height='297mm',print_background=True,prefer_css_page_size=True);await b.close()
if __name__=='__main__': asyncio.run(main())
