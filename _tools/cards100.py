# PDF колоды 1 «100 лет хитов»: карты 66 мм, оборот — афиша своей эпохи (7 стилей).
# В одном файле сначала чёрно-белые листы, потом цветные. Шрифты цифр — свободные (OFL), лежат в _tools/fonts.
# Запуск: python3 _tools/cards100.py  →  print/hitstar-rus-koloda-1.pdf
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cards80 import *
S1=json.load(open(ROOT+'/data/songs.json'))['songs'];K='#000'
def disc(cx,cy,r,lab,ink='#17120f',gro='#4a423c',lw=.18):
  o=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{ink}"/>'
  k=r*.42
  while k<r*.96: o+=f'<circle cx="{cx}" cy="{cy}" r="{k:.2f}" fill="none" stroke="{gro}" stroke-width="{lw}"/>';k+=r*.055
  return o+f'<circle cx="{cx}" cy="{cy}" r="{r*.34}" fill="{lab}"/><circle cx="{cx}" cy="{cy}" r="{r*.045}" fill="#fff"/>'
def era(y): return 0 if y<1940 else 1 if y<1960 else 2 if y<1980 else 3 if y<1990 else 4 if y<2000 else 5 if y<2010 else 6
def hd(c,top='2.8mm'): return f'<div class="a hd" style="top:{top};color:{c}">{CAS}HITSTAR RUS</div>'
def card(svg,rest,bg='#fff',bd=None): return f'<div class="c" style="background:{bg}">{SV(svg)}{rest}'+(f'<div class="bd" style="border-color:{bd}"></div>' if bd else '')+'</div>'
def Q(s,top='10.8mm',brd=''): return f'<div class="q pl" style="top:{top};{brd}">{qr(s["code"],37.5)}</div>'
FN=['limelight','lobster','shrikhand','audiowide','bungee','russo-one','unbounded']
def ff(n):
  w='900' if n=='unbounded' else '400';p=f'{ROOT}/_tools/fonts/{n}.woff2'
  return f'@font-face{{font-family:"{n}";src:url(data:font/woff2;base64,{base64.b64encode(open(p,"rb").read()).decode()}) format("woff2")}}'
FCSS=''.join(ff(n) for n in FN)+'.nn{position:absolute;right:2.6mm;bottom:2mm;font-weight:600;font-size:2.7mm;line-height:1;padding:.7mm 1.1mm .8mm;border-radius:1mm;letter-spacing:.1mm}.yy{top:14.6mm;height:25mm;display:flex;align-items:center;justify-content:center;line-height:1;white-space:nowrap}.yy span{display:inline-block}'
def burst(x,y,r,c,n=8,w=.5): return ''.join(f'<path d="M{x} {y}L{x+(r if i%2 else r*.6)*math.cos(i*math.pi/n):.2f} {y+(r if i%2 else r*.6)*math.sin(i*math.pi/n):.2f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/><circle cx="{x+(r if i%2 else r*.6)*math.cos(i*math.pi/n):.2f}" cy="{y+(r if i%2 else r*.6)*math.sin(i*math.pi/n):.2f}" r="{w*.95}" fill="{c}"/>' for i in range(2*n))
def fan(cx,cy,r,c1,c2,n=17,a0=-math.pi,a1=0):
  st=(a1-a0)/n
  return ''.join(f'<path d="M{cx} {cy}L{cx+r*math.cos(a0+i*st):.2f} {cy+r*math.sin(a0+i*st):.2f}A{r} {r} 0 0 1 {cx+r*math.cos(a0+(i+1)*st):.2f} {cy+r*math.sin(a0+(i+1)*st):.2f}z" fill="{c1 if i%2 else c2}"/>' for i in range(n))
