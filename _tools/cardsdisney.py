# PDF колоды 12 «Disney»: карты 66 мм, сиреневая ночь и свой «музыкальный дворец» (купола, клавиши, граммофонные трубы,
# ворота-кассета). Персонажей и логотипов нет. За дворцом пейзаж фильма (6 видов). Картинки фона готовятся один раз, буквы и QR — векторные.
# Сначала светлые чёрно-белые листы, потом цветные. Шрифт Yeseva One — свободный (OFL), лежит в _tools/fonts.
# Запуск: python3 _tools/cardsdisney.py          →  print/hitstar-rus-koloda-12.pdf
#         python3 _tools/cardsdisney.py cassette →  assets/cassette/castle-*.webp
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cards80 import *
import html,random,io,math
from PIL import Image
from fontTools.ttLib import TTFont
from cardsjoke import JCSS,DP,card9
S12=sorted(json.load(open(ROOT+'/data/songs-12.json'))['songs'],key=lambda s:s['card'])
YEF=''.join(f'@font-face{{font-family:ye;src:url(data:font/woff2;base64,{base64.b64encode(open(f"{ROOT}/_tools/fonts/yeseva-{s}.woff2","rb").read()).decode()}) format("woff2");unicode-range:{r}}}' for s,r in(('cyrillic','U+0400-052F,U+2116'),('latin','U+0000-00FF,U+2013-201E')))
W={}
for s in('cyrillic','latin'):
  f=TTFont(f'{ROOT}/_tools/fonts/yeseva-{s}.woff2');c=f.getBestCmap();h=f['hmtx'];u=f['head'].unitsPerEm
  for k,g in c.items(): W.setdefault(k,h[g][0]/u)
