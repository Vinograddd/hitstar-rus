import sys;sys.path.insert(0,'/home/claude/hitstar-rus/_work/deck9')
from mock2 import *
def gr(i,st,x2=0,y2=1): return f'<linearGradient id="{i}" x1="0" y1="0" x2="{x2}" y2="{y2}">'+''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in st)+'</linearGradient>'
def rg(i,st,cx=.5,cy=.5,r=.7): return f'<radialGradient id="{i}" cx="{cx}" cy="{cy}" r="{r}">'+''.join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o,c,a in st)+'</radialGradient>'
GOLD=[(0,'#fff6c9'),(.32,'#f7cf5a'),(.52,'#c98a1e'),(.6,'#f3c94f'),(1,'#a8650f')]
# ================= 1. ТЕАТР КОМЕДИИ
def cur(i,c0,c1,c2,n,x0,w): # складки бархата
  g=''.join(gr(f'{i}{k}',[(0,c0),(.28,c1),(.45,c2),(.62,c1),(1,c0)],1,0) for k in(0,))
  return f'<defs>{g}</defs>'+''.join(f'<rect x="{x0+k*w/n:.1f}" y="-5" width="{w/n+.8:.1f}" height="670" fill="url(#{i}0)"/>' for k in range(n))
def mask(x,y,k,i,rib=''):
  o=f'<g transform="translate({x} {y}) scale({k})"><defs>{gr("mg"+i,[(0,"#fff3bf"),(.4,"#f6cb53"),(.75,"#d99a26"),(1,"#9a5a0e")],.5,1)}{rg("mh"+i,[(0,"#fff",.85),(1,"#fff",0)],.5,.5,.5)}</defs>'
  o+=''.join(f'<path d="M{s*88} -56C{s*150} -96 {s*166} -10 {s*214} -44C{s*236} -58 {s*250} -40 {s*262} -20L{s*236} -10L{s*250} 14C{s*220} -8 {s*206} 24 {s*168} 18C{s*132} 12 {s*122} -26 {s*88} -22z" fill="{rib}" stroke="#3a0a08" stroke-width="3.500" stroke-linejoin="round"/><path d="M{s*98} -40C{s*146} -62 {s*160} 6 {s*206} -14" fill="none" stroke="#fff" stroke-opacity=".28" stroke-width="7" stroke-linecap="round"/>' for s in((-1,1) if rib else ()))
  o+=f'<path d="M-98 -84Q-52 -72 0 -100Q52 -72 98 -84Q118 24 66 84Q0 142 -66 84Q-118 24 -98 -84z" fill="url(#mg{i})" stroke="#5e3206" stroke-width="5" stroke-linejoin="round"/><path d="M-86 -68Q-46 -58 0 -82Q46 -58 86 -68" fill="none" stroke="#fff7d2" stroke-width="4" stroke-linecap="round" opacity=".9"/>'
  o+='<path d="M-78 -40Q-44 -78 -14 -46M14 -46Q44 -78 78 -40" fill="none" stroke="#8a5110" stroke-width="7" stroke-linecap="round"/><path d="M-72 -8Q-42 -50 -12 -8Q-42 -26 -72 -8zM12 -8Q42 -50 72 -8Q42 -26 12 -8z" fill="#2a0c08" stroke="#5e3206" stroke-width="3" stroke-linejoin="round"/>'
  o+='<path d="M-9 -40Q-12 2 -21 16Q0 32 21 16Q12 2 9 -40" fill="none" stroke="#8a5110" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><path d="M-5 -30Q-7 0 -9 10" stroke="#fff7d2" stroke-width="5" fill="none" stroke-linecap="round"/>'
  o+='<path d="M-74 26Q-46 46 0 46T74 26Q70 104 0 108Q-70 104 -74 26z" fill="#2a0c08" stroke="#5e3206" stroke-width="5" stroke-linejoin="round"/><path d="M-60 41Q-32 56 0 56T60 41Q58 60 50 66Q0 74 -50 66Q-58 60 -60 41z" fill="#fff8e8"/><path d="M-36 94Q0 70 36 94Q0 108 -36 94z" fill="#c4322c"/>'
  return o+f'<ellipse cx="-62" cy="12" rx="22" ry="15" fill="url(#mh{i})"/><ellipse cx="62" cy="12" rx="18" ry="12" fill="url(#mh{i})" opacity=".7"/></g>'