def flower(x,y,r,c,c2): return ''.join(f'<ellipse cx="{x}" cy="{y-r*.62}" rx="{r*.33}" ry="{r*.42}" transform="rotate({k*60} {x} {y})" fill="{c}"/>' for k in range(6))+f'<circle cx="{x}" cy="{y}" r="{r*.3}" fill="{c2}"/>'
def cd(cx,cy,r,col=True):
  if not col: return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="#000" stroke-width=".9"/>'+''.join(f'<path d="M{cx+r*.36*math.cos(a):.2f} {cy+r*.36*math.sin(a):.2f}L{cx+r*.94*math.cos(a-.1):.2f} {cy+r*.94*math.sin(a-.1):.2f}L{cx+r*.94*math.cos(a+.1):.2f} {cy+r*.94*math.sin(a+.1):.2f}z"/>' for a in(-2.7,-2.42,-2.14,-1,-.72,-.44))+f'<circle cx="{cx}" cy="{cy}" r="{r*.32}" fill="#fff" stroke="#000" stroke-width=".7"/><circle cx="{cx}" cy="{cy}" r="{r*.13}" fill="#fff" stroke="#000" stroke-width=".7"/>'
  P=['#ff5f8f','#ffb14a','#fff06a','#7af0a0','#5fd8ff','#8f8bff','#e58bff'];n=42;o=''
  for i in range(n):
    a=-math.pi+i*math.pi/n;o+=f'<path d="M{cx} {cy}L{cx+r*math.cos(a):.2f} {cy+r*math.sin(a):.2f}L{cx+r*math.cos(a+math.pi/n+.01):.2f} {cy+r*math.sin(a+math.pi/n+.01):.2f}z" fill="{P[i%7] if (i//7)%2==0 else "#dfe6ee"}"/>'
  return o+f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#fff" stroke-width=".7"/><circle cx="{cx}" cy="{cy}" r="{r*.33}" fill="#eef2f7" stroke="#9fb0c4" stroke-width=".4"/><circle cx="{cx}" cy="{cy}" r="{r*.13}" fill="#1c2f9c"/>'
def cassette(x,y,w,body,lab,acc,rl='#fff'):
  k=w/40
  return f'<g transform="translate({x-w/2} {y}) scale({k})"><rect width="40" height="25" rx="2" fill="{body}"/><rect x="3" y="2.6" width="34" height="16" rx="1" fill="{lab}"/><rect x="3" y="4.4" width="34" height="2.6" fill="{acc}"/><rect x="8" y="8.6" width="24" height="7.6" rx="3.8" fill="{body}"/><circle cx="13" cy="12.4" r="2.5" fill="{rl}"/><circle cx="27" cy="12.4" r="2.5" fill="{rl}"/><circle cx="13" cy="12.4" r="1" fill="{body}"/><circle cx="27" cy="12.4" r="1" fill="{body}"/><path d="M9 25L11 20.4H29L31 25z" fill="none" stroke="{lab}" stroke-width=".6"/></g>'
def radio(x,y,w,a,b,c,l):
  k=w/34
  return f'<g transform="translate({x-w/2} {y}) scale({k})"><path d="M0 20V8Q0 0 8 0H26Q34 0 34 8V20z" fill="{a}"/><path d="M2.6 18V8.6Q2.6 2.6 8.6 2.6H16V18z" fill="{b}"/>'+''.join(f'<path d="M{4.2+i*1.9} 4.6V17" stroke="{a}" stroke-width=".7"/>' for i in range(6))+f'<circle cx="25" cy="8.2" r="5" fill="{c}"/><circle cx="25" cy="8.2" r="5" fill="none" stroke="{l}" stroke-width=".7"/><path d="M25 8.2L28 5" stroke="{l}" stroke-width=".8" stroke-linecap="round"/><circle cx="21.4" cy="16.4" r="1.5" fill="{c}"/><circle cx="28.6" cy="16.4" r="1.5" fill="{c}"/></g>'
