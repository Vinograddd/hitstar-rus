# Макеты колоды 12 «Мультхиты»: А — бумажный театр, Б — старая книга сказок. Персонажей и логотипов нет, только свои пейзажи.
import sys,os,math,random,html,base64,asyncio
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../_tools'))
from cards80 import ROOT,qr
from playwright.async_api import async_playwright
from PIL import ImageFont
F=''.join(f'@font-face{{font-family:{n};font-weight:{w};src:url(data:font/woff2;base64,{base64.b64encode(open(f"{ROOT}/_tools/fonts/{f}-{s}.woff2","rb").read()).decode()}) format("woff2");unicode-range:{r}}}' for n,f,w in(('ye','yeseva','400'),('pl','playfair','400 900')) for s,r in(('cyrillic','U+0400-052F,U+2116'),('latin','U+0000-00FF,U+2013-201E')))
from fontTools.ttLib import TTFont
W={}
for s in('cyrillic','latin'):
  f=TTFont(f'{ROOT}/_tools/fonts/yeseva-{s}.woff2');c=f.getBestCmap();h=f['hmtx'];u=f['head'].unitsPerEm
  for k,g in c.items(): W.setdefault(k,h[g][0]/u)
tw=lambda t:sum(W.get(ord(c),.55) for c in t)
def split(t,n):
  w=t.split();best=None
  def rec(i,left,acc):
    nonlocal best
    if left==1:
      L=acc+[' '.join(w[i:])];m=max(map(tw,L))
      if w[i:] and (best is None or m<best[0]): best=(m,L)
      return
    for j in range(i+1,len(w)): rec(j,left-1,acc+[' '.join(w[i:j])])
  rec(0,n,[]);return best
def fit(t,w,h,mx,lh=1.0):
  b=None
  for n in(1,2,3):
    q=split(t,n)
    if not q: continue
    z=min(mx,w/q[0],h/(n*lh))
    if b is None or z>b[0]*1.08: b=(z,q[1])
  return b
def T(t,x,y,z,c,a='middle',ex='',f='ye'): return f'<text x="{x:.1f}" y="{y:.1f}" font-family="{f}" font-size="{z:.1f}" fill="{c}" text-anchor="{a}" {ex}>{html.escape(t)}</text>'
def block(t,cx,y,w,h,mx,c,ex=''):
  z,L=fit(t,w,h,mx);y0=y+(h-len(L)*z)/2;return ''.join(T(l,cx,y0+z*(.8+i),z,c,ex=ex) for i,l in enumerate(L))