def valance(i,c0,c1,c2):
  o=f'<defs>{gr("v"+i,[(0,c0),(.45,c1),(.8,c2),(1,c0)])}{gr("fr"+i,GOLD)}</defs>'
  for k in range(-1,5):
    x=k*150-20;o+=f'<path d="M{x} -10H{x+160}V34Q{x+80} 128 {x} 34z" fill="url(#v{i})" stroke="{c0}" stroke-width="2"/>'+''.join(f'<path d="M{x+6+j*18} -8Q{x+30+j*12} {40+18*(1-abs(j-4)/4):.0f} {x+80} {66+j%2*8}" fill="none" stroke="{c0}" stroke-opacity=".45" stroke-width="3"/>' for j in(0,1,2,6,7,8))+f'<path d="M{x} 34Q{x+80} 128 {x+160} 34" fill="none" stroke="url(#fr{i})" stroke-width="9"/>'
    for j in range(1,20):
      t=j/20;px=(1-t)**2*x+2*t*(1-t)*(x+80)+t*t*(x+160);py=(1-t)**2*34+2*t*(1-t)*128+t*t*34;o+=f'<path d="M{px:.1f} {py+3:.1f}v13" stroke="#e9b93f" stroke-width="3.600" stroke-linecap="round"/>'
  return o
def gyear(t,x,y,sz,i,f='play',w=0,ext='#4a1a06',extra=''):
  a=f'text-anchor="middle" font-family="{f}" font-weight="900" font-size="{sz}" style="font-feature-settings:\'lnum\' 1" {extra}'
  o=f'<defs>{gr("gy"+i,GOLD)}</defs>'+''.join(f'<text x="{x+k*.9:.1f}" y="{y+k*1.2:.1f}" {a} fill="{ext}" stroke="{ext}" stroke-width="9" stroke-linejoin="round">{t}</text>' for k in range(9,0,-2))
  return o+f'<text x="{x}" y="{y}" {a} fill="#fff1b5" stroke="#fff1b5" stroke-width="8" stroke-linejoin="round">{t}</text><text x="{x}" y="{y}" {a} fill="url(#gy{i})" stroke="#7a430a" stroke-width="1.500">{t}</text>'
def side(i,c0,c1,c2):
  o=''
  for s in(0,1):
    p='M-10 -10H138C126 180 104 330 58 420C76 500 84 580 90 670H-10z';g=f'<clipPath id="sd{i}{s}"><path d="{p}"/></clipPath><g clip-path="url(#sd{i}{s})">{cur(i+"s"+str(s),c0,c1,c2,5,-6,186)}<path d="M138 0C126 180 104 330 58 420" fill="none" stroke="#000" stroke-opacity=".35" stroke-width="22"/></g><path d="M138 -10C126 180 104 330 58 420C76 500 84 580 90 670" fill="none" stroke="#e9b93f" stroke-width="6"/><path d="M-10 404Q30 438 68 408L65 436Q30 464 -10 434z" fill="#e9b93f" stroke="#7a430a" stroke-width="3"/><path d="M58 430l-7 44h20l-4 -46z" fill="#f3c94f" stroke="#7a430a" stroke-width="3"/>'
    o+=g if not s else f'<g transform="translate(660 0) scale(-1 1)">{g}</g>'
  return o
def tb(s,i,c0,c1,c2,st0,st1,rib):
  z,t=tt(s,452,132,62,38)
  sv=f'<defs>{rg("st"+i,[(0,st1,1),(1,st0,1)],.5,.42,.66)}{gr("bm"+i,[(0,"#fff3c4"),(1,"#fff3c4")])}{rg("fl"+i,[(0,"#ffe9a8",.95),(1,"#ffe9a8",0)],.5,.5,.5)}{gr("wd"+i,[(0,"#8a4f22"),(1,"#4a250d")])}</defs><rect width="660" height="660" fill="url(#st{i})"/><path d="M120 -20L250 590H410L540 -20z" fill="#fff0b8" opacity=".09"/><path d="M200 -20L280 590H380L460 -20z" fill="#fff0b8" opacity=".08"/>'
  sv+=f'<rect y="584" width="660" height="80" fill="url(#wd{i})"/>'+''.join(f'<path d="M{330+(x-330)*.7:.0f} 584L{x} 660" stroke="#2e1406" stroke-width="2.500" opacity=".6"/>' for x in range(-60,760,58))+f'<ellipse cx="330" cy="612" rx="200" ry="30" fill="url(#fl{i})"/>'
  sv+=side(i,c0,c1,c2)+valance(i,c0,c1,c2)+gyear(s['year'],330,266,186,i,extra='letter-spacing="-3"')+mask(330,545,.68,i,rib)
  h=T(90,286,480,48,html.escape(s['artist']),f'font-weight:600;font-size:{min(38,int(440/pw(s["artist"].upper())))}px;text-transform:uppercase;letter-spacing:.05em;color:#ffdf8a;text-shadow:0 2px 0 rgba(0,0,0,.6)')
  h+=T(92,332,476,136,t,f'font-weight:700;font-size:{z}px;color:#fffaf0;text-shadow:0 3px 0 rgba(0,0,0,.55)')+T(470,612,166,32,f'№ {s["card"]}','font-weight:600;font-size:22px;color:#ffe7a8;text-shadow:0 2px 2px #000;justify-content:flex-end')
  return card(sv,h,st0)