def gram(x,y,k,h,b,l):
  return f'<g transform="translate({x} {y}) scale({k})"><path d="M2.4 -8.4C-1 -8.6 -4.4 -11 -8 -16.5C-10.6 -14 -11.6 -8 -10.4 -4.6C-5.6 -7 -1 -7.6 2.4 -7.4z" fill="{h}"/><path d="M-9.4 -14.6C-6 -10.4 -2 -8.6 2 -8.1M-10.8 -10.6C-6 -9 -2 -8.2 2 -7.9M-10.8 -6.6C-6 -7.8 -2 -8 2 -7.7" stroke="{l}" stroke-width=".35" fill="none"/><path d="M1.4 -7.9C5.6 -7.6 6 -4.8 2.6 -4.7" fill="none" stroke="{h}" stroke-width="1.3"/><rect x="-7.4" y="-3.8" width="15" height="4.4" rx=".5" fill="{b}"/><rect x="-6" y="-4.7" width="10" height=".9" fill="{h}"/><path d="M7.6 -1.8h2.4v-1.4" stroke="{h}" stroke-width=".7" fill="none"/><path d="M-5.6 -1.6H5.8" stroke="{h}" stroke-width=".4"/></g>'
def phone(x,y,w,b,scr,n):
  k=w/12
  return f'<g transform="translate({x-w/2} {y}) scale({k})"><rect width="12" height="22" rx="2" fill="{b}"/><rect x="1" y="1.6" width="10" height="20" rx="1" fill="{scr}"/><path d="M4.2 11.4V5.4L8.6 4.4V10.4" fill="none" stroke="{n}" stroke-width=".9"/><circle cx="3.3" cy="11.5" r="1.3" fill="{n}"/><circle cx="7.7" cy="10.5" r="1.3" fill="{n}"/></g>'
def player(x,y,w,b,s,c,cord):
  k=w/12
  return f'<path d="M{x} {y}C{x-3} {y-6} {x-15} {y-2} {x-17} {y+4}S{x-30} {y+9} {x-34} {y+2}M{x} {y}C{x+4} {y-7} {x+14} {y-1} {x+18} {y+4}S{x+29} {y+10} {x+34} {y+1}" fill="none" stroke="{cord}" stroke-width=".9"/><g transform="translate({x-w/2} {y}) scale({k})"><rect width="12" height="20" rx="1.8" fill="{b}"/><rect x="1.5" y="1.6" width="9" height="6" rx=".5" fill="{s}"/><circle cx="6" cy="13.4" r="3.6" fill="{c}"/><circle cx="6" cy="13.4" r="1.3" fill="{b}"/></g>'
