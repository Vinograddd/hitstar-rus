import sys;sys.path.insert(0,'/home/claude/hitstar-rus/_work/deck9')
from mock3 import *
import random
K2='#1b1210'
def mix(a,b,t): return '#'+''.join(f'{round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t):02x}' for i in(1,3,5))
def wall(i,c,seed=3):
  r=random.Random(seed);m=mix(c,'#000000',.62);o=f'<rect width="660" height="660" fill="{m}"/>'
  for q in range(17):
    for k in range(-1,9):
      x=k*82+(41 if q%2 else 0);f=mix(c,r.choice(['#000000','#ffffff','#ffb27a','#2a0d08']),r.uniform(0,.2));h=r.uniform(-.6,.6)
      o+=f'<rect x="{x+3}" y="{q*36+3+h:.1f}" width="76" height="30" rx="4" fill="{f}"/><path d="M{x+6} {q*36+5+h:.1f}h70" stroke="#fff" stroke-opacity=".13" stroke-width="2.500" stroke-linecap="round"/><path d="M{x+6} {q*36+32+h:.1f}h70" stroke="#000" stroke-opacity=".28" stroke-width="3" stroke-linecap="round"/>'
  o+=f'<defs><filter id="wt{i}" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".035 .06" numOctaves="4" seed="{seed}"/><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 1.5 -.62"/></filter>{rg("wl"+i,[(0,"#ffe3b0",.62),(.35,"#ffc27a",.22),(.62,"#000",.12),(1,"#000",.82)],.47,.42,.74)}</defs><rect width="660" height="660" filter="url(#wt{i})" opacity=".5"/><rect width="660" height="660" fill="url(#wl{i})"/>'
  return o
def sign(t,cx,y0,w,h,sz,c,i,ty,ls=6,n=(17,5)):
  """Вывеска: цветной щит с лампочками по краю и чистыми крупными цифрами."""
  x0=cx-w/2;x1=cx+w/2;y1=y0+h;q=24;P=lambda d:(lambda a,b,u,v,k:f'M{a+k} {b}H{u-k}Q{u-k} {b+k} {u} {b+k}V{v-k}Q{u-k} {v-k} {u-k} {v}H{a+k}Q{a+k} {v-k} {a} {v-k}V{b+k}Q{a+k} {b+k} {a+k} {b}z')(x0+d,y0+d,x1-d,y1-d,q)
  dk=mix(c,'#000000',.58);o=f'<defs>{gr("sf"+i,[(0,mix(c,"#ffffff",.18)),(.5,c),(1,mix(c,"#000000",.34))])}{gr("sc"+i,[(0,"#ffffff"),(.5,"#fff4d2"),(1,"#ffd98c")])}{gr("sr"+i,GOLD)}<filter id="lg{i}" x="-15%" y="-40%" width="130%" height="180%"><feGaussianBlur stdDeviation="7"/></filter><filter id="ls{i}" x="-25%" y="-40%" width="150%" height="190%"><feGaussianBlur stdDeviation="10"/></filter></defs>'
  o+=f'<path d="{P(0)}" transform="translate(6 14)" fill="#000" opacity=".65" filter="url(#ls{i})"/>'+''.join(f'<path d="{P(0)}" transform="translate(0 {k})" fill="{dk}" stroke="{dk}" stroke-width="6" stroke-linejoin="round"/>' for k in(10,5))
  o+=f'<path d="{P(0)}" fill="url(#sr{i})" stroke="#5a3606" stroke-width="2.500"/><path d="{P(7)}" fill="{dk}"/><path d="{P(25)}" fill="url(#sf{i})" stroke="url(#sr{i})" stroke-width="3.500"/>'
  L=[(x0+q+14+k*(w-2*q-28)/n[0],yy) for k in range(n[0]+1) for yy in(y0+16,y1-16)]+[(xx,y0+q+16+k*(h-2*q-32)/n[1]) for k in range(n[1]+1) for xx in(x0+16,x1-16)]
  o+=f'<g fill="#ffcf5a" opacity=".85" filter="url(#lg{i})">'+''.join(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="10"/>' for a,b in L)+'</g>'+''.join(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="6.800" fill="#ffe48a" stroke="#7a3d06" stroke-width="1.800"/><circle cx="{a-1.2:.1f}" cy="{b-1.6:.1f}" r="3" fill="#fffdf0"/>' for a,b in L)
  a=f'text-anchor="middle" font-family="dela" font-size="{sz}" letter-spacing="{ls}" stroke-linejoin="round"'
  o+=''.join(f'<text x="{cx+ls/2+k*.7:.1f}" y="{ty+k}" {a} fill="{dk}" stroke="{dk}" stroke-width="9">{t}</text>' for k in(9,6,3))
  return o+f'<text x="{cx+ls/2}" y="{ty}" {a} fill="url(#sc{i})" stroke="{dk}" stroke-width="7" style="paint-order:stroke">{t}</text>'