def tf(s):
  i='q';sv=cur('q','#5c0710','#a8141f','#d8323a',11,-5,670)+f'<defs>{rg("vg",[(0,"#000",0),(1,"#000",.55)],.5,.5,.75)}</defs><rect width="660" height="660" fill="url(#vg)"/>'+valance(i,'#5c0710','#b01722','#dc3a40')
  sv+=f'<defs>{gr("fq",GOLD,1,1)}</defs><rect x="123" y="196" width="414" height="414" rx="14" fill="#3a0407" opacity=".5" transform="translate(6 9)"/><rect x="117" y="190" width="426" height="426" rx="16" fill="url(#fq)" stroke="#6b3a08" stroke-width="3"/><rect x="131" y="204" width="398" height="398" rx="6" fill="#fffdf6" stroke="#6b3a08" stroke-width="3"/>'
  sv+=gyear('ХОХМА',330,172,92,'h',f='play',extra='letter-spacing="4"')+mask(86,560,.5,'a')
  return card(sv,f'<div style="position:absolute;left:153px;top:226px;width:354px;height:354px">{QRB(s,354)}</div>'+T(100,620,460,32,'Театр комедии · угадай год','font-weight:600;font-size:25px;letter-spacing:.06em;color:#ffe7a8;text-shadow:0 2px 2px #000'),'#7a0d16')
# ================= 2. КОМЕДИЙНАЯ КИНОАФИША
I='#2b1a16'
def jump(t,xs,y,sz,cols,out='#fff6e2',sh=I,f='dela'):
  o='';R=[-9,6,-5,9,-7];U=[6,-14,10,-8,6]
  for layer in(0,1,2):
    for k,ch in enumerate(str(t)):
      a=f'transform="translate({xs[k]} {y+U[k]}) rotate({R[k]})" text-anchor="middle" font-family="{f}" font-size="{sz}"'
      o+=[f'<g transform="translate(7 9)"><text {a} fill="{sh}" stroke="{sh}" stroke-width="20" stroke-linejoin="round">{ch}</text></g>',f'<text {a} fill="{out}" stroke="{out}" stroke-width="18" stroke-linejoin="round">{ch}</text>',f'<text {a} fill="{cols[k%len(cols)]}">{ch}</text>'][layer]
  return o