tw=lambda t:sum(W.get(ord(c),.55) for c in t)
_n=[0]
SHD='<filter id="sh" x="-10%" y="-20%" width="120%" height="150%"><feDropShadow dx="0" dy="-5" stdDeviation="6" flood-color="#000" flood-opacity=".32"/></filter><filter id="s2" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="2" dy="5" stdDeviation="4" flood-color="#000" flood-opacity=".35"/></filter>'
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
def uid(): _n[0]+=1;return f'u{_n[0]}'
def LG(a,b,m=None):
  i=uid();return f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/>'+(f'<stop offset=".55" stop-color="{m}"/>' if m else '')+f'<stop offset="1" stop-color="{b}"/></linearGradient>',f'url(#{i})'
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
def nt(x,y,k,c,r=0): return f'<g transform="translate({x} {y}) rotate({r}) scale({k})"><path d="M8 40V6L36 0V34" fill="none" stroke="{c}" stroke-width="5"/><path d="M8 11L36 5" stroke="{c}" stroke-width="9"/><ellipse cx="1" cy="41" rx="9" ry="7" fill="{c}"/><ellipse cx="29" cy="35" rx="9" ry="7" fill="{c}"/></g>'
def horn(cx,y,w,g,gs,ink):
  """Граммофонный раструб, смотрит вверх; y — низ горлышка"""
  H=w*.95;r=w*.72;t=y-H;n=7;s=2*r/n
  o=f'<path d="M{cx-w*.13:.1f} {y}C{cx-w*.13:.1f} {y-H*.5:.1f} {cx-r*.62:.1f} {y-H*.62:.1f} {cx-r:.1f} {t:.1f}H{cx+r:.1f}C{cx+r*.62:.1f} {y-H*.62:.1f} {cx+w*.13:.1f} {y-H*.5:.1f} {cx+w*.13:.1f} {y}z" fill="{g}"/><path d="M{cx+w*.02:.1f} {y}C{cx+w*.05:.1f} {y-H*.5:.1f} {cx+r*.3:.1f} {y-H*.6:.1f} {cx+r*.45:.1f} {t:.1f}H{cx+r:.1f}C{cx+r*.62:.1f} {y-H*.62:.1f} {cx+w*.13:.1f} {y-H*.5:.1f} {cx+w*.13:.1f} {y}z" fill="{gs}"/>'
  o+=f'<path d="M{cx-r:.1f} {t:.1f}'+''.join(f'a{s/2:.1f} {s*.42:.1f} 0 0 1 {s:.1f} 0' for _ in range(n))+''.join(f'a{s/2:.1f} {s*.42:.1f} 0 0 1 {-s:.1f} 0' for _ in range(n))+f'z" fill="{g}"/><ellipse cx="{cx}" cy="{t:.1f}" rx="{r*.84:.1f}" ry="{r*.17:.1f}" fill="{ink}"/><ellipse cx="{cx}" cy="{t+3:.1f}" rx="{r*.5:.1f}" ry="{r*.09:.1f}" fill="{gs}"/>'
  return o
def keys(x,y,w,n,h=46):
  s=w/n;return f'<g filter="url(#s2)">'+''.join(f'<rect x="{x+i*s+1:.1f}" y="{y}" width="{s-2:.1f}" height="{h}" rx="5" fill="#fffdf6"/>' for i in range(n))+''.join(f'<rect x="{x+(i+1)*s-s*.28:.1f}" y="{y-2}" width="{s*.56:.1f}" height="{h*.6:.1f}" rx="4" fill="#221a2c"/>' for i in range(n-1) if i%7 not in(2,6))+'</g>'
def reels(cx,y,w,h,ink,g):
  o=f'<rect x="{cx-w/2}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{ink}"/>'
  for s in(-1,1): X=cx+s*(w/2-h*.52);o+=f'<circle cx="{X}" cy="{y+h/2}" r="{h*.36:.1f}" fill="#fff8ec"/><circle cx="{X}" cy="{y+h/2}" r="{h*.17:.1f}" fill="{ink}"/>'+''.join(f'<rect x="{X-2.5}" y="{y+h*.18:.1f}" width="5" height="{h*.13:.1f}" fill="{ink}" transform="rotate({a} {X} {y+h/2})"/>' for a in range(0,360,60))
  return o+f'<rect x="{cx-w*.14}" y="{y+h*.3:.1f}" width="{w*.28}" height="{h*.4:.1f}" rx="4" fill="{g}"/>'
def dome(cx,y,w,p,alt=0,top=1):
  """Круглый ребристый купол с нотой-флюгером; y — низ купола"""
  c,d,l,g,gs,fr,ink=p;R_=w*.6;h=w*.72;A,B=(g,gs) if not alt else (fr,ink)
  P=lambda k:f'M{cx} {y-h:.1f}C{cx+k*R_*.75:.1f} {y-h*.98:.1f} {cx+k*R_*1.16:.1f} {y-h*.34:.1f} {cx+k*R_*.86:.1f} {y}H{cx-k*R_*.86:.1f}C{cx-k*R_*1.16:.1f} {y-h*.34:.1f} {cx-k*R_*.75:.1f} {y-h*.98:.1f} {cx} {y-h:.1f}z'
  o=f'<path d="{P(1)}" fill="{B}"/><path d="{P(.7)}" fill="{A}"/><path d="{P(.36)}" fill="{B}"/><path d="{P(.13)}" fill="{l}" opacity=".85"/>'
  if top: o+=f'<path d="M{cx} {y-h+3:.1f}V{y-h-w*.16:.1f}" stroke="{gs}" stroke-width="{max(3,w*.05):.1f}"/>'+nt(cx-w*.12,y-h-w*.5,w/110,l)
  return o+f'<rect x="{cx-w*.6:.1f}" y="{y-3}" width="{w*1.2:.1f}" height="{max(8,w*.13):.1f}" rx="{w*.065:.1f}" fill="{l}"/>'
def win(x,y,w,h,ink,lit='#ffe48a'): return f'<path d="M{x-w/2-4:.1f} {y+h+4}V{y:.1f}a{w/2+4:.1f} {w/2+5:.1f} 0 0 1 {w+8} 0V{y+h+4}z" fill="{ink}"/><path d="M{x-w/2:.1f} {y+h}V{y:.1f}a{w/2:.1f} {w/2:.1f} 0 0 1 {w} 0V{y+h}z" fill="{lit}"/><path d="M{x} {y-w/2:.1f}V{y+h}M{x-w/2:.1f} {y+h*.45:.1f}H{x+w/2:.1f}" stroke="{ink}" stroke-width="2.5"/>'
def body(cx,y,w,b,p,n=1,win_=1,rows=9):
  c,d,l,g,gs,fr,ink=p;x=cx-w/2;o=f'<rect x="{x:.1f}" y="{y}" width="{w}" height="{b-y}" fill="{c}"/><rect x="{cx+w*.22:.1f}" y="{y}" width="{w*.28:.1f}" height="{b-y}" fill="{d}" opacity=".7"/><rect x="{x:.1f}" y="{y}" width="{w*.12:.1f}" height="{b-y}" fill="{l}" opacity=".45"/>'
  if win_:
    ww=w*.3/(n**.35);hh=ww*1.35;yy=y+ww*.5+w*.2;k=0
    while yy+hh<b-10 and k<rows: o+=''.join(win(cx+(i-(n-1)/2)*w/(n+.3),yy,round(ww,1),round(hh,1),ink) for i in range(n));yy+=hh+ww*1.05;k+=1
  return o
def eqz(cx,y,w,h,ink,seed):
  r=random.Random(seed);n=5;o=f'<rect x="{cx-w/2}" y="{y}" width="{w}" height="{h}" rx="6" fill="{ink}"/>';s=(w-10)/n;m=int((h-8)//7)
  return o+''.join(f'<rect x="{cx-w/2+5+i*s+1:.1f}" y="{y+h-9-j*7:.1f}" width="{s-2:.1f}" height="5" rx="1" fill="{"#ff5f6d" if j>m-2 else "#ffd23f" if j>m-4 else "#6ff0b0"}"/>' for i in range(n) for j in range(r.randrange(2,m)))
def small(p):
  """Дворец целиком: поле 600×270, земля y=270"""
  c,d,l,g,gs,fr,ink=p;q=(d,ink,c,g,gs,fr,ink)
  o='<g filter="url(#sh)">'+''.join(body(x,112,46,275,q)+dome(x,114,46,q,1) for x in(176,424))+'</g>'
  o+='<g filter="url(#sh)">'+''.join(body(x,104,62,275,p,1)+dome(x,106,62,p) for x in(118,482))+'</g>'
  o+=f'<g filter="url(#sh)"><rect x="40" y="196" width="520" height="80" fill="{c}"/><rect x="40" y="236" width="520" height="40" fill="{d}" opacity=".5"/>{keys(40,180,200,9,26)}{keys(360,180,200,9,26)}'+''.join(win(x,222,20,26,ink) for x in(88,150,212,388,450,512))+'</g>'
  o+=f'<g filter="url(#sh)">{body(300,104,150,275,p,1,0)}{dome(300,108,150,p,0,0)}{horn(300,8,44,g,gs,ink)}<rect x="219" y="100" width="162" height="18" rx="9" fill="{l}"/>{eqz(300,126,112,40,ink,4)}</g>'
  o+=f'<path d="M252 275V212a48 42 0 0 1 96 0V275z" fill="{l}"/><path d="M260 275V214a40 34 0 0 1 80 0V275z" fill="{ink}"/>'+reels(300,216,66,26,'#fff3d6',g).replace('#fff8ec',ink)
  o+='<g filter="url(#sh)">'+''.join(body(x,150,58,275,p,1)+horn(x,154,54,g,gs,ink)+f'<rect x="{x-35}" y="146" width="70" height="14" rx="7" fill="{l}"/>' for x in(34,566))+'</g>'
  return o
def big(p,W_=660):
  """Дворец во всю карту, середина закрыта табличкой с QR-кодом"""
  c,d,l,g,gs,fr,ink=p;q=(d,ink,c,g,gs,fr,ink);m=W_/2
  o='<g filter="url(#sh)">'+''.join(body(x,196,58,680,q)+dome(x,198,58,q,1) for x in(m-116,m+116))+'</g>'
  o+=f'<g filter="url(#sh)">{body(m,190,150,680,p,1,0)}{dome(m,206,150,p,0,0)}</g>'
  o+='<g filter="url(#sh)">'+''.join(body(x,238,84,680,p,1)+dome(x,242,84,p) for x in(m-198,m+198))+'</g>'
  o+=f'<g filter="url(#sh)"><rect x="0" y="470" width="{W_}" height="200" fill="{c}"/><rect x="0" y="560" width="{W_}" height="100" fill="{d}" opacity=".5"/>{keys(0,446,W_,20,38)}</g>'
  return o+'<g filter="url(#sh)">'+''.join(body(x,330,82,680,p,1)+horn(x,334,74,g,gs,ink)+f'<rect x="{x-49}" y="324" width="98" height="18" rx="9" fill="{l}"/>' for x in(44,W_-44))+'</g>'
SC=dict(forest=forest,sea=sea,savanna=savanna,snow=snow,desert=desert,town=town)
PP=('#c98ad8','#9a5bb8','#ffe3f2','#ffd35c','#dd9426','#4a1a66','#3a1252')   # стена, тень, светлая, золото, тёмное золото, обводка, чернила
PW=('#dcdcdc','#bdbdbd','#ffffff','#f2f2f2','#c8c8c8','#555555','#4a4a4a')
SKY=('#2a0f4e','#f08ab0','#7d3a9c');YR='#8a2a8e';MZ=[99]
def bgback(k):
  a,s=LG(*SKY);return f'<defs>{SHD}{a}</defs>'+SC[k]()+f'<rect width="660" height="660" fill="#7a2fa0" style="mix-blend-mode:color"/><rect width="660" height="660" fill="{s}" opacity=".36"/>'+stars(21,40,330,'#fff6cf')+f'<circle cx="330" cy="440" r="210" fill="#ffe7b0" opacity=".2"/><g transform="translate(18 336) scale(1.04)">{small(PP)}</g>'+lay(hill(6,634,12),PP[6])+plate('#fffaf0',PP[3])
def plate(a,b,w=6): return f'<rect x="40" y="188" width="580" height="140" rx="22" fill="{a}" stroke="{b}" stroke-width="{w}"/>'
def bgbackw(): return f'<defs>{SHD}</defs><rect width="660" height="660" fill="#fff"/><g transform="translate(18 336) scale(1.04)">{small(PW)}</g><path d="M0 618H660" stroke="#777" stroke-width="3"/>'+plate('#fff','#000',5)
def bgfront():
  a,s=LG(*SKY);return f'<defs>{SHD}{a}</defs><rect width="660" height="660" fill="{s}"/>'+stars(8,60,330,'#fff6cf')+cloud(-20,250,1.1,'#ffd9ec',.9)+cloud(520,240,1.1,'#ffd9ec',.9)+f'<g transform="translate(0 4)">{big(PP)}</g><g filter="url(#s2)"><rect x="140" y="252" width="380" height="380" rx="20" fill="#fffaf0" stroke="{PP[3]}" stroke-width="9"/></g>'
def bgfrontw(): return f'<defs>{SHD}</defs><rect width="660" height="660" fill="#fff"/><g transform="translate(0 4)">{big(PW)}</g><rect x="140" y="252" width="380" height="380" rx="20" fill="#fff" stroke="#000" stroke-width="6"/>'
B12={}
async def paint():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=await b.new_page(viewport={'width':660,'height':660},device_scale_factor=5/3)
    for n,svg in [(k,bgback(k)) for k in SC]+[('front',bgfront()),('wback',bgbackw()),('wfront',bgfrontw())]:
      await pg.set_content(f'<style>body{{margin:0}}</style><svg width="660" height="660" viewBox="0 0 660 660">{svg}</svg>');im=Image.open(io.BytesIO(await pg.screenshot())).convert('RGB');o=io.BytesIO()
      if n[0]=='w' : im=im.convert('L')
      im.save(o,'JPEG',quality=90,subsampling=0);B12['di'+n]='data:image/jpeg;base64,'+base64.b64encode(o.getvalue()).decode()
    await b.close()
def dicss(): return ''.join(f'.B{n}{{background-image:url({u})}}' for n,u in B12.items())
def st(c,w): return f'stroke="{c}" stroke-width="{w}" stroke-linejoin="round" style="paint-order:stroke"'
def dtext(s,col):
  k='#2b1d3a' if col else '#000';k2=YR if col else '#000';o='';y=str(s['year']);t=s['title'].replace('\u00ad','- ');f=f'{s["film_kind"]} «{s["film"]}»';a=s['performer'];n=f'№{s["card"]}'
  if col: o+=T(y,334,168,168,'#1d0836',ex=st('#1d0836',20)+' opacity=".35"')
  o+=T(y,330,160,168,k2,ex=st('#fffaf0' if col else '#fff',20))
  z,_=fit(t,540,92,66);MZ[0]=min(MZ[0],z);o+=block(t,330,193,540,92,66,k)+T(f,330,316,min(31,530/tw(f)),k2)
  z=min(31,570/tw(a));w=tw(a)*z+50;o+=f'<rect x="{330-w/2:.0f}" y="604" width="{w:.0f}" height="46" rx="23" fill="{PP[6] if col else "#fff"}" stroke="{PP[3] if col else "#000"}" stroke-width="3"/>'+T(a,330,627+z*.34,z,'#fff3d6' if col else '#000')
  return o+T(n,640,34,20,'#fffaf0' if col else '#000','end')
def diback(s,col=1): return card9('di'+(s['scene'] if col else 'wback'),dtext(s,col),'',PP[6] if col else '#fff')
def difront(s,col=1):
  q=f'<div style="position:absolute;left:158px;top:270px;width:344px;height:344px">{qr(s["code"],37).replace("37mm","344px")}</div>'
  return card9('difront' if col else 'diwfront',T('DISNEY',330,84,78,'#fff3d6' if col else '#000',ex=st(PP[5] if col else '#fff',15)),q,PP[6] if col else '#fff')
def sheet12(cards,front_,col,n,tot):
  cells=bg=m=''
  for i,s in enumerate(cards):
    r,c=divmod(i,3); c=c if front_ else 2-c   # оборот зеркально: переворот по длинному краю
    if col: bg+=f'<div style="position:absolute;left:{GX+c*CARD-BL}mm;top:{GY+r*CARD-BL}mm;width:{CARD+2*BL}mm;height:{CARD+2*BL}mm;background:{PP[6]}"></div>'
    cells+=f'<div style="position:absolute;left:{GX+c*CARD}mm;top:{GY+r*CARD}mm">{(difront if front_ else diback)(s,col)}</div>'
  for i in range(4):
    x=GX+i*CARD
    for t in (GY-BL-5,GY+4*CARD+BL+1): m+=f'<i style="left:{x-.1}mm;top:{t}mm;width:.2mm;height:4mm"></i>'
  for i in range(5):
    y=GY+i*CARD
    for l in (.5,207): m+=f'<i style="top:{y-.1}mm;left:{l}mm;height:.2mm;width:2.5mm"></i>'
  return f'<section class="{"neon" if col else "bw"}">{bg}{cells}{m}<div class="lb">HITSTAR RUS · Disney · {"цветные" if col else "чёрно-белые"} · лист {n} из {tot} · {"Лицо" if front_ else "Оборот"}</div></section>'
async def main12():
  P=[S12[i:i+12] for i in range(0,len(S12),12)];await paint()
  h=''.join(sheet12(c,f,col,i+1,len(P)) for col in (0,1) for i,c in enumerate(P) for f in (True,False))
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=await b.new_page(viewport={'width':900,'height':1200})
    await pg.set_content(f'<!doctype html><html lang="ru"><meta charset="utf-8"><title>Hitstar RUS — Disney</title><style>{YEF+CSS+JCSS+DP+dicss()}</style><body>{h}</body></html>',timeout=180000)
    await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(2500);print('самое мелкое название, мм:',round(MZ[0]/10,1))
    await pg.pdf(path=ROOT+'/print/hitstar-rus-koloda-12.pdf',width='210mm',height='297mm',print_background=True,prefer_css_page_size=True);await b.close()
# ---------- этикетки кассеты: лицо 1016×448, оборот 1016×496 (в четыре раза крупнее); на обороте место под год и табличка под песню
def label12(back):
  c,d,l,g,gs,fr,ink=PP;H=496 if back else 448;a,s=LG(*SKY);o=f'<defs>{SHD}{a}</defs><rect width="1016" height="{H}" fill="{s}"/><g transform="scale(1.54 1)">{stars(8,50,230,"#fff6cf")}</g>'+cloud(20,110,1.3,'#ffd9ec',.9)+cloud(820,90,1.3,'#ffd9ec',.9)
  if not back: o+=f'<g filter="url(#sh)"><rect x="0" y="352" width="1016" height="110" fill="{c}"/>{keys(0,336,1016,32,34)}</g>'
  for q in('translate(0 0)','translate(1016 0) scale(-1 1)'): o+=f'<g transform="{q}"><g filter="url(#sh)">{body(212,176,64,350,(d,ink,c,g,gs,fr,ink))}{dome(212,178,64,(d,ink,c,g,gs,fr,ink),1)}</g><g filter="url(#sh)">{body(128,196,92,H+12,PP)}{dome(128,200,92,PP)}</g><g filter="url(#sh)">{body(40,262,78,H+12,PP)}{horn(40,266,68,g,gs,ink)}<rect x="-6" y="256" width="92" height="16" rx="8" fill="{l}"/></g></g>'
  if back: return o+f'<rect x="14" y="240" width="988" height="246" rx="22" fill="#fffaf0" stroke="{g}" stroke-width="9"/>',H
  return o+T('DISNEY',508,120,104,'#fff3d6',ex=st(fr,18)),H
async def cassette():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=await b.new_page(viewport={'width':1016,'height':496})
    for n in(0,1):
      s,H=label12(n);await pg.set_content(f'<meta charset=utf-8><style>{YEF}body{{margin:0}}</style><svg width="1016" height="{H}" viewBox="0 0 1016 {H}">{s}</svg>');await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(200)
      Image.open(io.BytesIO(await pg.screenshot(clip=dict(x=0,y=0,width=1016,height=H)))).convert('RGB').save(f'{ROOT}/assets/cassette/castle-{["front","back"][n]}.webp',quality=90,method=6)
    await b.close()
if __name__=='__main__': asyncio.run(cassette() if sys.argv[1:]==['cassette'] else main12())