def board(x,y,w,h,i,lamps=0):
  o=f'<defs>{gr("bd"+i,[(0,"#fffdf3"),(.55,"#fff5d6"),(1,"#ffe3a0")])}{gr("br"+i,[(0,"#5c646b"),(.12,"#23282d"),(1,"#0f1215")])}<filter id="bb{i}" x="-20%" y="-40%" width="140%" height="180%"><feGaussianBlur stdDeviation="20"/></filter></defs><rect x="{x-14}" y="{y-10}" width="{w+28}" height="{h+34}" rx="12" fill="#ffd98a" opacity=".6" filter="url(#bb{i})"/><rect x="{x-13}" y="{y-13}" width="{w+26}" height="{h+26}" rx="12" fill="url(#br{i})" stroke="#000" stroke-width="2"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="url(#bd{i})"/><path d="M{x+3} {y+3}H{x+w-3}" stroke="#fff" stroke-width="4"/>'
  return o
def stage(i):
  o=f'<defs>{gr("sg"+i,[(0,"#a5622c"),(.5,"#74401a"),(1,"#3c1f0b")])}{rg("sp"+i,[(0,"#fff0c0",.95),(.5,"#ffdf95",.5),(1,"#ffdf95",0)],.5,.5,.5)}</defs><path d="M0 566H660V660H0z" fill="url(#sg{i})"/>'+''.join(f'<path d="M{330+(x-330)*.55:.0f} 566L{x} 660" stroke="#2a1306" stroke-width="2.600" opacity=".65"/>' for x in range(-160,860,52))+'<path d="M0 566H660" stroke="#f0b878" stroke-width="3" opacity=".75"/><rect y="552" width="660" height="14" fill="#160c08"/>'
  return o