def grain(i): return f'<filter id="gn{i}" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="4"/><feColorMatrix values="0 0 0 0 .2  0 0 0 0 .1  0 0 0 0 .05  0 0 0 .55 -.22"/></filter><rect width="660" height="660" filter="url(#gn{i})" opacity=".5"/>'
def plate(x,y,r,rot,c='#fff'): return f'<g transform="translate({x} {y}) rotate({rot})"><ellipse rx="{r}" ry="{r*.42:.1f}" fill="{c}" stroke="{I}" stroke-width="4"/><ellipse rx="{r*.6:.1f}" ry="{r*.23:.1f}" fill="none" stroke="#6aa6b8" stroke-width="3"/></g>'
def waiter():
  sk='#f3b98c'
  g=f'<path d="M-22 74L-86 150L-60 172L6 104z" fill="#30303c"/><path d="M8 100L52 190L82 176L40 70z" fill="#24242e"/><path d="M-86 150l-34 10q-10 20 12 26l48 -14z" fill="{I}"/><path d="M52 190l-4 30q12 16 28 4l6 -48z" fill="{I}"/>'
  g+=f'<path d="M-46 -34Q0 -52 46 -34L38 96Q0 112 -34 96z" fill="#30303c"/><path d="M-20 -42L2 74L24 -42z" fill="#fff8ea"/><path d="M-46 -34L-20 -42L0 40L-14 96L-34 96zM46 -34L24 -42L4 40L14 100L38 96z" fill="#3f3f4e"/><path d="M2 -28L-22 -42V-12zM2 -28L26 -42V-12z" fill="#d8392b"/><circle cx="2" cy="-28" r="6" fill="#a8251a"/>'
  g+=f'<path d="M-42 -26L-112 -76L-124 -52L-44 20z" fill="#30303c"/><path d="M44 -26L104 -104L126 -92L48 24z" fill="#30303c"/><path d="M-108 -78l-14 24 -14 -8 10 -24zM102 -108l24 14 10 -16 -20 -14z" fill="#fff8ea"/><path d="M-132 -64q-30 -4 -32 -22 14 6 18 0 -6 -14 4 -18 6 14 14 14 6 -4 12 2zM128 -112q22 -16 14 -36 -10 10 -16 6 0 -14 -12 -14 0 14 -8 18 -6 8 0 14z" fill="{sk}"/>'
  g+=f'<path d="M-12 -44V-64H16V-44Q2 -32 -12 -44z" fill="#dc9a6c"/><path d="M-40 -110Q-40 -158 2 -158T44 -110Q44 -58 2 -58T-40 -110z" fill="{sk}"/><path d="M-42 -112Q-54 -164 -10 -166Q14 -184 34 -164Q58 -154 46 -110Q38 -140 14 -142Q-24 -138 -42 -112z" fill="#4a2a1a"/><path d="M-6 -168q-8 -18 6 -26M10 -172q4 -14 16 -14" stroke="#4a2a1a" stroke-width="6" fill="none" stroke-linecap="round"/>'
  g+=f'<circle cx="-14" cy="-116" r="13" fill="#fff"/><circle cx="20" cy="-118" r="15" fill="#fff"/><circle cx="-11" cy="-117" r="4.500" fill="{I}"/><circle cx="18" cy="-119" r="4.500" fill="{I}"/><path d="M-30 -136L-8 -140M10 -142L36 -136" stroke="#4a2a1a" stroke-width="6" stroke-linecap="round"/><path d="M4 -114Q16 -100 4 -96" fill="none" stroke="#c97b4e" stroke-width="6" stroke-linecap="round"/><path d="M-20 -86Q-10 -96 3 -90Q16 -96 28 -86Q26 -62 4 -62T-20 -86z" fill="#5a1414"/><path d="M-8 -68q12 -8 22 0q-10 8 -22 0z" fill="#e0605a"/><path d="M-24 -90Q-8 -102 3 -92Q14 -102 30 -90Q16 -88 3 -89Q-10 -88 -24 -90z" fill="#4a2a1a"/>'
  return g
def banana(x,y,k): return f'<g transform="translate({x} {y}) scale({k})"><path d="M-6 -44L10 -46L14 -20C40 -14 62 4 70 30C46 22 30 14 16 8C18 24 12 34 0 40C-8 28 -8 18 -6 8C-26 12 -48 20 -66 36C-60 6 -36 -16 -8 -20z" fill="#ffd23f" stroke="{I}" stroke-width="5" stroke-linejoin="round"/><path d="M-6 -44L10 -46L11 -34L-6 -32z" fill="#7a4a1a"/><path d="M4 -18L6 26M-10 -8Q-36 0 -50 18M16 -8Q38 0 54 18" stroke="#c98f12" stroke-width="4" fill="none" stroke-linecap="round"/></g>'
def scene1(): # официант и банановая кожура
  o=f'<ellipse cx="330" cy="616" rx="230" ry="16" fill="{I}" opacity=".16"/>{banana(120,592,.86)}<path d="M176 580Q210 556 236 560M170 604Q206 592 232 596" stroke="#fff6e2" stroke-width="6" stroke-linecap="round" fill="none"/>'
  o+=f'<g transform="translate(396 508) rotate(66) scale(.84)">{waiter()}</g>'
  o+=plate(96,470,34,-24)+plate(170,424,26,18)+plate(60,540,24,40)+plate(604,436,28,24)
  # поднос с курицей
  o+=f'<g transform="translate(250 418) rotate(-16)"><ellipse rx="64" ry="15" fill="#c7d3da" stroke="{I}" stroke-width="4"/><path d="M-40 -6Q-46 -48 0 -50Q44 -48 44 -8Q2 6 -40 -6z" fill="#d98236" stroke="{I}" stroke-width="4"/><path d="M34 -20Q58 -44 68 -36L82 -50 88 -40 98 -40 90 -28 70 -26Q60 -12 40 -10z" fill="#e79a4e" stroke="{I}" stroke-width="4" stroke-linejoin="round"/><path d="M-24 -30Q-6 -44 14 -38" stroke="#f7c58a" stroke-width="6" fill="none" stroke-linecap="round"/></g>'
  o+=''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{I}" stroke-width="3"/>' for x,y,r,c in((140,506,9,'#d8392b'),(214,488,7,'#5a9a3c'),(556,470,8,'#d8392b'),(32,498,7,'#5a9a3c')))
  return o