def poster(s,col):
  k=era(s['year']);A,T,y=s['artist'],'«'+s['title']+'»',s['year'];bg='#fff';ac=tc=yc=K;ys='';bd=K
  if k==0:
    G='#e2b34f' if col else K;bg='#15120f' if col else '#fff';d2='#3a2f1c' if col else '#fff'
    fr=''.join(f'<path d="M{a} {b+5}V{b+2.2}H{a+2.2}V{b}H{66-a-2.2}V{b+2.2}H{66-a}V60" fill="none" stroke="{G}" stroke-width="{w}"/><path d="M{a} {b+5}V60" stroke="{G}" stroke-width="{w}"/>' for a,b,w in((2,2,.7),(3.4,3.4,.35)))
    sv=fan(33,70,20,G,d2,19)+f'<circle cx="33" cy="70" r="20" fill="none" stroke="{G}" stroke-width=".7"/>'+fan(4,68,11,G,d2,13)+fan(62,68,11,G,d2,13)+f'<circle cx="33" cy="70" r="15.6" fill="{bg}"/>'+fr+gram(34,64,.62,G,'#8f2f2a' if col else K,bg)
    ac,tc,yc=G,'#f6e6bd' if col else K,G;bd=G
  elif k==1:
    c1,c2,c3=('#0f5a57','#f6e7c4','#e4572e') if col else ('#fff',K,K);bg=c1
    sv=burst(8,54,5.2,c2)+burst(58.4,55,5.6,'#f2b53a' if col else K)+burst(4.4,7,3.2,'#f2b53a' if col else K,6,.4)+burst(61.6,8,3.2,c2,6,.4)+''.join(f'<path d="M{33-r} 61.5A{r} {r*.56} 0 0 1 {33+r} 61.5" fill="none" stroke="{c2}" stroke-width=".5" opacity="{.75 if col else 1}"/>' for r in(15.5,17.6))+radio(33,52.2,23,c3 if col else K,c2 if col else '#fff',c2 if col else '#fff','#5a2a18' if col else K)
    ac,tc,yc=c2,c2,'#ffd15c' if col else K;ys='text-shadow:.5mm .5mm 0 #e4572e;' if col else '';bd=c2 if col else K
  elif k==2:
    bg='#ffcf4d' if col else '#fff';br='#5a2114' if col else K
    P=['#5a2114','#e4472b','#f58a1f','#fff0c2','#e4472b'] if col else [K,'#fff',K,'#fff',K]
    sv=''.join(f'<circle cx="33" cy="71" r="{r}" fill="{c}"/>' for r,c in zip((21,19,17,15,13.6),P))+disc(33,71,12.2,'#ffcf4d' if col else '#fff','#24120c' if col else K,'#5b3a2c' if col else '#fff')+flower(5.6,57,6,'#e4472b' if col else K,'#fff0c2' if col else '#fff')+flower(60.4,57,6,'#f58a1f' if col else K,'#5a2114' if col else '#fff')+flower(3,5,4.4,'#f58a1f' if col else K,'#fff0c2' if col else '#fff')+flower(63,5,4.4,'#e4472b' if col else K,'#fff0c2' if col else '#fff')
    ac,tc,yc=br,br,'#e4472b' if col else K;ys='text-shadow:.55mm .55mm 0 #5a2114;' if col else '';bd=br
  elif k==3:
    if col: bg='#1a0b3d';sv=DEF+'<rect width="66" height="66" fill="url(#gn)"/><rect y="58" width="66" height="9" fill="#1a0533"/>'+grid('#ff4fd2',58,.35)+star(5,8,.5)+star(61,11,.6)+star(6,40,.35)+star(60.6,38,.4)+sun(33,58,8.6,'url(#gs)')+cuts(33,58,8.6,'#7a1a77',3)+cassette(33,54.2,17,'#17102e','#29e3ff','#ff3cc8')
    else: sv=grid(K,57,.32)+'<path d="M0 57H66" stroke="#000" stroke-width=".9"/>'+'<circle cx="33" cy="60" r="12.4" fill="#fff"/>'+cassette(33,53,19,K,'#fff',K)+star(6,52,.7,K)+star(60,52,.7,K)
    ac,tc,yc=('#8ff3ff','#fff','#ffeafa') if col else (K,K,K);ys='text-shadow:0 0 .8mm #ff3cc8,0 0 2mm #ff3cc8,0 0 3.6mm #ff3cc8;' if col else '';bd='#ff4fd2' if col else K
  elif k==4:
    bg='#1c2f9c' if col else '#fff';a,b,c,e=('#ff3f8e','#21d4c4','#ffe11f','#ff8a1f') if col else (K,)*4
    sv=zig(-2,54,12,2.6,4,1.8).replace(K,a)+zig(38,58,13,2.6,4,1.8).replace(K,b)+f'<path d="M0 0H15L0 9z" fill="{b if col else "url(#hl)"}"/><path d="M66 0V12L51 0z" fill="{a if col else "url(#hl)"}"/><rect x="2.6" y="60" width="5" height="5" transform="rotate(20 5 62)" fill="{c}"/><circle cx="60.4" cy="52.8" r="2.4" fill="none" stroke="{c}" stroke-width="1.3"/><circle cx="14" cy="62.6" r="1.7" fill="{e}"/>'+(HT if not col else '')+f'<circle cx="33" cy="68" r="16.4" fill="{bg}"/>'+cd(33,68,15.4,col)
    ac,tc,yc=('#fff','#fff',c) if col else (K,K,K);ys='text-shadow:.6mm .6mm 0 #ff3f8e;' if col else '';bd=b
  elif k==5:
    bg='#a6e01b' if col else '#fff'
    sv=''.join(f'<circle cx="{x}" cy="{yy}" r="{r}" fill="{"#fff" if col else "none"}" {"" if col else "stroke=#000 stroke-width=.6"} opacity="{o if col else 1}"/>' for x,yy,r,o in((2,2,4.6,.35),(8.6,1,1.9,.5),(64,2,4.8,.35),(57,1.2,2,.5),(3,60,5,.35),(63,61,6,.4),(11,64,2.4,.6),(55,65,2,.6)))+player(33,53,8.6,'#fff' if col else K,'#1b3a0a' if col else '#fff','#c9ccd2' if col else '#fff','#fff' if col else K)
    ac=tc=yc='#14240a' if col else K;ys='color:#fff;text-shadow:.6mm .6mm 0 #3c7a08;' if col else '';bd='#3c7a08' if col else K
  else:
    bg='#5b2be0' if col else '#fff';rr=random.Random(4);h=[5,8,11,7,10,13,9,6,0,0,0,7,10,13,9,12,8,10,5]
    sv=('<defs><linearGradient id="ga" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4326d9"/><stop offset=".55" stop-color="#a52be0"/><stop offset="1" stop-color="#ff5f6d"/></linearGradient><linearGradient id="gb" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#ffd86b"/><stop offset="1" stop-color="#3ff0d0"/></linearGradient></defs><rect width="66" height="66" fill="url(#ga)"/>' if col else '')+''.join(f'<rect x="{3.1+i*3.2:.1f}" y="{66-v}" width="2.1" height="{v+1}" rx=".9" fill="{"url(#gb)" if col else K}"/>' for i,v in enumerate(h) if v)+phone(33,52,8.4,'#120a33' if col else K,'#fff','#a52be0' if col else K)
    ac,tc,yc=('#fff',)*3 if col else (K,)*3;bd='#5b2be0' if col else K
  return card(sv,f'<div class="a ar" style="top:3.4mm;padding:0 6.6mm;color:{ac};font-size:{fs(A,[(13,6.2),(19,4.9),(26,4.5),(99,4)])}mm">{A}</div><div class="a yy" style="color:{yc};font-family:{FN[k]};{ys}"><span>{y}</span></div><div class="a ti" style="top:39.4mm;height:11.4mm;padding:0 5mm;font-weight:600;color:{tc};font-size:{fs(T,[(18,5.7),(23,5.1),(36,4.5),(99,4)])}mm">{T}</div><div class="nn" style="background:{NB[k] if col else '#fff'};color:{NC[k] if col else K}">№ {s["card"]}</div>',bg,bd)
# номер карты — мелко на обороте: на лице он подсказывал бы год (номера идут по времени)
NB=['#15120f','#0f5a57','#ffcf4d','#1a0533','#1c2f9c','#a6e01b','#120a33']
NC=['#f6e6bd','#f6e7c4','#5a2114','#fff','#fff','#14240a','#fff']
EB=['#e2b34f','#0f7a72','#f58a1f','#c01f9c','#1c4fd0','#8ccc12','#ff5f6d']
def face(s,col):
  n=14;o=''
  for i in range(n):
    a=-math.pi/2-math.pi/n+i*2*math.pi/n;b=a+2*math.pi/n;c=EB[i%7] if col else ('#000' if i%2 else '#fff')
    o+=f'<path d="M33 32L{33+60*math.cos(a):.1f} {32+60*math.sin(a):.1f}L{33+60*math.cos(b):.1f} {32+60*math.sin(b):.1f}z" fill="{c}"/>'
  hb='#15120f' if col else '#fff';hc='#ffd15c' if col else K
  x=f'<rect width="66" height="9.8" fill="{hb}"/><rect y="54.6" width="66" height="12" fill="{hb}"/><path d="M0 9.8H66M0 54.6H66" stroke="{hc}" stroke-width=".7"/>'
  return card(o+x,hd('#fff' if col else K,'2.7mm')+Q(s,'10.9mm',f'border:.7mm solid {hb if col else K};')+f'<div class="a" style="top:55.6mm;height:9.6mm;display:flex;align-items:center;justify-content:center;gap:2.4mm;color:{hc};font-weight:700;text-transform:uppercase;letter-spacing:.3mm"><span style="font-size:6.2mm;letter-spacing:.6mm">100 лет хитов</span></div>','#fff',K)

FIT="""()=>{document.querySelectorAll('.yy span').forEach(e=>{const k=e.closest('.c').getBoundingClientRect().width/66;let f=24.5;e.style.fontSize=f+'mm';const w=e.getBoundingClientRect().width/k;if(w>54.5)e.style.fontSize=(f*54.5/w)+'mm'})}"""
CHK="""()=>{const o=[];document.querySelectorAll('.ar,.ti,.yy span').forEach(e=>{const r=document.createRange();r.selectNodeContents(e);const a=r.getBoundingClientRect(),b=e.closest('.c').getBoundingClientRect(),k=b.width/66,y=e.closest('.yy');if(a.left<b.left+(y?4:5)*k||a.right>b.right-(y?4:5)*k||(!y&&a.height>12.6*k))o.push(e.textContent+' '+(a.width/k).toFixed(1)+'x'+(a.height/k).toFixed(1))});return o}"""
GRD=['#15120f','#0f5a57','#ffcf4d','#1a0b3d','#1c2f9c','#a6e01b','#5b2be0']
def sheet1(cards,front_,col,n,tot):
  cells=bg=m=''
  for i,s in enumerate(cards):
    r,c=divmod(i,3); c=c if front_ else 2-c   # оборот зеркально: переворот по длинному краю
    pos=f'left:{GX+c*CARD}mm;top:{GY+r*CARD}mm'
    if col: bg+=f'<div style="position:absolute;left:{GX+c*CARD-BL}mm;top:{GY+r*CARD-BL}mm;width:{CARD+2*BL}mm;height:{CARD+2*BL}mm;background:{"#15120f" if front_ else GRD[era(s["year"])]}"></div>'
    cells+=f'<div style="position:absolute;{pos}">{face(s,col) if front_ else poster(s,col)}</div>'
  for i in range(4):
    x=GX+i*CARD
    for t in (GY-BL-5,GY+4*CARD+BL+1): m+=f'<i style="left:{x-.1}mm;top:{t}mm;width:.2mm;height:4mm"></i>'
  for i in range(5):
    y=GY+i*CARD
    for l in (.5,207): m+=f'<i style="top:{y-.1}mm;left:{l}mm;height:.2mm;width:2.5mm"></i>'
  return f'<section class="{"neon" if col else "bw"}">{bg}{cells}{m}<div class="lb">HITSTAR RUS · 100 лет хитов · {"цветные" if col else "чёрно-белые"} · лист {n} из {tot} · {"Лицо" if front_ else "Оборот"}</div></section>'
async def main1():
  P=[S1[i:i+12] for i in range(0,len(S1),12)]
  html=''.join(sheet1(c,f,col,i+1,len(P)) for col in (0,1) for i,c in enumerate(P) for f in (True,False))
  css=FCSS+CSS+'@page{size:210mm 297mm;margin:0}section{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always;background:#fff}section:last-child{page-break-after:auto}section>i{position:absolute;background:#555}.lb{position:absolute;left:20mm;top:5.5mm;font:400 2.6mm Oswald;color:#666;letter-spacing:.3mm}.neon .c,.neon .bd{border-radius:0}'
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=await b.new_page(viewport={'width':900,'height':1200})
    await pg.set_content(f'<!doctype html><html lang="ru"><meta charset="utf-8"><title>Hitstar RUS — 100 лет хитов</title><style>{css}</style><body>{html}</body></html>',timeout=120000)
    await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(1500);await pg.evaluate(FIT);await pg.wait_for_timeout(500)
    print('не влезло:',sorted(set(await pg.evaluate(CHK))))
    await pg.pdf(path=ROOT+'/print/hitstar-rus-koloda-1.pdf',width='210mm',height='297mm',print_background=True,prefer_css_page_size=True);await b.close()
if __name__=='__main__': asyncio.run(main1())