def crowd(i,seed):
  """Зал со спины: тёмные силуэты с тёплым контровым светом, кто-то вскинул руки."""
  r=random.Random(seed*7+1);rim='#ff9d4a';D0='#0d0504';back=front=''
  def person(x,y,w,t,lift):
    bun=f'<circle cx="{x}" cy="{y-w*.92:.1f}" r="{w*.3:.1f}"/>' if t==1 else f'<path d="M{x-w*.6:.0f} {y+w*.5:.0f}Q{x-w*.95:.0f} {y-w*.9:.0f} {x} {y-w*.86:.0f}Q{x+w*.95:.0f} {y-w*.9:.0f} {x+w*.6:.0f} {y+w*.5:.0f}z"/>' if t==2 else f'<path d="M{x-w*.92:.0f} {y-w*.34:.0f}Q{x} {y-w*.16:.0f} {x+w*.92:.0f} {y-w*.34:.0f}L{x+w*.9:.0f} {y-w*.44:.0f}Q{x+w*.5:.0f} {y-w*.42:.0f} {x+w*.5:.0f} {y-w*.6:.0f}Q{x+w*.4:.0f} {y-w*1.08:.0f} {x} {y-w*1.02:.0f}Q{x-w*.4:.0f} {y-w*1.08:.0f} {x-w*.5:.0f} {y-w*.6:.0f}Q{x-w*.5:.0f} {y-w*.42:.0f} {x-w*.9:.0f} {y-w*.44:.0f}z"/>' if t==3 else ''
    g=f'<ellipse cx="{x}" cy="{y}" rx="{w*.56:.1f}" ry="{w*.7:.1f}"/><ellipse cx="{x-w*.57:.1f}" cy="{y+w*.06:.1f}" rx="{w*.12:.1f}" ry="{w*.19:.1f}"/><ellipse cx="{x+w*.57:.1f}" cy="{y+w*.06:.1f}" rx="{w*.12:.1f}" ry="{w*.19:.1f}"/>{bun}<path d="M{x-w*.3:.0f} {y+w*.4:.0f}V{y+w*.72:.0f}Q{x-w*1.12:.0f} {y+w*.82:.0f} {x-w*1.2:.0f} {y+w*2:.0f}H{x+w*1.2:.0f}Q{x+w*1.12:.0f} {y+w*.82:.0f} {x+w*.3:.0f} {y+w*.72:.0f}V{y+w*.4:.0f}z"/>'
    if lift: # поднятая ладонь
      hx,hy=x+lift*w*1.02,y-w*.92;g+=f'<path d="M{x+lift*w*.78:.0f} {y+w*1.3:.0f}Q{x+lift*w*1.3:.0f} {y+w*.2:.0f} {hx:.0f} {hy:.0f}" fill="none" stroke-width="{w*.34:.0f}" stroke-linecap="round"/><g transform="translate({hx:.0f} {hy:.0f}) rotate({lift*8}) scale({w/44:.2f})"><path d="M-11 8Q-14 -12 -12 -14Q-9 -16 -8 -8L-7 -26Q-4 -30 -2 -25L-1 -10L3 -28Q6 -31 8 -26L6 -8L13 -20Q17 -21 16 -16L10 8z" stroke-width="2"/></g>'
    f=lambda c:f'<g fill="{c}" stroke="{c}" stroke-width="0">{g}</g>'.replace('stroke-width="0">',f'stroke-width="1" style="--c:{c}">')
    return f'<g transform="translate(0 -2.600)">{f(rim)}</g>{f(D0)}'
  xs=[-4,70,146,222,300,378,452,664];T=[0,1,2,0,3,0,2,1];k=seed%5
  for j,x in enumerate(xs): back+=person(x+r.uniform(-6,6),r.uniform(634,641),39,T[(j+k)%8],0) if j%2 else ''
  for j,x in enumerate(xs): front+=person(x+r.uniform(-6,6),r.uniform(646,652),44,T[(j+k)%8],[0,0,1,0,-1,0,0,0][(j+k)%8]) if j%2==0 else ''
  front+=person(552,668,42,0,0)+person(618,664,40,0,0)
  return f'<g opacity=".98">{back}{front}</g>'