def goat(x,y,k): return f'<g transform="translate({x} {y}) scale({k})" stroke="{I}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"><path d="M-56 0Q-66 -44 -20 -46H26Q46 -46 48 -10V0z" fill="#fff8ea"/><path d="M-56 -32l-16 -14 4 20z" fill="#fff8ea"/><path d="M22 -36Q34 -82 40 -92Q66 -108 84 -80L108 -62Q108 -48 92 -48L66 -52Q58 -30 48 -22z" fill="#fff8ea"/><path d="M50 -96Q42 -132 20 -134Q28 -114 38 -92zM66 -98Q66 -130 48 -142Q48 -118 54 -98z" fill="#c9a46a"/><path d="M42 -84l-22 6 14 12z" fill="#f2c9b4"/><circle cx="74" cy="-78" r="5" fill="{I}" stroke="none"/><path d="M92 -50q-2 22 -12 28 -2 -14 -2 -28z" fill="#e8dcc4"/><path d="M104 -56q22 -8 30 8 M118 -60q14 -14 22 -4" fill="none" stroke="#5a9a3c"/></g>'
def scene2(): # машина с горой вещей и козой
  c,d='#d8392b','#a8251a'
  o=f'<path d="M0 604H660" stroke="{I}" stroke-width="0"/><ellipse cx="350" cy="618" rx="220" ry="14" fill="{I}" opacity=".18"/>'
  o+=''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff6e2" opacity=".95"/>' for x,y,r in((86,600,26),(54,584,20),(118,588,20),(30,606,16),(70,560,12)))
  o+=f'<g transform="translate(150 446) rotate(-5)" stroke="{I}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round">'
  o+='<g stroke-width="5">'  # груз
  o+='<path d="M58 0V-34Q58 -48 72 -48H250Q264 -48 264 -34V0z" fill="#3f8f8a"/><path d="M58 -20Q46 -44 36 -20V0H72V-20zM264 -20Q276 -44 286 -20V0H250V-20z" fill="#2f726e"/><path d="M160 -46V-4" fill="none"/>'
  o+='<rect x="74" y="-128" width="66" height="80" rx="8" fill="#fff8ea" transform="rotate(-6 107 -60)"/><path d="M80 -98L138 -104M128 -118v10M128 -92v18" fill="none" stroke-width="4"/>'
  o+='<path d="M146 -60Q200 -86 262 -66L258 -48H148z" fill="#f2b632"/><path d="M146 -60q-10 -14 2 -20 58 -22 116 2 8 8 -2 16" fill="#f7cf6a"/>'
  o+='<path d="M272 -46V-104" fill="none"/><path d="M250 -104L262 -136H284L298 -104z" fill="#ff9d5c"/></g>'
  o+=f'<path d="M-6 82Q-14 48 30 42L66 2Q74 -6 88 -6H232Q246 -6 256 4L300 44Q352 50 354 82V104H-6z" fill="{c}"/><path d="M-6 84H354V104H-6z" fill="{d}"/><path d="M60 40L92 8H152V40zM166 8H228L264 40H166z" fill="#cfeef2"/><path d="M80 32l18 -18M184 32l20 -20" stroke="#fff" stroke-width="6"/><path d="M158 8V100M186 54h18M60 54h18" fill="none" stroke-width="4"/><circle cx="342" cy="66" r="11" fill="#fff3b8"/><rect x="-14" y="92" width="378" height="15" rx="7" fill="#e3e8ea"/></g>'
  for x,y in((226,582),(420,566)): o+=f'<circle cx="{x}" cy="{y}" r="35" fill="{I}"/><circle cx="{x}" cy="{y}" r="17" fill="#e3e8ea"/><circle cx="{x}" cy="{y}" r="6" fill="{I}"/>'
  # водитель и ноги из окна
  o+=f'<circle cx="356" cy="452" r="17" fill="#f3b98c" stroke="{I}" stroke-width="4"/><path d="M338 446q18 -22 38 -2l-2 -10q-18 -18 -36 2z" fill="#4a2a1a"/><path d="M348 460q8 8 18 0" stroke="{I}" stroke-width="4" fill="none" stroke-linecap="round"/>'
  o+=goat(318,356,.66)+f'<path d="M520 560l34 -8M530 584h40M512 536l28 -14" stroke="#fff6e2" stroke-width="7" stroke-linecap="round"/>'
  o+=f'<g transform="translate(96 520) rotate(-30)"><rect x="-28" y="-20" width="56" height="40" rx="6" fill="#8a5a34" stroke="{I}" stroke-width="5"/><path d="M-10 -20v-10h20v10" fill="none" stroke="{I}" stroke-width="5"/><path d="M-28 -2H28" stroke="{I}" stroke-width="3"/></g>'
  return o