_n=[0]
def uid(): _n[0]+=1;return f'u{_n[0]}'
def LG(a,b,m=None):
  i=uid();return f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/>'+(f'<stop offset=".55" stop-color="{m}"/>' if m else '')+f'<stop offset="1" stop-color="{b}"/></linearGradient>',f'url(#{i})'
SHD='<filter id="sh" x="-10%" y="-20%" width="120%" height="150%"><feDropShadow dx="0" dy="-5" stdDeviation="6" flood-color="#000" flood-opacity=".32"/></filter><filter id="s2" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="2" dy="5" stdDeviation="4" flood-color="#000" flood-opacity=".35"/></filter>'
def lay(d,c,ex=''): return f'<g filter="url(#sh)"><path d="{d}" fill="{c}"/>{ex}</g>'
def hill(seed,base,amp,step=110):
  r=random.Random(seed);P=[(x,base-r.random()*amp) for x in range(-step,660+2*step,step)];d=f'M-80 700L{P[0][0]} {P[0][1]:.0f}'
  for (a,b),(c,e) in zip(P,P[1:]): m=(a+c)/2;d+=f'C{m:.0f} {b:.0f} {m:.0f} {e:.0f} {c} {e:.0f}'
  return d+'L740 700z'
def mount(seed,base,amp,step=90):
  r=random.Random(seed);d='M-80 700';x=-60
  while x<740: d+=f'L{x} {base-r.random()*20:.0f}L{x+step/2:.0f} {base-amp*(.5+r.random()*.5):.0f}';x+=step
  return d+'L760 700z'
def fir(x,y,h,c,c2): return f'<path d="M{x} {y-h}l{h*.17:.0f} {h*.33:.0f}h{-h*.06:.0f}l{h*.15:.0f} {h*.3:.0f}h{-h*.07:.0f}l{h*.15:.0f} {h*.37:.0f}H{x}z" fill="{c2}"/><path d="M{x} {y-h}l{-h*.17:.0f} {h*.33:.0f}h{h*.06:.0f}l{-h*.15:.0f} {h*.3:.0f}h{h*.07:.0f}l{-h*.15:.0f} {h*.37:.0f}H{x}z" fill="{c}"/>'
def stars(seed,n,h,c='#fff3c4'):
  r=random.Random(seed);return ''.join(f'<path transform="translate({r.random()*660:.0f} {r.random()*h:.0f}) scale({r.choice([1.2,1.8,2.8])})" d="M0-3Q.3-.3 3 0Q.3.3 0 3Q-.3.3-3 0Q-.3-.3 0-3" fill="{c}"/>' for _ in range(n))
def cloud(x,y,k,c='#fff',o=.9): return f'<g transform="translate({x} {y}) scale({k})" filter="url(#s2)" opacity="{o}"><path d="M0 40a22 22 0 0 1 20-34a34 34 0 0 1 62-6a26 26 0 0 1 40 14a18 18 0 0 1 2 26z" fill="{c}"/></g>'
def forest():
  d,s=LG('#16404a','#cfe2a6','#5fa08a');o=f'<defs>{d}</defs><rect width="660" height="660" fill="{s}"/><circle cx="330" cy="330" r="150" fill="#fff6cf" opacity=".5"/><circle cx="330" cy="330" r="92" fill="#fffbe6" opacity=".7"/>'
  for i,(c,c2,b,h,n) in enumerate((('#7fb59a','#6ca58a',470,150,9),('#3f8a72','#33775f',520,190,8),('#1f5f55','#184d45',585,230,7))):
    r=random.Random(i+4);xs=[x for x in range(-20,720,660//n)];o+=lay(hill(i,b,26),c,''.join(fir(x+r.randrange(-16,16),b+14,h*(.72+.4*abs(x-330)/330),c,c2) for x in xs if abs(x-330)>60*i))
  return o+lay(hill(9,636,22),'#0f3a38',''.join(f'<g transform="translate({x} 622)"><path d="M-5 0h10v-16h-10z" fill="#f4e6c8"/><path d="M-18-14a18 15 0 0 1 36 0z" fill="#d8453a"/><circle cx="-6" cy="-20" r="2.600" fill="#fff"/><circle cx="6" cy="-18" r="2.200" fill="#fff"/></g>' for x in(70,104,560)))
def sea():
  d,s=LG('#0a3f6e','#1fb3b0','#1584a0');o=f'<defs>{d}</defs><rect width="660" height="660" fill="{s}"/>'+''.join(f'<path d="M{x} -10L{x+60} -10L{x+w} 560L{x-60+w*.3:.0f} 560z" fill="#d8fff4" opacity=".09"/>' for x,w in((60,40),(220,90),(400,150),(560,220)))
  o+=lay(hill(3,510,60),'#12708c')+lay(hill(5,565,50),'#0d5673')
  def weed(x,h,c): return f'<path d="M{x} 640C{x-26} {640-h*.3:.0f} {x+26} {640-h*.6:.0f} {x} {640-h}C{x+40} {640-h*.6:.0f} {x-4} {640-h*.3:.0f} {x+18} 640z" fill="{c}"/>'
  def coral(x,y,k,c): return f'<g transform="translate({x} {y}) scale({k})" stroke="{c}" stroke-width="15" stroke-linecap="round" fill="none"><path d="M0 0V-70M0-30L-34-64V-96M0-44L32-80V-108M-34-74L-58-94M32-88L56-104M0-70L-8-112"/></g>'
  fish=lambda x,y,k,c:f'<g transform="translate({x} {y}) scale({k} {abs(k)})" filter="url(#s2)"><path d="M0 0C18-24 56-22 76 0C56 22 18 24 0 0zM6 0L-22-18V18z" fill="{c}"/><circle cx="58" cy="-5" r="4" fill="#0a3f6e"/></g>'
  o+=fish(470,470,.8,'#ffd15c')+fish(520,505,.55,'#ffd15c')+fish(190,490,-.7,'#ff9a6b')+''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#d8fff4" stroke-width="3" opacity=".8"/>' for x,y,r in((90,420,9),(104,392,6),(84,366,4),(590,430,8),(578,404,5)))
  o+=f'<g filter="url(#sh)">{weed(40,190,"#0f8f7a")}{weed(84,140,"#17a888")}{weed(600,200,"#0f8f7a")}{weed(560,130,"#17a888")}</g><g filter="url(#sh)">{coral(150,630,1,"#ff6f79")}{coral(500,634,1.05,"#ff8a5c")}{coral(20,640,.8,"#f2529b")}{coral(645,640,.9,"#f2529b")}</g>'
  return o+lay(hill(7,640,20),'#f0cf95')
def savanna():
  d,s=LG('#c8402c','#ffd77a','#f58a3a');o=f'<defs>{d}</defs><rect width="660" height="660" fill="{s}"/><circle cx="330" cy="420" r="128" fill="#fff0b8"/><circle cx="330" cy="420" r="160" fill="#fff0b8" opacity=".25"/>'
  o+=lay(mount(3,500,60,170),'#c9562f')+lay(hill(4,540,24),'#96382a')
  def ac(x,y,k,c): return f'<g transform="translate({x} {y}) scale({k})" fill="{c}"><path d="M-8 0C-4-50-22-80-60-112L-54-118C-26-98-8-88 0-64C10-92 30-104 60-120L66-112C26-88 10-50 12 0z"/><path d="M-120-112C-110-140-60-150-34-140C-16-160 50-166 76-146C110-150 134-134 136-114C90-104-80-100-120-112z"/></g>'
  o+=f'<g filter="url(#sh)">{ac(120,600,1.15,"#3d1420")}{ac(566,596,.8,"#54202a")}</g>'
  return o+lay(hill(8,612,18),'#3d1420',''.join(f'<path d="M{x} 612q{random.Random(x).randrange(-10,10)} -30 {random.Random(x).randrange(-14,14)} -44q6 24 8 44z" fill="#3d1420"/>' for x in range(0,660,17)))
def snow():
  d,s=LG('#122a63','#bfe3f5','#4f86c6');o=f'<defs>{d}</defs><rect width="660" height="660" fill="{s}"/><path d="M-20 250C140 130 260 300 420 180S620 120 700 190V260C560 210 480 300 360 300S120 250-20 330z" fill="#8ff0d0" opacity=".28"/>'+stars(5,34,420,'#fff')
  def pk(x,y,w,h,c,c2): return f'<path d="M{x-w} {y}L{x} {y-h}L{x+w} {y}z" fill="{c}"/><path d="M{x} {y-h}L{x+w} {y}H{x+w*.2:.0f}L{x-w*.06:.0f} {y-h*.5:.0f}L{x+w*.1:.0f} {y-h*.6:.0f}z" fill="{c2}"/>'
  o+=f'<g filter="url(#sh)">{pk(120,600,190,230,"#9cc4e8","#7ba9d6")}{pk(560,600,200,260,"#9cc4e8","#7ba9d6")}</g><g filter="url(#sh)">{pk(300,620,190,170,"#d3eaf8","#aed2ee")}{pk(470,620,150,130,"#d3eaf8","#aed2ee")}</g>'
  return o+lay(hill(2,590,30),'#eef8fe',''.join(fir(x,606,h,'#2f6d8a','#255a75') for x,h in((40,120),(84,90),(590,130),(632,96),(548,76))))+lay(hill(6,636,18),'#ffffff')
def desert():
  d,s=LG('#1a1250','#f2a65e','#6a2f86');o=f'<defs>{d}</defs><rect width="660" height="660" fill="{s}"/>'+stars(12,44,400)+'<path d="M540 300a46 46 0 1 0 40 70a38 38 0 1 1-40-70z" fill="#ffe9ad"/>'
  def dome(x,y,w,h,c,g): return f'<rect x="{x-w/2}" y="{y-h}" width="{w}" height="{h+60}" fill="{c}"/><path d="M{x-w*.56} {y-h}C{x-w*.8} {y-h-w*.55} {x-w*.2} {y-h-w*.8} {x} {y-h-w*1.25}C{x+w*.2} {y-h-w*.8} {x+w*.8} {y-h-w*.55} {x+w*.56} {y-h}z" fill="{g}"/><path d="M{x-w*.16} {y}v{-h*.4}a{w*.16} {w*.2} 0 0 1 {w*.32} 0v{h*.4}z" fill="#ffd77a"/>'
  o+=f'<g filter="url(#sh)">{dome(210,570,44,120,"#a8486e","#e5b04f")}{dome(450,570,44,120,"#a8486e","#e5b04f")}{dome(270,570,60,90,"#c25f74","#4fb7b0")}{dome(390,570,60,90,"#c25f74","#4fb7b0")}{dome(330,570,90,100,"#d9737a","#f2c566")}</g>'
  return o+lay('M-20 590C120 520 260 590 380 580S600 540 700 590V700H-20z','#e08a4f')+lay('M-20 640C140 590 220 620 360 640S580 590 700 620V700H-20z','#b85a3c')
def town():
  d,s=LG('#1d2b6b','#ffb98a','#7a4f9a');o=f'<defs>{d}</defs><rect width="660" height="660" fill="{s}"/>'+stars(3,30,360)+cloud(60,330,.9,'#ffd9c4',.8)+cloud(480,300,1.1,'#ffd9c4',.8)
  def hs(x,y,w,h,c,rf): return f'<rect x="{x}" y="{y-h}" width="{w}" height="{h+60}" fill="{c}"/><path d="M{x-8} {y-h}L{x+w/2} {y-h-w*.8:.0f}L{x+w+8} {y-h}z" fill="{rf}"/>'+''.join(f'<rect x="{x+w*.2+i*w*.36:.0f}" y="{y-h+16+j*34}" width="{w*.22:.0f}" height="20" rx="3" fill="#ffe08a"/>' for i in range(2) for j in range(int(h//38)))
  o+='<g filter="url(#sh)">'+''.join(hs(x,580,w,h,'#5b4a92','#43366f') for x,w,h in((-10,70,110),(100,60,140),(210,64,100),(400,60,120),(510,66,150),(600,80,110)))+'</g><g filter="url(#sh)">'+''.join(hs(x,612,w,h,c,r) for x,w,h,c,r in((30,76,90,'#e8a06a','#a33f3f'),(150,70,120,'#f2c98a','#3f6f8f'),(440,72,110,'#e8a06a','#3f6f8f'),(552,80,90,'#f2c98a','#a33f3f')))+'</g>'
  return o+lay(hill(6,634,20),'#2b2358')
SC=dict(forest=forest,sea=sea,savanna=savanna,snow=snow,desert=desert,town=town)
def svg(s,h=''): return f'<div class="c"><svg viewBox="0 0 660 660">{s}</svg>{h}</div>'
def scal(x,y,w,h,r=14,n=None):
  # табличка с волнистым краем, как вырезанная из бумаги
  nx=round(w/(2*r));ny=round(h/(2*r));a=w/nx;b=h/ny;d=f'M{x} {y}'+f'a{a/2} {a/2} 0 0 1 {a} 0'*nx+f'a{b/2} {b/2} 0 0 1 0 {b}'*ny+f'a{a/2} {a/2} 0 0 1 {-a} 0'*nx+f'a{b/2} {b/2} 0 0 1 0 {-b}'*ny;return d+'z'
def yr(y,cx,cy,z,c,e): return f'<g filter="url(#s2)">{T(str(y),cx,cy,z,e,ex=f"stroke=\"{e}\" stroke-width=\"20\" stroke-linejoin=\"round\"")}{T(str(y),cx,cy,z,c)}</g>'
# ---- А. Бумажный театр
def backA(y,t,a,f,sc,n,c='#c8321f'):
  o=f'<defs>{SHD}</defs>'+SC[sc]()
  o+=yr(y,330,206,210,c,'#fffaf0')
  o+=f'<g filter="url(#s2)"><path d="{scal(48,262,564,172,13)}" fill="#fffaf0"/></g>'+block(t,330,268,540,108,74,'#2b1d3a')+T(f,330,412,min(33,520/tw(f)),c)
  z=min(34,560/tw(a));w=tw(a)*z+56;o+=f'<g filter="url(#s2)"><rect x="{330-w/2:.0f}" y="570" width="{w:.0f}" height="56" rx="28" fill="#2b1d3a"/></g>'+T(a,330,598+z*.34,z,'#fff3d6')+T(f'№{n}',636,40,22,'#fffaf0','end','opacity=".9"')
  return svg(o)
def frontA(code):
  def cur(s): return f'<g filter="url(#s2)" transform="{"" if s else "translate(660 0) scale(-1 1)"}"><path d="M0 0H150C146 130 118 300 64 420C52 500 60 580 70 660H0z" fill="#b3232f"/><path d="M34 0C34 160 30 330 14 470M76 0C74 150 62 300 36 430M116 0C112 130 92 290 54 420" stroke="#8a1522" stroke-width="9" fill="none"/><path d="M0 408q40 26 78 4l-8 30q-34 18-70-4z" fill="#ffd15c"/></g>'
  o=f'<defs>{SHD}</defs>'+SC['town']()+cur(1)+cur(0)
  o+='<g filter="url(#s2)"><path d="M0 0H660V92'+'a33 34 0 0 1-66 0'*10+'z" fill="#cf2f3a"/><path d="M0 90'+'a33 34 0 0 0 66 0'*10+'" stroke="#ffd15c" stroke-width="7" fill="none"/></g>'
  o+=T('МУЛЬТХИТЫ',330,80,76,'#fff3d6')
  o+=f'<g filter="url(#s2)"><path d="{scal(142,156,376,376,13.4)}" fill="#fffaf0"/></g>'
  o+=f'<g filter="url(#s2)"><path d="M150 574H510L486 602L510 630H150L174 602z" fill="#ffd15c"/></g>'+T('Угадай песню',330,614,36,'#5a1a22')
  return svg(o,f'<div style="position:absolute;left:158px;top:172px;width:344px;height:344px">{qr(code,37).replace("37mm","344px")}</div>')
# ---- Б. Книга сказок
def vine(c,g): return f'<g fill="none" stroke="{c}" stroke-width="5" stroke-linecap="round"><path d="M34 190C34 90 90 34 190 34"/><path d="M34 190c-4 26 24 34 28 14c2-14-16-14-14-2M190 34c26-4 34 24 14 28c-14 2-14-16-2-14M52 118c26 6 44-10 40-30M118 52c6 26-10 44-30 40"/></g>'+''.join(f'<path transform="translate({x} {y}) rotate({r})" d="M0 0C10-14 30-14 40 0C30 12 10 12 0 0z" fill="{g}"/>' for x,y,r in((44,140,-20),(140,44,110),(62,92,10),(92,62,80)))+f'<circle cx="62" cy="62" r="11" fill="#c8321f"/><circle cx="62" cy="62" r="4" fill="#ffd15c"/>'
def corners(c,g): v=vine(c,g);return v+f'<g transform="translate(660 0) scale(-1 1)">{v}</g><g transform="translate(0 660) scale(1 -1)">{v}</g><g transform="translate(660 660) scale(-1 -1)">{v}</g>'
def backB(y,t,a,f,sc,n,c='#a3271c'):
  i=uid();o=f'<defs>{SHD}<radialGradient id="pg"><stop offset=".55" stop-color="#fbf0d6"/><stop offset="1" stop-color="#ecd6a8"/></radialGradient><clipPath id="{i}"><path d="M70 330V210C70 90 200 46 330 46S590 90 590 210V330z"/></clipPath></defs><rect width="660" height="660" fill="url(#pg)"/>'
  o+=f'<g clip-path="url(#{i})"><g transform="translate(0 -290)">{SC[sc]()}</g></g><path d="M70 330V210C70 90 200 46 330 46S590 90 590 210V330z" fill="none" stroke="#b8862f" stroke-width="7"/><path d="M58 340V208C58 78 196 32 330 32S602 78 602 208V340z" fill="none" stroke="#b8862f" stroke-width="2.500"/>'
  o+=yr(y,330,372,176,c,'#fbf0d6')
  o+=block(t,330,396,560,118,76,'#2b1a12')+T(f,330,548,min(33,520/tw(f)),c)+f'<path d="M150 570H290M370 570H510" stroke="#b8862f" stroke-width="3"/><path d="M330 560l12 10l-12 10l-12-10z" fill="#b8862f"/>'+T(a,330,616,min(34,500/tw(a)),'#2b1a12')+T(f'№{n}',630,44,20,'#8a6a35','end')
  return svg(o)
def frontB(code):
  o=f'<defs>{SHD}<radialGradient id="cv" cx=".5" cy=".4" r=".8"><stop offset="0" stop-color="#1f5a7a"/><stop offset="1" stop-color="#0d2c44"/></radialGradient></defs><rect width="660" height="660" fill="url(#cv)"/><rect x="16" y="16" width="628" height="628" rx="14" fill="none" stroke="#e5b951" stroke-width="5"/>{corners("#e5b951","#e5b951")}'
  o+=f'<rect x="166" y="136" width="328" height="328" rx="10" fill="#fffaf0" stroke="#e5b951" stroke-width="6"/>'+T('МУЛЬТХИТЫ',330,106,46,'#f6d98a')+T('Жили-были',330,536,44,'#f6d98a')+T('песни…',330,584,44,'#f6d98a')
  return svg(o,f'<div style="position:absolute;left:180px;top:150px;width:300px;height:300px">{qr(code,37).replace("37mm","300px")}</div>')
def labA():
  d,s=LG('#1d2b6b','#ffb98a','#8a4f9a');o=f'<defs>{SHD}</defs><g transform="translate(0 -560) scale(1.5394)">{SC["forest"]()}</g>'
  o+='<g filter="url(#s2)"><path d="M0 0H1016V126'+'a50.8 40 0 0 1-101.6 0'*10+'z" fill="#cf2f3a"/><path d="M0 125'+'a50.8 40 0 0 0 101.6 0'*10+'" stroke="#ffd15c" stroke-width="7" fill="none"/></g>'
  return o+T("МУЛЬТХИТЫ",508,114,112,"#fff3d6")
def labB():
  v=vine('#e5b951','#e5b951');o=f'<defs>{SHD}<linearGradient id="lb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1f5a7a"/><stop offset="1" stop-color="#0d2c44"/></linearGradient></defs><rect width="1016" height="448" fill="url(#lb)"/><rect x="14" y="14" width="988" height="420" rx="14" fill="none" stroke="#e5b951" stroke-width="5"/>'
  o+=f'<g transform="scale(.8)">{v}</g><g transform="translate(1016 0) scale(-.8 .8)">{v}</g><g transform="translate(0 448) scale(.8 -.8)">{v}</g><g transform="translate(1016 448) scale(-.8 -.8)">{v}</g>'
  return o+T('МУЛЬТХИТЫ',508,136,100,'#f6d98a')
EX=[(1989,'Under the Sea','Samuel E. Wright','м/ф «Русалочка»','sea',36,'#c8321f'),(1994,'Can You Feel the Love Tonight','Elton John','м/ф «Король Лев»','savanna',58,'#a32418'),(2013,'Do You Want to Build a Snowman?','Kristen Bell, Agatha Lee Monn','м/ф «Холодное сердце»','snow',108,'#1f4f9c')]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=await b.new_page(viewport={'width':1016,'height':448})
    for n,l in(('A',labA),('B',labB)):
      await pg.set_content(f'<meta charset=utf-8><style>{F}body{{margin:0}}</style><svg width="1016" height="448" viewBox="0 0 1016 448">{l()}</svg>');await pg.evaluate('document.fonts.ready');await pg.screenshot(path=f'/tmp/lab{n}.png')
    pg=await b.new_page(viewport={'width':1720,'height':1000},device_scale_factor=1)
    for n,fr,bk in(('A',frontA,backA),('B',frontB,backB)):
      h=''.join([fr('12345678')]+[bk(*e[:6],e[6]) for e in EX])
      await pg.set_content(f'<meta charset=utf-8><style>{F}body{{margin:0;background:#e9e6df}}.w{{display:flex;gap:30px;padding:30px;zoom:.62}}.c{{width:660px;height:660px;position:relative;border-radius:40px;overflow:hidden;box-shadow:0 10px 30px #0005}}.c>svg{{position:absolute;inset:0}}</style><div class=w>{h}</div>');await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(300)
      await pg.screenshot(path=f'/tmp/mk{n}.png',clip=dict(x=0,y=0,width=1720,height=450))
    await b.close()
if __name__=='__main__': asyncio.run(main())