G2=lambda i:gr('gd'+i,GOLD)
# костюмы микрофона: сам он от x=-58 до 58, верх -190, шея 10
def wear(e,i):
  k=K2;o='';b=''   # b — позади микрофона
  if e==0: # цилиндр, усы, бабочка, монокль
    o=f'<defs>{gr("h"+i,[(0,"#15161c"),(.25,"#4c4f5e"),(.5,"#1d1e26"),(1,"#0d0d12")],1,0)}</defs><path d="M-50 -178L-56 -262Q0 -280 56 -262L50 -178z" fill="url(#h{i})" stroke="#07070a" stroke-width="3"/><path d="M-52 -202Q0 -186 52 -202L50 -178Q0 -164 -50 -178z" fill="#c8272d"/><path d="M-96 -180Q0 -150 96 -180Q90 -160 60 -158Q0 -142 -60 -158Q-90 -160 -96 -180z" fill="url(#h{i})" stroke="#07070a" stroke-width="3"/>'
    o+=f'<path d="M0 -52Q-18 -76 -42 -62Q-60 -50 -76 -72Q-76 -36 -40 -36Q-14 -36 0 -46Q14 -36 40 -36Q76 -36 76 -72Q60 -50 42 -62Q18 -76 0 -52z" fill="{k}" stroke="#000" stroke-width="2"/><path d="M-60 -52Q-42 -46 -26 -56" stroke="#6b5048" stroke-width="4" fill="none" stroke-linecap="round"/>'
    o+='<path d="M0 26L-52 2V54zM0 26L52 2V54z" fill="#d8322f" stroke="#6b0f10" stroke-width="3" stroke-linejoin="round"/><path d="M-46 14L-14 25M46 14L14 25" stroke="#ff8a80" stroke-width="4" stroke-linecap="round"/><circle cy="27" r="12" fill="#b5201f" stroke="#6b0f10" stroke-width="3"/>'
  if e==1: # кок и тёмные очки, галстук с пальмой
    o=f'<defs>{gr("h"+i,[(0,"#a4602c"),(.5,"#6d3716"),(1,"#3d1c09")],.6,1)}</defs><path d="M-62 -128Q-82 -190 -50 -214Q-56 -246 -8 -246Q16 -286 64 -270Q112 -262 104 -222Q98 -196 68 -194Q70 -160 60 -128Q56 -156 42 -168Q0 -156 -34 -172Q-54 -160 -62 -128z" fill="url(#h{i})" stroke="#2a1206" stroke-width="3.500" stroke-linejoin="round"/><path d="M-30 -214Q0 -254 62 -246M-18 -192Q22 -222 82 -220M-44 -196Q-40 -210 -30 -218" stroke="#d99a5e" stroke-width="5" fill="none" stroke-linecap="round" opacity=".85"/>'
    o+=f'<path d="M-70 -122H-8L-12 -92Q-38 -76 -60 -94zM8 -122H70L60 -94Q38 -76 12 -92z" fill="#14151a" stroke="#000" stroke-width="3" stroke-linejoin="round"/><path d="M-8 -116H8" stroke="#14151a" stroke-width="8"/><path d="M-56 -114l16 14M22 -114l16 14" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".7"/>'
    o+='<path d="M-15 14H15L11 32L28 116L0 146L-28 116L-11 32z" fill="#ff8a1f" stroke="#7a3300" stroke-width="3" stroke-linejoin="round"/><path d="M0 128V82M0 82q-15 -9 -19 5M0 82q15 -9 19 5M0 82q-9 -18 -16 -9M0 82q9 -18 16 -9" stroke="#0f7a52" stroke-width="5" fill="none" stroke-linecap="round"/><circle cx="0" cy="52" r="7" fill="#fff0b0"/>'
  if e==2: # шляпа из газеты, очки с изолентой
    o=f'<defs>{gr("h"+i,[(0,"#fffdf2"),(1,"#d9d0b6")])}</defs><path d="M-88 -164L0 -262L88 -164Q0 -186 -88 -164z" fill="url(#h{i})" stroke="#6b6450" stroke-width="3" stroke-linejoin="round"/><path d="M0 -262V-178" stroke="#a79f86" stroke-width="3"/><path d="M-88 -164Q0 -188 88 -164L78 -142Q0 -164 -78 -142z" fill="#efe7cf" stroke="#6b6450" stroke-width="3" stroke-linejoin="round"/>'+''.join(f'<path d="M{a} {y}h{w}" stroke="#7d7560" stroke-width="3.400"/>' for a,y,w in((-36,-206,28),(-44,-196,36),(-24,-218,16),(9,-218,14),(9,-206,30),(9,-196,38)))+'<text x="-34" y="-158" font-family="play" font-weight="900" font-size="15" fill="#4a4436" transform="rotate(-1 0 -160)">СМЕХ</text>'
    o+=f'<g fill="#e9fbff" fill-opacity=".55" stroke="#4a2a14" stroke-width="7"><circle cx="-31" cy="-112" r="25"/><circle cx="31" cy="-112" r="25"/></g><path d="M-6 -114H6" stroke="#4a2a14" stroke-width="7"/><rect x="-9" y="-122" width="18" height="15" rx="2" fill="#3f8fd0"/><path d="M-44 -122l12 -7M18 -122l12 -7" stroke="#fff" stroke-width="5" stroke-linecap="round"/>'
    o+=''.join(f'<path d="M{-40+j*20} 6L{-46+j*23} 74" stroke="#fff" stroke-width="0"/>' for j in(0,))+'<path d="M-50 14Q0 44 50 14L42 40Q0 66 -42 40z" fill="#d8322f" stroke="#6b0f10" stroke-width="3" stroke-linejoin="round"/><path d="M6 44L40 92L12 88L-2 104L-14 50z" fill="#d8322f" stroke="#6b0f10" stroke-width="3" stroke-linejoin="round"/>'+''.join(f'<circle cx="{a}" cy="{y}" r="4.500" fill="#fff"/>' for a,y in((-28,34),(-6,42),(18,38),(36,26),(8,64),(18,80)))
  if e==3: # ушанка и шарф
    o=f'<defs>{gr("h"+i,[(0,"#a8744a"),(1,"#6a4122")])}{gr("f"+i,[(0,"#8a5a36"),(1,"#4c2b14")])}</defs><path d="M-62 -164Q-60 -238 0 -240T62 -164z" fill="url(#h{i})" stroke="#2f1809" stroke-width="3.500"/><path d="M0 -240V-196" stroke="#3a1f0c" stroke-width="3" opacity=".6"/>'
    fur=lambda p:f'<path d="{p}" fill="url(#f{i})" stroke="#2f1809" stroke-width="3.500" stroke-linejoin="round"/>'
    o+=fur('M-74 -156q-8 -18 2 -32q-2 -14 14 -18q8 -12 22 -6q12 -10 24 -2q12 -8 24 0q12 -8 24 4q14 -4 20 10q16 4 12 20q10 14 2 28q-6 10 -18 6q-14 8 -28 2q-14 6 -26 0q-14 8 -28 0q-16 6 -26 -2q-14 2 -18 -10z')
    o+=fur('M-60 -152q-20 -2 -26 14q-12 14 -4 30q-8 16 4 28q4 16 18 12q12 0 12 -14q8 -14 2 -28q6 -16 -6 -42z')+fur('M60 -152q20 -2 26 14q12 14 4 30q8 16 -4 28q-4 16 -18 12q-12 0 -12 -14q-8 -14 -2 -28q-6 -16 6 -42z')
    o+='<path d="M-44 -192q10 8 6 18M-10 -196q8 10 2 20M24 -194q8 10 2 20M50 -186q4 10 -2 16" stroke="#c4966a" stroke-width="3.500" fill="none" stroke-linecap="round" opacity=".8"/><path d="M-72 -72q-4 20 4 34M72 -72q4 20 -4 34" stroke="#2f1809" stroke-width="4" fill="none" stroke-linecap="round"/>'
    o+='<path d="M-56 4Q0 38 56 4L60 32Q0 70 -60 32z" fill="#2f7fc4" stroke="#0f2f50" stroke-width="3" stroke-linejoin="round"/><path d="M10 44L44 40L58 128L22 134z" fill="#2f7fc4" stroke="#0f2f50" stroke-width="3" stroke-linejoin="round"/><path d="M-34 16l-4 28M-8 24v30M20 23l3 29M18 72l33 -5M22 96l33 -5" stroke="#fff" stroke-width="8"/><path d="M24 134l2 14M34 132l3 14M45 130l3 14M56 128l3 13" stroke="#2f7fc4" stroke-width="5" stroke-linecap="round"/>'
  if e==4: # кепка, очки, малиновый пиджак, цепь
    b='<path d="M-18 40Q-92 52 -100 130L-104 210H104L100 130Q92 52 18 40z" fill="#a81648" stroke="#4a0419" stroke-width="3.500"/><path d="M-14 40L0 210L14 40z" fill="#141418"/><path d="M-18 38L-56 78L-34 92L-8 210H0zM18 38L56 78L34 92L8 210H0z" fill="#cf2a60" stroke="#4a0419" stroke-width="3" stroke-linejoin="round"/>'
    o=f'<defs>{gr("h"+i,[(0,"#4a4a55"),(.5,"#26262d"),(1,"#101014")])}{G2(i)}</defs><path d="M-66 -168Q-84 -226 -10 -234Q74 -238 72 -172Q30 -186 -66 -168z" fill="url(#h{i})" stroke="#050507" stroke-width="3.500"/><path d="M-66 -168Q0 -190 72 -172Q104 -168 108 -150Q60 -164 -62 -150Q-76 -156 -66 -168z" fill="#1c1c22" stroke="#050507" stroke-width="3"/><path d="M-10 -234Q-26 -206 -34 -174M-8 -234Q24 -208 34 -176" stroke="#70707e" stroke-width="3" fill="none" opacity=".7"/><circle cx="-8" cy="-235" r="6" fill="#26262d" stroke="#050507" stroke-width="2"/>'
    o+='<path d="M-68 -126H-6V-98Q-10 -86 -22 -86H-52Q-66 -86 -68 -102zM6 -126H68V-102Q66 -86 52 -86H22Q10 -86 6 -98z" fill="#14151a" stroke="#d9a62e" stroke-width="4"/><path d="M-6 -118H6" stroke="#d9a62e" stroke-width="6"/><path d="M-58 -116l14 14M18 -116l14 14" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".65"/>'
    o+=f'<path d="M-40 36Q-34 96 0 100T40 36" fill="none" stroke="#6b3a05" stroke-width="17"/><path d="M-40 36Q-34 96 0 100T40 36" fill="none" stroke="url(#gd{i})" stroke-width="12"/><path d="M-40 36Q-34 96 0 100T40 36" fill="none" stroke="#6b3a05" stroke-width="12" stroke-dasharray="2.500 9"/><circle cy="116" r="24" fill="url(#gd{i})" stroke="#6b3a05" stroke-width="3.500"/><text y="126" text-anchor="middle" font-family="dela" font-size="28" fill="#6b3a05">Х</text>'
  if e==5: # блондинка: парик, очки-сердечки, боа
    b=f'<defs>{gr("h"+i,[(0,"#ffe98f"),(.5,"#f4c343"),(1,"#c98a1a")])}</defs><path d="M-52 -180Q-112 -120 -92 -20Q-104 36 -70 48Q-40 40 -44 -10L44 -10Q40 40 70 48Q104 36 92 -20Q112 -120 52 -180z" fill="url(#h{i})" stroke="#7a4d08" stroke-width="3.500"/><path d="M-80 -90Q-88 -30 -74 30M-64 -100Q-72 -30 -60 34M80 -90Q88 -30 74 30M64 -100Q72 -30 60 34" stroke="#b97a12" stroke-width="3.500" fill="none" opacity=".7"/>'
    o=f'<path d="M-68 -96Q-86 -224 6 -226Q88 -222 68 -96Q62 -146 22 -176Q-14 -140 -52 -140Q-66 -126 -68 -96z" fill="url(#h{i})" stroke="#7a4d08" stroke-width="3.500" stroke-linejoin="round"/><path d="M14 -212Q-34 -206 -54 -160M22 -204Q58 -190 60 -140" stroke="#fff6c4" stroke-width="6" fill="none" stroke-linecap="round" opacity=".8"/>'
    ht=lambda x:f'<path d="M{x} -78C{x-46} -106 {x-30} -138 {x-10} -132Q{x} -128 {x} -118Q{x} -128 {x+10} -132C{x+30} -138 {x+46} -106 {x} -78z" fill="#ff3d8b" fill-opacity=".9" stroke="#fff" stroke-width="5" stroke-linejoin="round"/><path d="M{x-20} -118l9 -6" stroke="#fff" stroke-width="5" stroke-linecap="round"/>'
    o+=ht(-32)+ht(32)
    r=random.Random(5);P=[(-62+j*8.8,18+22*math.sin(math.pi*j/14)) for j in range(15)]+[(56+j*3,30+j*17) for j in range(6)]
    o+=''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(13,17):.1f}" fill="{r.choice(["#ff6fae","#ff8fc2","#f9559d"])}"/>' for x,y in P)+''.join(f'<path d="M{x-7:.0f} {y+3:.0f}q6 -9 13 -5" stroke="#ffd0e6" stroke-width="3" fill="none" stroke-linecap="round"/>' for x,y in P[::2])
  if e==6: # шапка, наушники, борода
    o=f'<defs>{gr("h"+i,[(0,"#ff9a4d"),(1,"#d9480f")])}{gr("e"+i,[(0,"#5ff0e6"),(1,"#0d8f95")])}</defs><path d="M-62 -146Q-68 -238 0 -240T62 -146z" fill="url(#h{i})" stroke="#6b1f02" stroke-width="3.500"/><path d="M-36 -228Q-44 -190 -40 -160M-12 -238V-160M14 -238V-160M38 -226Q44 -190 40 -160" stroke="#b83a08" stroke-width="4" fill="none" opacity=".6"/><path d="M-68 -156Q0 -178 68 -156L66 -130Q0 -152 -66 -130z" fill="#e85c1c" stroke="#6b1f02" stroke-width="3.500" stroke-linejoin="round"/>'
    o+=f'<path d="M-72 -116Q-84 -262 0 -262T72 -116" fill="none" stroke="#0c2b30" stroke-width="17"/><path d="M-72 -116Q-84 -262 0 -262T72 -116" fill="none" stroke="url(#e{i})" stroke-width="10"/>'+''.join(f'<rect x="{x}" y="-134" width="32" height="60" rx="15" fill="url(#e{i})" stroke="#0c2b30" stroke-width="3.500"/><path d="M{x+10} -122v34" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".6"/>' for x in(-92,60))
    o+='<path d="M-60 -72Q-48 -62 -26 -64Q-10 -76 0 -66Q10 -76 26 -64Q48 -62 60 -72Q66 14 32 34Q0 58 -32 34Q-66 14 -60 -72z" fill="#6b3a1c" stroke="#2f1507" stroke-width="3.500" stroke-linejoin="round"/><path d="M-22 -42Q0 -26 22 -42Q14 -22 0 -22T-22 -42z" fill="#2a0c08"/><path d="M-42 -46Q-40 -10 -26 14M42 -46Q40 -10 26 14M-8 -8V30M10 -8V28" stroke="#9a5f33" stroke-width="4" fill="none" stroke-linecap="round" opacity=".8"/>'
  return b,o