def pb(s,i,bg,sun,cols,ground,sc,ty):
  z,t=tt(s,600,110,58,38)
  sv=f'<rect width="660" height="660" fill="{bg}"/>'+''.join(f'<path d="M330 520L{330+900*math.cos(a):.0f} {520+900*math.sin(a):.0f}L{330+900*math.cos(a+.105):.0f} {520+900*math.sin(a+.105):.0f}z" fill="{sun}" opacity=".5"/>' for a in[k*math.pi/15 for k in range(30)])+f'<path d="M0 598Q330 582 660 598V660H0z" fill="{ground}"/>'+sc
  sv+=jump(s['year'],[124,260,398,536],186,142,cols)+grain(i)
  h=T(24,8,612,44,html.escape(s['artist']),f'font-weight:700;font-size:{min(38,int(570/pw(s["artist"].upper())))}px;text-transform:uppercase;letter-spacing:.05em;color:{I}')
  h+=T(30,218,600,112,t,f'font-weight:700;font-size:{z}px;line-height:1.06;color:{I}')+T(480,626,160,28,f'№ {s["card"]}',f'font-weight:600;font-size:21px;color:#fff6e2;justify-content:flex-end')
  return card(sv,h,bg)
def pf(s):
  i='pq';sv=f'<rect width="660" height="660" fill="#f7c948"/>'+''.join(f'<path d="M330 380L{330+900*math.cos(a):.0f} {380+900*math.sin(a):.0f}L{330+900*math.cos(a+.105):.0f} {380+900*math.sin(a+.105):.0f}z" fill="#fbdc7c" opacity=".8"/>' for a in[k*math.pi/15 for k in range(30)])+f'<path d="M0 606Q330 590 660 606V660H0z" fill="#d8392b"/>'
  sv+=f'<rect x="121" y="150" width="418" height="418" rx="10" fill="{I}" transform="translate(8 9)"/><rect x="121" y="150" width="418" height="418" rx="10" fill="#fffdf4" stroke="{I}" stroke-width="6"/>'
  sv+=jump('ХОХМА',[104,220,334,446,560],112,92,['#d8392b','#2f8f8a','#d8392b','#2f8f8a','#d8392b'])+banana(68,588,.8)+plate(604,560,38,-14)+f'<g transform="translate(600 536) scale(.62)"><path d="M-40 -6Q-46 -48 0 -50Q44 -48 44 -8Q2 6 -40 -6z" fill="#d98236" stroke="{I}" stroke-width="6"/><path d="M34 -20Q58 -44 68 -36L82 -50 88 -40 98 -40 90 -28 70 -26Q60 -12 40 -10z" fill="#e79a4e" stroke="{I}" stroke-width="6" stroke-linejoin="round" transform="rotate(-50 40 -20)"/></g>'+grain(i)
  return card(sv,f'<div style="position:absolute;left:153px;top:182px;width:354px;height:354px">{QRB(s,354)}</div>'+T(120,612,420,40,'Смотрите во всех залах!','font-weight:700;font-size:30px;color:#fff6e2;letter-spacing:.03em'),'#f7c948')
