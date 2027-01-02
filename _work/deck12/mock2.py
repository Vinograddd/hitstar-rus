# Второй круг макетов «Мультхитов»: В — витраж, Г — страна снов, Д — парк аттракционов. Только свои рисунки.
import mock,colorsys
from mock import *
import numpy as np
from scipy.spatial import Voronoi
from shapely.geometry import Polygon,Point,box,LineString
from shapely.ops import unary_union
F2=F+''.join(f'@font-face{{font-family:dg;src:url(data:font/woff2;base64,{base64.b64encode(open(f"{ROOT}/_tools/fonts/dela-{s}.woff2","rb").read()).decode()}) format("woff2");unicode-range:{r}}}' for s,r in(('cyrillic','U+0400-052F,U+2116'),('latin','U+0000-00FF,U+2013-201E')))
W2={}
for s in('cyrillic','latin'):
  f=TTFont(f'{ROOT}/_tools/fonts/dela-{s}.woff2');c=f.getBestCmap();h=f['hmtx'];u=f['head'].unitsPerEm
  for k,g in c.items(): W2.setdefault(k,h[g][0]/u)
twd=lambda t:sum(W2.get(ord(c),.6) for c in t)
def blockd(t,cx,y,w,h,mx,c):
  keep=mock.tw;mock.tw=twd
  try: z,L=fit(t,w,h,mx,1.08)
  finally: mock.tw=keep
  y0=y+(h-len(L)*z*1.08)/2;return ''.join(T(l,cx,y0+z*(.88+i*1.08),z,c,f='dg') for i,l in enumerate(L))
def jit(c,r,a=.1):
  R,G,B=[int(c[i:i+2],16)/255 for i in(1,3,5)];h,l,s=colorsys.rgb_to_hls(R,G,B);l=max(.05,min(.95,l+r.uniform(-a,a)));h=(h+r.uniform(-.018,.018))%1;return '#%02x%02x%02x'%tuple(int(v*255) for v in colorsys.hls_to_rgb(h,l,s))
def cells(n,seed,w=660,h=660):
  g=np.random.RandomState(seed);P=[]
  while len(P)<n:
    q=g.rand(2)*[w+80,h+80]-40
    if all((q[0]-a[0])**2+(q[1]-a[1])**2>(.72*((w*h/n)**.5))**2 for a in P) or g.rand()<.002: P.append(q)
  X=np.array(P+[[-900,-900],[w+900,-900],[-900,h+900],[w+900,h+900],[w/2,-1500],[w/2,h+1500],[-1500,h/2],[w+1500,h/2]]);v=Voronoi(X)
  return [Polygon(v.vertices[v.regions[v.point_region[i]]]) for i in range(n) if -1 not in v.regions[v.point_region[i]]]