EYE='<g><circle cx="-26" cy="-116" r="19" fill="#fff" stroke="#1b1210" stroke-width="4"/><circle cx="26" cy="-116" r="19" fill="#fff" stroke="#1b1210" stroke-width="4"/><circle cx="-31" cy="-112" r="8" fill="#1b1210"/><circle cx="21" cy="-112" r="8" fill="#1b1210"/><circle cx="-34" cy="-116" r="3" fill="#fff"/><circle cx="18" cy="-116" r="3" fill="#fff"/></g>'
ARC='<path d="M-46 -108Q-28 -140 -10 -108M10 -108Q28 -140 46 -108" fill="none" stroke="#f4f7f9" stroke-width="16" stroke-linecap="round"/><path d="M-46 -108Q-28 -140 -10 -108M10 -108Q28 -140 46 -108" fill="none" stroke="#1b1210" stroke-width="8" stroke-linecap="round"/>'
NOSE='<circle cy="-88" r="15" fill="#e3202c" stroke="#5a0a10" stroke-width="3"/><circle cx="-5" cy="-94" r="4.500" fill="#fff" opacity=".85"/>'
MOU='<path d="M-44 -64Q0 -48 44 -64Q42 -12 0 -12T-44 -64z" fill="#4a0a12" stroke="#1b1210" stroke-width="5" stroke-linejoin="round"/><path d="M-36 -57Q0 -45 36 -57L33 -45Q0 -35 -33 -45z" fill="#fffdf4"/><path d="M-20 -21Q0 -38 20 -21Q0 -10 -20 -21z" fill="#ff6f7d"/>'
def star9(x,y,k,i,e):
  b,o=wear(e,i) if e is not None else ('','<path d="M0 26L-52 2V54zM0 26L52 2V54z" fill="#d8322f" stroke="#6b0f10" stroke-width="3" stroke-linejoin="round"/><circle cy="27" r="12" fill="#b5201f" stroke="#6b0f10" stroke-width="3"/>')
  m=mic(0,0,1,i);cut=m.index('<path d="M-20 6H20L14 62H-14z"')
  return f'<g transform="translate({x} {y}) scale({k})"><ellipse cx="26" cy="-60" rx="110" ry="150" fill="#000" opacity=".28" filter="url(#ls{i})"/>{m[:cut]}{b}{m[cut:]}{EYE if e in(None,3) else EYE if e==2 else ARC if e in(0,6) else ''}{'' if e in(0,6) else MOU}{o}{NOSE}</g>'