# ================= 3. СТЕНДАП
def brick(i,a,b,c):
  o=f'<rect width="660" height="660" fill="{c}"/>'
  for r in range(18):
    for k in range(-1,9):
      x=k*84+(42 if r%2 else 0);v=(r*7+k*13)%5;o+=f'<rect x="{x+2}" y="{r*37+2}" width="80" height="33" rx="3" fill="{[a,b,a,b,a][v]}" opacity="{[1,1,.86,.92,.78][v]}"/><path d="M{x+4} {r*37+4}H{x+78}" stroke="#fff" stroke-opacity=".07" stroke-width="2.500"/>'
  return o+f'<defs>{rg("lt"+i,[(0,"#ffd9a0",.42),(.55,"#ffb070",.05),(1,"#000",.72)],.5,.36,.78)}</defs><rect width="660" height="660" fill="url(#lt{i})"/>'
def neon9(t,x,y,sz,c,i,f='dela',ls=0,sw=7):
  a=f'x="{x}" y="{y}" text-anchor="middle" font-family="{f}" font-size="{sz}" letter-spacing="{ls}" fill="none" stroke-linejoin="round" stroke-linecap="round"'
  return f'<filter id="nb{i}" x="-20%" y="-40%" width="140%" height="180%"><feGaussianBlur stdDeviation="16"/></filter><filter id="nc{i}" x="-20%" y="-40%" width="140%" height="180%"><feGaussianBlur stdDeviation="5"/></filter><text {a} stroke="{c}" stroke-width="24" opacity=".55" filter="url(#nb{i})">{t}</text><g transform="translate(5 8)"><text {a} stroke="#000" stroke-width="{sw+1}" opacity=".5">{t}</text></g><text {a} stroke="{c}" stroke-width="{sw+7}" opacity=".9" filter="url(#nc{i})">{t}</text><text {a} stroke="{c}" stroke-width="{sw}">{t}</text><text {a} stroke="#fff" stroke-width="{sw*.42:.1f}" opacity=".95">{t}</text>'
def mic(x,y,k,i):
  o=f'<g transform="translate({x} {y}) scale({k})"><defs>{gr("ch"+i,[(0,"#6d757d"),(.18,"#f7fafc"),(.38,"#aab3bb"),(.55,"#eef2f5"),(.8,"#7d868e"),(1,"#4a5158")],1,0)}<clipPath id="mc{i}"><path d="M-58 -120Q-58 -190 0 -190T58 -120V-30Q58 10 0 10T-58 -30z"/></clipPath></defs>'
  o+=f'<path d="M-7 60H7V420H-7z" fill="url(#ch{i})"/><path d="M-20 6H20L14 62H-14z" fill="url(#ch{i})" stroke="#23272b" stroke-width="3"/><path d="M-76 -96Q-88 40 0 40T76 -96" fill="none" stroke="#23272b" stroke-width="15" stroke-linecap="round"/><path d="M-76 -96Q-88 40 0 40T76 -96" fill="none" stroke="url(#ch{i})" stroke-width="9" stroke-linecap="round"/>'
  o+=f'<path d="M-58 -120Q-58 -190 0 -190T58 -120V-30Q58 10 0 10T-58 -30z" fill="#1c2024"/><g clip-path="url(#mc{i})">'+''.join(f'<rect x="{-54+j*18}" y="-190" width="11" height="205" rx="5" fill="url(#ch{i})"/>' for j in range(6))+f'<rect x="-60" y="-104" width="120" height="30" fill="url(#ch{i})" stroke="#23272b" stroke-width="3"/><rect x="-60" y="-26" width="120" height="13" fill="url(#ch{i})" stroke="#23272b" stroke-width="3"/><path d="M-46 -200Q-54 -100 -46 20" stroke="#fff" stroke-width="12" opacity=".4" fill="none"/></g><path d="M-58 -120Q-58 -190 0 -190T58 -120V-30Q58 10 0 10T-58 -30z" fill="none" stroke="url(#ch{i})" stroke-width="8"/><circle cy="-89" r="9" fill="#e3202c" stroke="#5a0a10" stroke-width="3"/></g>'
  return o
def box(x,y,w,h,i,rows): # световой короб со съёмными буквами
  o=f'<defs>{gr("bx"+i,[(0,"#fffef6"),(.5,"#fff6d8"),(1,"#ffe9b0")])}</defs><filter id="bg{i}" x="-20%" y="-40%" width="140%" height="180%"><feGaussianBlur stdDeviation="18"/></filter><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#ffe2a0" opacity=".5" filter="url(#bg{i})"/><rect x="{x-9}" y="{y-9}" width="{w+18}" height="{h+18}" rx="10" fill="#15171a"/><rect x="{x-9}" y="{y-9}" width="{w+18}" height="6" rx="3" fill="#4a5056"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="url(#bx{i})"/>'
  return o+''.join(f'<path d="M{x} {y+h*k/rows:.0f}H{x+w}" stroke="#b9a878" stroke-width="2.500"/>' for k in range(1,rows))