def path(p):
  gs=[p] if p.geom_type=='Polygon' else [g for g in getattr(p,'geoms',[]) if g.geom_type=='Polygon']
  return ''.join('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in r.coords)+'z' for g in gs for r in(g.exterior,*g.interiors))
LEAD='#17131f'
def glass(regs,seed=1,w=660,h=660,lw=6):
  """regs: (фигура, цвет, сколько стёкол) — от заднего плана к переднему"""
  r=random.Random(seed);o='';full=box(0,0,w,h);top=None;out=[]
  for g,c,n in reversed(regs):
    g=g.buffer(0).intersection(full);v=g if top is None else g.difference(top);top=g if top is None else top.union(g);out.append((v,c,n))
  for k,(v,c,n) in enumerate(reversed(out)):
    if v.is_empty: continue
    if n==0: o+=f'<path d="{path(v)}" fill="{c if isinstance(c,str) else c[0]}" fill-rule="evenodd" stroke="{LEAD}" stroke-width="{lw}" stroke-linejoin="round"/>';continue
    for q in cells(n,seed*31+k,w,h):
      z=q.intersection(v)
      if z.area>40:
        cc=c if isinstance(c,str) else c[min(len(c)-1,max(0,int(z.centroid.y/h*len(c)+r.uniform(-.35,.35))))]
        o+=f'<path d="{path(z)}" fill="{jit(cc,r,.07)}" stroke="{LEAD}" stroke-width="{lw}" stroke-linejoin="round"/>'
  return o
def poly(*a): return Polygon(a)
def wave(y,a,p,ph=0): return Polygon([(x,y+a*math.sin((x+ph)/p)) for x in range(-20,700,10)]+[(700,700),(-20,700)])
def blob(x,y,rx,ry): return Polygon([(x+rx*math.cos(t/24*math.pi*2),y+ry*math.sin(t/24*math.pi*2)) for t in range(24)])
def gsea():
  f=lambda x,y,k,s=1:unary_union([blob(x,y,34*k,17*k),poly((x-s*26*k,y),(x-s*58*k,y-20*k),(x-s*58*k,y+20*k))])
  cor=lambda x,k:unary_union([LineString(l).buffer(9*k) for l in([(x,680),(x,560)],[(x,620),(x-34*k,580),(x-36*k,545)],[(x,600),(x+34*k,565),(x+32*k,525)])])
  return [(box(-9,-9,700,700),['#bfeee0','#5fcfcf','#2aa3c0','#1a78a8','#135a90','#0f4478'],95),(wave(560,16,60),'#0d5f86',40),(f(120,478,1.1),'#ffb02e',0),(f(540,512,1.25,-1),'#ff6a4d',0),(cor(70,1.1),'#f0487f',0),(cor(590,1.1),'#ff7d3c',0),(wave(632,10,70,40),'#f2c983',16)]
def gsav():
  tree=lambda x,y,k:unary_union([poly((x-9*k,y),(x-3*k,y-100*k),(x+9*k,y-100*k),(x+12*k,y)),LineString([(x,y-70*k),(x-46*k,y-122*k)]).buffer(5*k),LineString([(x,y-60*k),(x+54*k,y-120*k)]).buffer(5*k),blob(x-34*k,y-136*k,78*k,20*k),blob(x+46*k,y-130*k,70*k,18*k)])
  return [(box(-9,-9,700,700),['#b3202e','#d8402c','#f0702c','#f99a35','#ffc04f','#ffd877'],90),(blob(330,470,190,190),'#ffb13a',22),(blob(330,470,135,135),'#ffd95f',14),(blob(330,470,78,78),'#fff2b0',5),(wave(548,14,90),'#a53a22',34),(tree(110,612,1.1),'#2f1420',0),(tree(570,604,.8),'#2f1420',0),(wave(606,9,60,30),'#5b1f22',22)]
def gsno():
  m=lambda x,y,w,h:poly((x-w,y),(x-w*.1,y-h),(x+w*.06,y-h*.97),(x+w,y));cap=lambda x,y,w,h:poly((x-w*.42,y-h*.64),(x-w*.1,y-h),(x+w*.06,y-h*.97),(x+w*.4,y-h*.62),(x+w*.16,y-h*.7),(x,y-h*.56),(x-w*.18,y-h*.7))
  fr=lambda x,y,h:poly((x,y-h),(x+h*.2,y-h*.6),(x+h*.1,y-h*.6),(x+h*.28,y-h*.28),(x+h*.14,y-h*.28),(x+h*.36,y),(x-h*.36,y),(x-h*.14,y-h*.28),(x-h*.28,y-h*.28),(x-h*.1,y-h*.6),(x-h*.2,y-h*.6))
  return [(box(-9,-9,700,700),['#123a86','#1f59b0','#3f86d2','#6fb2e6','#a6d6f2','#d9f0fa'],95),(m(130,620,210,220),'#4f7fc0',16),(m(550,620,220,240),'#4f7fc0',18),(cap(130,620,210,220),'#f4fbff',0),(cap(550,620,220,240),'#f4fbff',0),(m(340,640,190,160),'#7fa9dc',12),(cap(340,640,190,160),'#f4fbff',0),(fr(56,636,130),'#1c6e6a',0),(fr(610,636,140),'#1c6e6a',0),(wave(612,10,80),'#e6f4fc',20)]
def gtown():
  hs=lambda x,w,h:unary_union([box(x,640-h,x+w,680),poly((x-8,640-h),(x+w/2,640-h-w*.9),(x+w+8,640-h))]);R=[(box(-9,-9,700,700),['#20206a','#3a2c86','#6a3b98','#a8528f','#e07a78','#ffb36b'],95),(blob(560,110,48,48),'#ffe9a0',0)]
  for x,w,h,c in((-10,90,200,'#8a3f78'),(80,80,150,'#3f6fa8'),(160,90,110,'#c9563f'),(410,90,120,'#3f8f86'),(500,80,170,'#c9563f'),(580,90,210,'#8a3f78')): R+=[(hs(x,w,h),c,7)]+[(box(x+w*.3,640-h+20+j*52,x+w*.7,640-h+52+j*52),'#ffe07a',0) for j in range(int(h//56))]
  return R
LT='<radialGradient id="lt" cx=".5" cy=".42" r=".75"><stop offset="0" stop-color="#fff" stop-opacity=".34"/><stop offset=".6" stop-color="#fff" stop-opacity=".04"/><stop offset="1" stop-color="#0a0416" stop-opacity=".42"/></radialGradient>'
def frameC(): return f'<rect x="9" y="9" width="642" height="642" rx="34" fill="none" stroke="{LEAD}" stroke-width="18"/><rect x="19" y="19" width="622" height="622" rx="26" fill="none" stroke="#c9a24b" stroke-width="3"/>'
def backC(y,t,a,f,g,n,c):
  o=f'<defs>{SHD}{LT}</defs>'+glass(g(),n)+'<rect width="660" height="660" fill="url(#lt)"/>'
  o+=f'<g filter="url(#s2)">{T(str(y),330,206,200,"#fff6d8",ex=f"stroke=\"{LEAD}\" stroke-width=\"26\" stroke-linejoin=\"round\" style=\"paint-order:stroke\"")}</g>'
  o+=f'<path d="M70 250H590L626 342L590 434H70L34 342z" fill="#fff8e4" stroke="{LEAD}" stroke-width="11" stroke-linejoin="round"/><path d="M76 260H584L615 342L584 424H76L45 342z" fill="none" stroke="#c9a24b" stroke-width="3"/>'
  o+=block(t,330,262,490,112,70,'#20162c')+T(f,330,408,min(33,460/tw(f)),c)
  z=min(34,480/tw(a));w=tw(a)*z+50;o+=f'<path d="M{330-w/2:.0f} 566H{330+w/2:.0f}L{330+w/2+22:.0f} 594L{330+w/2:.0f} 622H{330-w/2:.0f}L{330-w/2-22:.0f} 594z" fill="{LEAD}" stroke="#c9a24b" stroke-width="3"/>'+T(a,330,594+z*.34,z,'#ffe9b0')
  return svg(o+frameC()+T(f'№{n}',622,54,20,'#fff6d8','end',f'stroke="{LEAD}" stroke-width="7" style="paint-order:stroke"'))
def rose(cx,cy,R,seed,cols):
  r=random.Random(seed);out=[]
  for k,(a,b,n) in enumerate(((.0,.62,12),(.62,.82,16),(.82,1.0,24))):
    for i in range(n):
      t0=2*math.pi*i/n;t1=2*math.pi*(i+1)/n;S=[t0+(t1-t0)*q/6 for q in range(7)]
      p=Polygon([(cx+R*b*math.cos(t),cy+R*b*math.sin(t)) for t in S]+[(cx+R*a*math.cos(t),cy+R*a*math.sin(t)) for t in reversed(S)]) if a else Polygon([(cx,cy)]+[(cx+R*b*math.cos(t),cy+R*b*math.sin(t)) for t in S])
      out.append(f'<path d="{path(p)}" fill="{jit(cols[(i+k)%len(cols)],r,.05)}" stroke="{LEAD}" stroke-width="7" stroke-linejoin="round"/>')
  return ''.join(out)
JW=['#c8243c','#f2a62c','#1f5fb8','#1f9a86','#7a3aa8','#f0487f']
def frontC(code):
  o=f'<defs>{SHD}{LT}</defs>'+glass([(box(-9,-9,700,700),['#16306f','#1f4690','#2a3a86'],70)],5)+rose(330,330,322,4,JW)+'<rect width="660" height="660" fill="url(#lt)"/>'
  o+=f'<rect x="136" y="136" width="388" height="388" rx="8" fill="#fffaf0" stroke="{LEAD}" stroke-width="13"/><rect x="146" y="146" width="368" height="368" fill="none" stroke="#c9a24b" stroke-width="3"/>'
  o+=f'<rect x="96" y="30" width="468" height="82" rx="10" fill="{LEAD}" stroke="#c9a24b" stroke-width="3"/>'+T('ДИСНЕЙ',330,97,68,'#ffe9b0',ex='letter-spacing="8"')
  o+=f'<rect x="176" y="556" width="308" height="62" rx="10" fill="{LEAD}" stroke="#c9a24b" stroke-width="3"/>'+T('Угадай песню',330,599,38,'#ffe9b0')
  return svg(o+frameC(),f'<div style="position:absolute;left:160px;top:160px;width:340px;height:340px">{qr(code,37).replace("37mm","340px")}</div>')
def labC():
  o=f'<defs>{SHD}{LT}</defs>'+glass([(box(-9,-9,1100,500),['#16306f','#24509c','#3a3a92','#6a3b98'],80)],6,1016,448)
  for x in(-10,1026): o+=rose(x,300,210,3,JW)
  return o+'<rect width="1016" height="448" fill="url(#lt)"/>'+f'<rect x="150" y="26" width="716" height="112" rx="12" fill="{LEAD}" stroke="#c9a24b" stroke-width="4"/>'+T('ДИСНЕЙ',514,122,98,'#ffe9b0',ex='letter-spacing="14"')
# ---- Г. Страна снов
def puff(x,y,k,c,c2,seed=0):
  r=random.Random(seed);C=[(0,0,58),(56,-26,60),(118,-44,74),(184,-20,62),(240,2,50),(120,10,70)];i=uid()
  return f'<g transform="translate({x} {y}) scale({k})" filter="url(#s3)"><defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}"/><stop offset="1" stop-color="{c2}"/></linearGradient><clipPath id="c{i}">{"".join(f"<circle cx=\"{a}\" cy=\"{b}\" r=\"{q}\"/>" for a,b,q in C)}<rect x="-58" y="-10" width="350" height="62" rx="31"/></clipPath></defs><rect x="-70" y="-130" width="400" height="200" fill="url(#{i})" clip-path="url(#c{i})"/></g>'
S3='<filter id="s3" x="-20%" y="-30%" width="140%" height="170%"><feDropShadow dx="0" dy="8" stdDeviation="9" flood-color="#2a1260" flood-opacity=".35"/></filter><filter id="gl" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="9"/></filter><linearGradient id="gd" x1="0" y1="0" x2="0" y2="1"><stop offset=".12" stop-color="#fffbe0"/><stop offset=".5" stop-color="#ffd86a"/><stop offset=".82" stop-color="#f5a02c"/></linearGradient>'
def dust(seed,pts,n,sp=26):
  r=random.Random(seed);o=''
  def B(t): 
    (a,b),(c,d),(e,f),(g,h)=pts;u=1-t;return u**3*a+3*u*u*t*c+3*u*t*t*e+t**3*g,u**3*b+3*u*u*t*d+3*u*t*t*f+t**3*h
  for i in range(n):
    t=r.random();x,y=B(t);s=sp*(.25+t);x+=r.gauss(0,s);y+=r.gauss(0,s);k=r.choice([.5,.7,.9,1.3,2.2,3.4]) ;o+=f'<path transform="translate({x:.0f} {y:.0f}) scale({k})" d="M0-5Q.5-.5 5 0Q.5.5 0 5Q-.5.5-5 0Q-.5-.5 0-5" fill="{r.choice(["#fff8d0","#ffe28a","#ffffff"])}" opacity="{r.uniform(.55,1):.2f}"/>'
  return o
DR=dict(sea=(('#14307a','#2f7fc0','#9fe6e0'),('#e9fbff','#9fd8ee'),'#134f86'),sav=(('#5a1f6e','#d8567a','#ffc27a'),('#fff0dc','#ffb89a'),'#7a2350'),sno=(('#1b2a78','#5f7fd8','#d5e6ff'),('#ffffff','#bcd2f8'),'#2c4aa0'),base=(('#2a1a78','#8a4fc0','#ffb0c8'),('#fff2fa','#e6b6e6'),'#4a2a90'))
def bgD(k,moon=1):
  (a,b,c),(p,q),_=DR[k];d,s=LG(a,c,b);o=f'<defs>{SHD}{S3}{d}</defs><rect width="660" height="660" fill="{s}"/>'+stars(len(k)*7,46,400,'#fff')
  if moon: o+='<g filter="url(#s3)"><path d="M70 42a62 62 0 1 0 66 92a52 52 0 1 1-66-92z" fill="#fff3c0"/></g>'
  return o
def backD(y,t,a,f,g,n,c):
  (_,_,_),(p,q),ink=DR[g];o=bgD(g)+puff(-70,470,1,p,q)+puff(470,452,1.05,p,q)+puff(180,470,1.1,p,q)
  o+=dust(n,[(-10,300),(160,120),(480,330),(680,60)],120)
  o+=f'<g filter="url(#gl)" opacity=".75">{T(str(y),330,236,222,"#ffe9a0")}</g>'+T(str(y),330,236,222,'url(#gd)',ex=f'stroke="{ink}" stroke-width="16" stroke-linejoin="round" style="paint-order:stroke"')
  o+=block(t,330,262,590,140,84,'#ffffff',ex=f'stroke="{ink}" stroke-width="13" stroke-linejoin="round" style="paint-order:stroke"')
  o+=puff(-40,610,1.35,p,p)+puff(330,612,1.35,p,p)+'<rect x="0" y="600" width="660" height="70" fill="'+p+'"/>'
  o+=T(f,330,556,min(40,560/tw(f)),c)+T(a,330,612,min(36,590/tw(a)),'#2a1a4a')+T(f'№{n}',636,42,21,'#fff','end')
  return svg(o)
def frontD(code):
  p,q=DR['base'][1];o=bgD('base',0)+puff(-90,300,1,p,q)+puff(520,250,1,p,q)+puff(-60,640,1.3,p,q)+puff(320,650,1.3,p,q)
  fr=f'<path d="{scal(118,116,424,424,20)}" fill="url(#gd)" stroke="#a85f14" stroke-width="5"/><rect x="128" y="126" width="404" height="404" rx="26" fill="#fff8d8" opacity=".55"/>'
  o+=dust(9,[(0,620),(60,80),(600,20),(660,420)],170,34)+f'<g filter="url(#s3)">{fr}</g><rect x="140" y="138" width="380" height="380" rx="18" fill="#fffaf0" stroke="#a85f14" stroke-width="4"/>'
  o+=T('ДИСНЕЙ',330,86,74,'url(#gd)',ex='stroke="#3a1f86" stroke-width="12" stroke-linejoin="round" style="paint-order:stroke"')+T('Загадай и слушай',330,612,46,'#5a2a90')
  return svg(o,f'<div style="position:absolute;left:158px;top:156px;width:344px;height:344px">{qr(code,37).replace("37mm","344px")}</div>')
def labD():
  (a,b,c),(p,q),_=DR['base'];d,s=LG(a,c,b);o=f'<defs>{SHD}{S3}{d}</defs><rect width="1016" height="448" fill="{s}"/><g transform="scale(1.54 1)">{stars(5,60,300,"#fff")}</g>'
  o+=puff(-90,400,1.2,p,q)+puff(760,390,1.2,p,q)+puff(330,440,1.2,p,q)+dust(3,[(0,330),(300,-60),(700,260),(1020,40)],170,30)
  return o+T('ДИСНЕЙ',508,134,122,'url(#gd)',ex='stroke="#3a1f86" stroke-width="18" stroke-linejoin="round" style="paint-order:stroke"')
# ---- Д. Парк аттракционов
PK=dict(sea=('#35b6e6','#c9f1fb',['#ff4f5e','#ffc531','#2f7fe0','#35b66a'],'#1f5fb8'),sav=('#ffb347','#fff0c4',['#e8413b','#2f9fd8','#8a4fc0','#35a66a'],'#b3301f'),sno=('#7f8ff0','#e2e8ff',['#ff5f9e','#3fb7ff','#ffc531','#4fcf9a'],'#3a3fb0'),base=('#35b6e6','#d6f5fb',['#ff4f5e','#ffc531','#2f7fe0','#35b66a'],'#1f5fb8'))
def wheel(x,y,r,cs,c='#fff'):
  o=f'<path d="M{x} {y}L{x-r*.55} 660M{x} {y}L{x+r*.55} 660" stroke="{c}" stroke-width="12"/><circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{c}" stroke-width="9"/><circle cx="{x}" cy="{y}" r="{r*.8}" fill="none" stroke="{c}" stroke-width="4"/>'+''.join(f'<path d="M{x} {y}L{x+r*math.cos(t*math.pi/5):.0f} {y+r*math.sin(t*math.pi/5):.0f}" stroke="{c}" stroke-width="5"/>' for t in range(10))
  for t in range(10):
    a,b=x+r*math.cos(t*math.pi/5),y+r*math.sin(t*math.pi/5);o+=f'<path d="M{a-15:.0f} {b+4:.0f}h30a15 20 0 0 1-30 0z" fill="{cs[t%4]}"/><path d="M{a-17:.0f} {b+4:.0f}a17 15 0 0 1 34 0z" fill="{cs[(t+1)%4]}"/>'
  return o+f'<circle cx="{x}" cy="{y}" r="13" fill="{cs[1]}"/>'
def tent(x,y,w,h,c,c2='#fff8ec'):
  n=6;s=w/n;ro='';bo=''
  for i in range(n):
    q=c if i%2==0 else c2;ro+=f'<path d="M{x+w/2} {y-h}L{x+i*s:.1f} {y-h*.42:.1f}H{x+(i+1)*s:.1f}z" fill="{q}"/>';bo+=f'<rect x="{x+w*.06+i*s*.88:.1f}" y="{y-h*.42:.1f}" width="{s*.88+.5:.1f}" height="{h*.42+60:.1f}" fill="{q}"/><path d="M{x+i*s:.1f} {y-h*.43:.1f}h{s:.1f}a{s/2:.1f} {s*.5:.1f} 0 0 1 {-s:.1f} 0z" fill="{c2 if i%2==0 else c}"/>'
  return f'<g filter="url(#sh)">{bo}{ro}<path d="M{x+w/2} {y-h+4}v-34l34 11l-34 12" fill="{c}" stroke="#7a5a3a" stroke-width="4"/></g>'
def coaster(c): return f'<g fill="none" stroke-linecap="round"><path d="M-10 560C90 360 150 360 230 520S380 600 450 480S600 380 680 520" stroke="{c}" stroke-width="11"/>'+''.join(f'<path d="M{x} {y}V660" stroke="{c}" stroke-width="4" opacity=".7"/>' for x,y in((40,480),(80,430),(120,404),(160,410),(200,462),(240,540),(430,520),(470,455),(510,430),(550,424),(590,434),(630,464)))+'</g>'
def balloon(x,y,rx,ry,c,ex=0): return f'<path d="M{x} {y+ry}C{x+10} {y+ry+34} {x-12+ex} {y+ry+54} {x+ex} {y+ry+96}" stroke="#fff" stroke-width="4" fill="none"/><g filter="url(#s2)"><path d="M{x-10} {y+ry+13}h20l-10-16z" fill="{c}"/><ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}"/><path d="M{x-rx*.62:.0f} {y-ry*.2:.0f}C{x-rx*.62:.0f} {y-ry*.6:.0f} {x-rx*.3:.0f} {y-ry*.78:.0f} {x-rx*.05:.0f} {y-ry*.8:.0f}" stroke="#fff" stroke-width="11" stroke-linecap="round" fill="none" opacity=".75"/></g>'
def bgE(k):
  a,b,cs,_=PK[k];d,s=LG(a,b);return f'<defs>{SHD}{d}</defs><rect width="660" height="660" fill="{s}"/>'
def ticket(x,y,w,h,c,line): 
  n=int(h//20);s=h/n;side=lambda q:''.join(f'a{s/2:.2f} {s/2:.2f} 0 0 0 0 {q*s:.2f}' for _ in range(n))
  return f'<g filter="url(#s2)"><path d="M{x} {y}H{x+w}{side(1)}H{x}{side(-1)}z" fill="{c}"/></g><rect x="{x+20}" y="{y+13}" width="{w-40}" height="{h-26}" rx="8" fill="none" stroke="{line}" stroke-width="4"/>'
def backE(y,t,a,f,g,n,c):
  q,_,cs,ink=PK[g];o=bgE(g)+cloud(20,300,1,'#fff',.9)+cloud(500,250,1,'#fff',.9)+coaster('#fff')+f'<g filter="url(#sh)">{wheel(118,520,92,cs)}</g>'+tent(470,640,190,170,cs[0])+tent(210,650,150,110,cs[2])
  for i,ch in enumerate(str(y)):
    x=108+i*148;yy=134+(0 if i in(0,3) else -14);o+=balloon(x,yy,78,96,cs[i],(330-x)*.25);o+=T(ch,x,yy+48,134,'#fff',ex=f'stroke="{ink}" stroke-width="15" stroke-linejoin="round" style="paint-order:stroke"',f='dg')
  o+=ticket(28,262,604,196,'#fff8e6',cs[0])+blockd(t,330,280,530,112,62,'#2a1a3a')+T(f,330,430,min(36,520/twd(f)),c,f='dg')
  z=min(30,540/twd(a));w=twd(a)*z+54;o+=f'<g filter="url(#s2)"><rect x="{330-w/2:.0f}" y="580" width="{w:.0f}" height="56" rx="28" fill="{ink}"/></g>'+T(a,330,608+z*.36,z,'#fff',f='dg')
  return svg(o+T(f'№{n}',646,26,17,ink,'end',f='dg'))
def frontE(code):
  q,_,cs,ink=PK['base'];o=bgE('base')+cloud(-10,120,1,'#fff',.9)+cloud(560,140,1,'#fff',.9)+f'<g filter="url(#sh)">{wheel(70,470,86,cs)}</g>'+tent(520,640,190,190,cs[3])
  n=9;s=540/n
  o+=f'<g filter="url(#s2)"><rect x="92" y="120" width="476" height="560" fill="{cs[0]}"/><rect x="92" y="120" width="26" height="560" fill="#c93440"/><rect x="542" y="120" width="26" height="560" fill="#c93440"/></g><rect x="130" y="184" width="400" height="392" rx="10" fill="#fff8e6" stroke="{cs[1]}" stroke-width="10"/>'
  o+='<g filter="url(#s2)">'+''.join(f'<path d="M{60+i*s:.1f} 96h{s:.1f}v56a{s/2:.1f} 26 0 0 1 {-s:.1f} 0z" fill="{"#fff8ec" if i%2 else cs[0]}"/>' for i in range(n))+f'</g><g filter="url(#s2)"><rect x="40" y="16" width="580" height="92" rx="20" fill="{cs[1]}"/></g>'+T('ДИСНЕЙ',333,82,56,ink,f='dg',ex='letter-spacing="6"')
  o+=''.join(f'<circle cx="{58+i*32}" cy="{y}" r="5" fill="#fff"/>' for i in range(18) for y in(26,98))
  o+=ticket(178,592,304,58,cs[1],ink).replace('stroke-width="4"/>','stroke-width="0"/>')+T('КАССА ПЕСЕН',330,630,25,ink,f='dg')
  return svg(o,f'<div style="position:absolute;left:158px;top:210px;width:344px;height:344px">{qr(code,37).replace("37mm","344px")}</div>')
def labE():
  q,b,cs,ink=PK['base'];d,s=LG(q,b);o=f'<defs>{SHD}{d}</defs><rect width="1016" height="448" fill="{s}"/>'+cloud(150,190,1.2)+cloud(760,180,1.2)+f'<g transform="translate(0 -180)">{wheel(96,470,110,cs)}{tent(800,640,220,240,cs[0])}{tent(660,650,150,120,cs[3])}{tent(210,650,170,130,cs[2])}</g>'
  n=16;s=1016/n;o+='<g filter="url(#s2)">'+''.join(f'<path d="M{i*s:.1f} 0h{s:.1f}v134a{s/2:.1f} 26 0 0 1 {-s:.1f} 0z" fill="{"#fff8ec" if i%2 else cs[0]}"/>' for i in range(n))+f'</g><g filter="url(#s2)"><rect x="128" y="18" width="760" height="112" rx="26" fill="{cs[1]}"/></g>'
  return o+T('ДИСНЕЙ',514,112,86,ink,f='dg',ex='letter-spacing="12"')
EXX=[(1989,'Under the Sea','Samuel E. Wright','м/ф «Русалочка»',36),(1994,'Can You Feel the Love Tonight','Elton John','м/ф «Король Лев»',58),(2013,'Do You Want to Build a Snowman?','Kristen Bell, Agatha Lee Monn','м/ф «Холодное сердце»',108)]
V=dict(C=(frontC,backC,(gsea,gsav,gsno),('#0f5f8a','#b3301f','#1f4f9c'),labC),D=(frontD,backD,('sea','sav','sno'),('#125f9a','#b32f5a','#2c4aa0'),labD),E=(frontE,backE,('sea','sav','sno'),('#d8303f','#d8303f','#d8307a'),labE))
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=await b.new_page(viewport={'width':1016,'height':448})
    for n,v in V.items():
      await pg.set_content(f'<meta charset=utf-8><style>{F2}body{{margin:0}}</style><svg width="1016" height="448" viewBox="0 0 1016 448">{v[4]()}</svg>');await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(200);await pg.screenshot(path=f'/tmp/lab{n}.png')
    pg=await b.new_page(viewport={'width':1720,'height':1000})
    for n,(fr,bk,sc,cl,_) in V.items():
      h=fr('12345678')+''.join(bk(e[0],e[1],e[2],e[3],sc[i],e[4],cl[i]) for i,e in enumerate(EXX))
      await pg.set_content(f'<meta charset=utf-8><style>{F2}body{{margin:0;background:#e9e6df}}.w{{display:flex;gap:30px;padding:30px;zoom:.62}}.c{{width:660px;height:660px;flex:none;position:relative;border-radius:40px;overflow:hidden;box-shadow:0 10px 30px #0005}}.c>svg{{position:absolute;inset:0;width:660px;height:661px}}</style><div class=w>{h}</div>');await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(400)
      await pg.screenshot(path=f'/tmp/mk{n}.png',clip=dict(x=0,y=0,width=1720,height=450))
    await b.close()
if __name__=='__main__': asyncio.run(main())