E9=[('#8a5a3c','#c8272d'),('#9c4a34','#13857a'),('#8f6a3a','#d8741a'),('#8a3f2c','#2368b0'),('#5d4a6b','#c01f55'),('#a3506a','#d92b86'),('#3f5a68','#6a3fe0')]
def beam(i): return f'<defs>{gr("bm"+i,[(0,"#fff4cf"),(1,"#fff4cf")])}<linearGradient id="bq{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff4cf" stop-opacity=".5"/><stop offset="1" stop-color="#fff4cf" stop-opacity=".05"/></linearGradient></defs><filter id="bf{i}" x="-20%" y="-10%" width="140%" height="120%"><feGaussianBlur stdDeviation="11"/></filter><g filter="url(#bf{i})"><path d="M570 -40H610L700 600H430z" fill="url(#bq{i})"/><path d="M-10 -20H40L240 600H40z" fill="url(#bq{i})" opacity=".45"/></g>'
def ub(s,col=1):
  e=era9(s['year']);c,l=E9[e];i=f'u{s["card"]}';z,t=tt(s,404,186,72,42)
  sv=wall(i,c,7+e)+beam(i)+stage(i)+f'<ellipse cx="556" cy="592" rx="140" ry="24" fill="url(#sp{i})"/>'+sign(s['year'],330,24,572,196,136,l,i,171)
  sv+=board(36,322,416,190,i)+star9(560,506,.81,i,e)+crowd(i,s['card'])
  sv+=f'<rect x="186" y="513" width="116" height="32" rx="6" fill="#d9a62e" stroke="#5a3606" stroke-width="2.500"/><path d="M190 517H298" stroke="#fff0b5" stroke-width="2.500"/>'
  h=T(20,240,620,52,html.escape(s['artist']),f'font-weight:700;font-size:{min(48,int(580/pw(s["artist"].upper())))}px;text-transform:uppercase;letter-spacing:.04em;color:#fff6e2;text-shadow:0 3px 0 rgba(0,0,0,.75),0 0 12px rgba(0,0,0,.6);white-space:nowrap')
  h+=T(40,322,408,192,t,f'font-weight:700;font-size:{z}px;line-height:1.08;color:#16181b;white-space:nowrap')+T(186,513,116,32,f'№ {s["card"]}','font-weight:700;font-size:22px;color:#3d2303')
  return card(sv,h,'#120a07')