def sb(s,i,a,b,c,ne):
  z,t=tt(s,430,150,64,38);n=t.count('<br>')+1
  sv=brick(i,a,b,c)+neon9(s['year'],330,214,176,ne,i)+box(40,330,470,184,i,1)+f'<rect y="606" width="660" height="60" fill="#17110f"/><path d="M0 606H660" stroke="#5a3a28" stroke-width="6"/><defs>{rg("sp"+i,[(0,"#ffe9b0",.75),(1,"#ffe9b0",0)],.5,.5,.5)}</defs><ellipse cx="560" cy="626" rx="130" ry="26" fill="url(#sp{i})"/>'+mic(572,470,.86,i)
  sv+=f'<path d="M96 340V322M454 340V322" stroke="#15171a" stroke-width="5"/>'
  h=T(24,250,612,58,html.escape(s['artist']),f'font-weight:700;font-size:{min(46,int(570/pw(s["artist"].upper())))}px;text-transform:uppercase;letter-spacing:.05em;color:#fff6e2;text-shadow:0 3px 3px rgba(0,0,0,.85)')
  h+=T(50,336,450,172,t,f'font-weight:700;font-size:{z}px;color:#17191c')+T(30,546,440,50,f'№ {s["card"]} · аплодисменты!',f'font-weight:600;font-size:26px;color:#ffd98a;justify-content:flex-start;text-shadow:0 2px 2px #000')
  return card(sv,h,c)
def sf(s):
  i='sq';sv=brick(i,'#8f3b2a','#7d3021','#3a1610')+neon9('ХОХМА',330,112,92,'#ff3b5c',i,ls=4,sw=6)+box(131,154,398,398,i,1)+f'<rect y="606" width="660" height="60" fill="#17110f"/><path d="M0 606H660" stroke="#5a3a28" stroke-width="6"/>'+mic(596,500,.7,i)
  return card(sv,f'<div style="position:absolute;left:153px;top:176px;width:354px;height:354px">{QRB(s,354)}</div>'+T(30,562,500,40,'Микрофон включён. Какой год?','font-weight:600;font-size:29px;color:#ffd98a;text-shadow:0 2px 2px #000;justify-content:flex-start'),'#3a1610')
async def go3():
  f=lambda t:next(s for s in S9 if s['title'].startswith(t))
  A,B=f('Всё хорошо'),f('Я на тебе')
  V=[('1. Комедийная киноафиша',[pf(A),pb(A,'p1','#8cc7bd','#a9d8cf',['#d8392b','#f2b632'],'#5e9a90',scene1(),118),pb(B,'p2','#f5b85a','#f9cd82',['#2f8f8a','#d8392b'],'#c9823a',f'<g transform="translate(74 136) scale(.77)">{scene2()}</g>',76)]),
     ('2. Театр комедии',[tf(A),tb(A,'t1','#5c0710','#a8141f','#d8323a','#1d0507','#7c2118','#d8323a'),tb(B,'t2','#0b2a4a','#17548c','#3a8acb','#050d1c','#1d4a70','#3a8acb')]),
     ('3. Стендап',[sf(A),sb(A,'s1','#8f3b2a','#7d3021','#3a1610','#ffb52e'),sb(B,'s2','#3f4a6b','#36405e','#161b2c','#ff4fa0')])]
  H=''.join(f'<h2>{n}</h2><div class="r">'+''.join(f'<div class="w">{c}</div>' for c in cs)+'</div>' for n,cs in V)
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=await b.new_page(viewport={'width':806,'height':600},device_scale_factor=2)
    await pg.set_content(f'<meta charset=utf-8><style>{FN+JF+CSS+JCSS}body{{background:#ebe7df;margin:0;padding:5mm 4mm}}h2{{font:700 24px Oswald;margin:0 0 2.5mm 1mm;color:#2a2622}}.r{{display:grid;grid-template-columns:repeat(3,66mm);gap:4mm;margin-bottom:6mm}}.w{{position:relative;width:66mm;height:66mm;border-radius:4mm;overflow:hidden;box-shadow:0 1mm 3mm rgba(0,0,0,.25)}}</style>{H}')
    await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(700);print(await pg.evaluate(CHKJ));await pg.screenshot(path='/tmp/v3.png',full_page=True);await b.close()
if __name__=='__main__': asyncio.run(go3())