def uf(s,col=1):
  i='uq';sv=wall(i,'#9c4a34',5)+beam(i)+stage(i)+sign('ХОХМА',310,12,470,120,66,'#c8272d',i,96,4,(15,2))+board(111,162,398,398,i)+star9(590,506,.62,i,None)+crowd(i,3)
  return card(sv,f'<div style="position:absolute;left:133px;top:184px;width:354px;height:354px">{QRB(s,354)}</div>','#120a07')
async def shot(cards,path,cols,vw,sc=2):
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=await b.new_page(viewport={'width':vw,'height':500},device_scale_factor=sc)
    await pg.set_content(f'<meta charset=utf-8><style>{FN+JF+CSS+JCSS}body{{background:#ebe7df;margin:0;padding:4mm;display:grid;grid-template-columns:repeat({cols},66mm);gap:4mm}}.w{{position:relative;width:66mm;height:66mm;border-radius:4mm;overflow:hidden;box-shadow:0 1mm 3mm rgba(0,0,0,.3)}}</style>'+''.join(f'<div class="w">{c}</div>' for c in cards))
    await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(800);print(await pg.evaluate(CHKJ));await pg.screenshot(path=path,full_page=True);await b.close()
if __name__=='__main__':
  f=lambda t:next(s for s in S9 if s['title'].startswith(t))
  X=[f(t) for t in('Всё хорошо','Я одессит','Канатчикова','Тридцать','Я на тебе','Dancing','Skibidi')]
  asyncio.run(shot([uf(X[4])]+[ub(s) for s in X],'/home/claude/out/hohma-standup.png',4,1075))
