# PDF колоды 10 «Мировые хиты»: карты 66 мм в премиальном стиле. Лицо — QR-код на золотом глобусе, оборот — год
# «золотой фольгой» и город своего десятилетия (11 городов, у каждого свой тёмный тон). Все рисунки свои.
# Сначала светлые чёрно-белые листы, потом цветные. Фон каждого города готовится картинкой один раз,
# буквы остаются векторными. Шрифты Playfair Display и Oswald — свободные (OFL), лежат в _tools/fonts.
# Запуск: python3 _tools/cardsworld.py          →  print/hitstar-rus-koloda-10.pdf
#         python3 _tools/cardsworld.py cassette →  assets/cassette/world-*.webp (этикетки кассеты)
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cards80 import *
import html,re,random,io,math
from PIL import ImageFont,Image
from fontTools.ttLib import TTFont
from cardsjoke import JF,JCSS,DP,card9,pw,mix
S10=sorted(json.load(open(ROOT+'/data/songs-10.json'))['songs'],key=lambda s:s['card'])
_b=io.BytesIO();_t=TTFont(ROOT+'/_tools/fonts/playfair-latin.woff2');_t.flavor=None;_t.save(_b);_b.seek(0);PF=ImageFont.truetype(_b,200)
def T(t,x,y,z,f='Oswald',c='#fff',w=700,ex='',mw=0,ls=0):
  if mw: z=min(z,(mw-ls*len(t))/(pw(t)*(1 if w>=700 else .93)+.001))
  return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{f}" font-weight="{w}" font-size="{z:.1f}" letter-spacing="{ls}" fill="{c}" {ex}>{html.escape(t)}</text>'
CI=[('ПАРИЖ',['#c8412f','#f0874a','#fbd48a'],'#3b1630','#fff0cc','#b03524'),
('НЬЮ-ЙОРК',['#0e2b3f','#1f6a74','#f2b45c'],'#081c28','#f7e6bd','#a33a1c'),
('РИО-ДЕ-ЖАНЕЙРО',['#f7b733','#fbd98a','#bfe3c0'],'#0f4a3c','#fff6d8','#0f6b4f'),
('РИМ',['#3f8fb8','#9fd0cf','#fbe7b4'],'#6b2f1a','#fff3da','#b8492a'),
('ЛОНДОН',['#27365e','#6b7fae','#f0c9b4'],'#161d38','#f3eee4','#b3202c'),
('САН-ФРАНЦИСКО',['#7a2a52','#e2703a','#ffd27a'],'#5a1616','#ffeed2','#b83a1a'),
('МАЙАМИ',['#2a1065','#c22d8f','#ff9a5c'],'#160a38','#ffe9f2','#8a1a84'),
('БЕРЛИН',['#1c1f2e','#4a5a86','#f3a65a'],'#11131d','#eef0f4','#c0392b'),
('СИДНЕЙ',['#0b5fa8','#38a9dc','#d9f3f7'],'#0a2f57','#f2fbff','#0a62a8'),
('СЕУЛ',['#08143a','#2737a8','#19c3d6'],'#060d2b','#e9fbff','#c51f78'),
('ДУБАЙ',['#2b1f5c','#b0568e','#ffc98a'],'#1d1440','#fff1e4','#8a2f76')]
era=lambda y:max(0,min(10,(y-1920)//10))
g=lambda s,x,y,k,m=1:f'<g transform="translate({x} {y}) scale({k*m} {k})">{s}</g>'
def eiffel(c,l): return f'<g transform="scale(.52) translate(-235 -640)"><path fill="{c}" fill-rule="evenodd" d="M165 640Q204 560 213 470L224 360L231 236V214H239V236L246 360L257 470Q266 560 305 640H268Q256 584 235 584T202 640z"/><g fill="{c}"><rect x="196" y="528" width="78" height="14"/><rect x="209" y="444" width="52" height="12"/><rect x="225" y="236" width="20" height="10"/><path d="M233 216L235 176L237 216z"/></g><g stroke="{l}" stroke-width="3.200" fill="none">'+''.join(f'<path d="M{216-j*2.4:.0f} {462+j*22}L{254+j*2.6:.0f} {484+j*22}M{254+j*2.4:.0f} {462+j*22}L{216-j*2.6:.0f} {484+j*22}"/>' for j in range(3))+''.join(f'<path d="M{227-j*1.2:.0f} {300+j*24}L{243+j*1.4:.0f} {322+j*24}M{243+j*1.2:.0f} {300+j*24}L{227-j*1.4:.0f} {322+j*24}"/>' for j in range(6))+'</g></g>'
def chrysler(c,l):
  return f'<g transform="scale(.86) translate(-330 -452)"><path d="M262 700V470H276V400H292V350H306V322Q306 290 330 262Q354 290 354 322V350H368V400H384V470H398V700z" fill="{c}"/><path d="M326 266L330 180L334 266z" fill="{c}"/>'+''.join(f'<path d="M{330-r} {330+k*7}A{r} {r} 0 0 1 {330+r} {330+k*7}" fill="none" stroke="{l}" stroke-width="3.500"/>' for k,r in enumerate((8,14,20)))+''.join(f'<rect x="{282+q*17}" y="410" width="6" height="250" fill="{l}" opacity=".75"/>' for q in range(6))+'</g>'
def colos(c,l):
  o=f'<path d="M-150 30V-124Q-146 -132 -60 -142L-46 -128L-26 -142L-8 -126L14 -140L30 -112L52 -118L64 -92L96 -90L150 -72V30z" fill="{c}"/>'
  for r,(y,h,n,x0,x1) in enumerate(((-34,30,11,-140,140),(-76,30,11,-140,140),(-116,28,6,-140,10))):
    for q in range(n):
      x=x0+(x1-x0)*(q+.5)/n;o+=f'<path d="M{x-8:.0f} {y+h}V{y+9}A8 8 0 0 1 {x+8:.0f} {y+9}V{y+h}z" fill="{l}"/>'
  o+=''.join(f'<path d="M-150 {y}H{x}" stroke="{l}" stroke-width="3" opacity=".6"/>' for y,x in((-41,150),(-83,150)))
  return o
def pine(c): return f'<path d="M-4 0L-3 -110H4L6 0z" fill="{c}"/><path d="M-52 -106Q-46 -146 0 -148T54 -106Q30 -96 0 -100T-52 -106z" fill="{c}"/>'
def bigben(c,l): return f'<path d="M-24 200V-150H24V200z" fill="{c}"/><path d="M-29 -192H29V-144H-29z" fill="{c}"/><path d="M-26 -192L-14 -214H14L26 -192zM-10 -214L0 -252L10 -214z" fill="{c}"/><circle cy="-168" r="19" fill="{l}"/><path d="M0 -168V-182M0 -168L9 -162" stroke="{c}" stroke-width="3.500" stroke-linecap="round"/>'+''.join(f'<rect x="{x}" y="-134" width="4" height="330" fill="{l}" opacity=".45"/>' for x in(-15,-6,3,12))+f'<path d="M24 200V-64H52V-78L60 -92L68 -78V-64H100V-78L108 -92L116 -78V-64H150V200z" fill="{c}"/>'+''.join(f'<rect x="{x}" y="-50" width="8" height="24" rx="4" fill="{l}" opacity=".55"/>' for x in range(34,146,17))
def gate(c,l,W=330):
  t=lambda x:f'<g transform="translate({x} 0)"><path d="M-17 60V-196H-7V60zM7 60V-196H17V60z" fill="{c}"/>'+''.join(f'<rect x="-17" y="{y}" width="34" height="11" fill="{c}"/>' for y in(-196,-150,-104,-60))+'</g>'
  o=f'<path d="M{-W-60} -30H{W+60}V-16H{-W-60}z" fill="{c}"/>'
  for x0,x1,a,b in((-120,120,-190,-38),):
    o+=f'<path d="M{-120} -190Q0 98 120 -190" fill="none" stroke="{c}" stroke-width="7"/>'
    for k in range(1,16):
      u=k/16;x=-120+240*u;y=(1-u)**2*-190+2*u*(1-u)*98+u*u*-190
      if y<-32: o+=f'<path d="M{x:.0f} {y:.0f}V-28" stroke="{c}" stroke-width="2.500"/>'
  for s in(-1,1):
    o+=f'<path d="M{s*120} -190Q{s*200} -60 {s*(W+60)} -24" fill="none" stroke="{c}" stroke-width="7"/>'
    for k in range(1,14):
      u=k/14;x=s*((1-u)**2*120+2*u*(1-u)*200+u*u*(W+60));y=(1-u)**2*-190+2*u*(1-u)*-60+u*u*-24
      o+=f'<path d="M{x:.0f} {y:.0f}V-28" stroke="{c}" stroke-width="2.500"/>'
  return o+t(-120)+t(120)
def palm(c):
  s=f'<g fill="{c}"><path d="M-9 0Q14 -150 58 -262L70 -256Q34 -140 14 0z"/>'
  for a in(-160,-128,-88,-46,-12,20): s+=f'<path transform="translate(64 -260) rotate({a})" d="M0 0Q56 -34 128 6Q100 2 92 14Q74 0 66 14Q50 -2 40 12Q24 -2 0 0z"/>'
  return s+'</g>'
def berlin(c,l):
  o=f'<g transform="translate(112 0)"><path d="M-7 200L-4 -150H4L7 200z" fill="{c}"/><circle cy="-158" r="19" fill="{c}"/><path d="M-19 -160H19" stroke="{l}" stroke-width="4"/><path d="M-3 -176L0 -240L3 -176z" fill="{c}"/><path d="M-1.500 -204H1.500V-222H-1.500z" fill="#e0402f"/></g>'
  o+=f'<path d="M-128 200V-96H72V200z" fill="none"/><rect x="-132" y="-104" width="208" height="16" fill="{c}"/><rect x="-124" y="-126" width="192" height="22" fill="{c}"/><rect x="-72" y="-142" width="88" height="16" fill="{c}"/>'
  o+=''.join(f'<rect x="{x}" y="-90" width="15" height="300" fill="{c}"/>' for x in(-126,-90,-54,-17,20,55))
  o+=f'<g fill="{c}" transform="translate(-28 -142)"><path d="M-34 0Q-36 -16 -26 -18L-22 -26L-16 -18L-10 -17L-8 -27L-2 -18L4 -17L7 -27L13 -18Q20 -14 18 0z"/><path d="M14 0V-18Q24 -34 26 -18V0zM22 -20V-44" stroke="{c}" stroke-width="3"/></g>'
  return o
def sydney(c,l,sh):
  o=f'<path d="M-250 -18Q-120 -196 60 -18" fill="none" stroke="{sh}" stroke-width="9"/><path d="M-250 -18Q-120 -160 60 -18" fill="none" stroke="{sh}" stroke-width="5"/><path d="M-270 -36H80" stroke="{sh}" stroke-width="7"/>'+''.join(f'<path d="M{x} -36V{-18-178*(1-((x+95)/155)**2)*.5-0:.0f}" stroke="{sh}" stroke-width="3"/>' for x in range(-225,45,18))
  for x,w,h in((-118,72,86),(-66,92,128),(6,104,158),(74,70,92),(126,58,66)):
    o+=f'<path d="M{x} -14Q{x+w*.1:.0f} {-h*.8:.0f} {x+w*.95:.0f} {-h}Q{x+w*.72:.0f} {-h*.5:.0f} {x+w*.86:.0f} -14z" fill="{l}" stroke="{c}" stroke-width="4" stroke-linejoin="round"/><path d="M{x+w*.95:.0f} {-h}Q{x+w*.72:.0f} {-h*.5:.0f} {x+w*.86:.0f} -14H{x+w*.5:.0f}Q{x+w*.5:.0f} {-h*.6:.0f} {x+w*.95:.0f} {-h}z" fill="{c}" opacity=".22"/>'
  return o+f'<path d="M-136 -16H204L214 30H-146z" fill="{c}"/>'
def ntower(c,l): return f'<path d="M-12 60L-6 -120H6L12 60z" fill="{c}"/><path d="M-38 -118H38L28 -152H-28z" fill="{c}"/><rect x="-24" y="-164" width="48" height="12" fill="{c}"/><path d="M-5 -164L0 -250L5 -164z" fill="{c}"/><rect x="-32" y="-142" width="64" height="8" fill="{l}"/><circle cy="-250" r="5" fill="{l}"/>'
def burj(c,l):
  o=f'<path d="M-46 200V-34H-36V-74H-28V-112H-20V-150H-13V-184H-7V-214H-3L0 -256L3 -214H7V-196H13V-166H20V-130H28V-92H36V-54H46V200z" fill="{c}"/>'+''.join(f'<path d="M{x} {y}V190" stroke="{l}" stroke-width="2.500" opacity=".6"/>' for x,y in((-30,-60),(-20,-100),(-9,-170),(0,-200),(9,-170),(20,-110),(30,-66)))
  return o+f'<g transform="translate(-128 0)"><path d="M0 40V-138Q58 -90 64 40z" fill="{c}"/><path d="M0 40V-160" stroke="{c}" stroke-width="6"/><path d="M8 -112Q46 -72 52 30" fill="none" stroke="{l}" stroke-width="3" opacity=".7"/></g>'
TN=[('#6d1628','#2a060f'),('#12444f','#041a20'),('#12573f','#04211a'),('#7a3a22','#2d1109'),('#243a78','#0a1230'),('#6f3a12','#28120a'),('#64155c','#230520'),('#343a48','#0e1016'),('#0d4f8f','#04203f'),('#35259a','#100a3a'),('#155a63','#06211f')]
IV='#fbf3df'
pf=lambda t:PF.getlength(t)/200
AU=lambda i:f'<linearGradient id="au{i}" gradientUnits="userSpaceOnUse" x1="-210" y1="-260" x2="190" y2="90">'+''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in((0,'#f9e7ae'),(.18,'#c8963c'),(.34,'#fff3c6'),(.5,'#b57f2b'),(.66,'#f6dc92'),(.82,'#a8701f'),(1,'#f3d587')))+'</linearGradient>'
FO=lambda i,x1,y1,x2,y2,n='fo':f'<linearGradient id="{n}{i}" gradientUnits="userSpaceOnUse" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">'+''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in((0,'#fff1c2'),(.14,'#d9a84a'),(.3,'#fff6d6'),(.45,'#c08a33'),(.58,'#f9e2a0'),(.74,'#b27b29'),(.88,'#fbe9b4'),(1,'#c99542')))+'</linearGradient>'
def tex(i,W,H): return f'<filter id="tx{i}" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="4"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .55 -.2"/></filter><pattern id="ln{i}" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0H6" stroke="#fff" stroke-opacity=".045" stroke-width="1.200"/></pattern>'
def ground(i,e,W,H,cy=.36):
  a,b=TN[e] if isinstance(e,int) else e
  return f'<defs><radialGradient id="bg{i}" cx=".5" cy="{cy}" r=".78"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></radialGradient>{tex(i,W,H)}{AU(i)}</defs><rect width="{W}" height="{H}" fill="url(#bg{i})"/><rect width="{W}" height="{H}" fill="url(#ln{i})"/><rect width="{W}" height="{H}" filter="url(#tx{i})" opacity=".10"/>'
def grays(cx,cy,r0,r1,i,n=72,op=.34,a0=180,a1=360): # тонкие гравированные лучи
  o=''
  for k in range(n+1):
    a=math.radians(a0+(a1-a0)*k/n);q=r1*(1 if k%2==0 else .82)
    o+=f'M{cx+r0*math.cos(a):.1f} {cy+r0*math.sin(a):.1f}L{cx+q*math.cos(a):.1f} {cy+q*math.sin(a):.1f}'
  return f'<path d="{o}" stroke="#e9c777" stroke-width="1.300" opacity="{op}" fill="none"/>'
def gsun(x,y,r,i): # солнце-гравюра: кольцо и штриховка
  o=''
  for k in range(-8,9):
    yy=k*r/9;w=math.sqrt(max(0,(r*.9)**2-yy*yy));o+=f'M{x-w:.1f} {y+yy:.1f}H{x+w:.1f}'
  return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f3d587" fill-opacity=".16" stroke="#f3d587" stroke-width="2.600"/><path d="{o}" stroke="#f3d587" stroke-width="1.500" opacity=".75"/>'
def sky(W,base,e,seed,lo,hi,w,op,win=False,skip=None): # тёмные дома с золотой кромкой
  a,b=TN[e];c=mix(a,b,.55);r=random.Random(seed);o='';x=-14
  while x<W+10:
    ww=r.randint(int(w*.7),int(w*1.3));h=r.randint(lo,hi)
    if skip and skip[0]<x+ww/2<skip[1]: h=int(lo*.6)
    o+=f'<path d="M{x} {base+200}V{base-h}H{x+ww}V{base+200}" fill="{c}" stroke="#e2bd6b" stroke-width="1.500" stroke-opacity="{op}"/>'
    if win: o+=''.join(f'<rect x="{x+7+q*10}" y="{base-h+9+v*13}" width="4" height="6" fill="#ffe3a0" opacity="{r.choice([.12,.3,.85])}"/>' for q in range(int((ww-8)//10)) for v in range(h//13))
    x+=ww
  return o
def psc(e,i,W,H,base,cx,k,card=True,bw=False):
  a,b=TN[e];d=b;A=f'url(#au{i})';L='#fff3cf'
  o=grays(cx,base,60*k,(520 if card else 760),i,84 if card else 100)
  S=lambda x,y,r:gsun(x if card else 948,y if card else 84,r if card else 40,i)
  sh=lambda s:f'<g filter="url(#ds{i})">{s}</g>'
  o=f'<defs><filter id="ds{i}" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="3" stdDeviation="3" flood-color="#000" flood-opacity=".55"/></filter></defs>'+o
  sea=lambda y,op=.5:f'<rect y="{y}" width="{W}" height="{H}" fill="{b}"/>'+''.join(f'<path d="M{(q*37)%60-30} {y+4+q*7}'+'q15 -5 30 0t30 0'*(W//60+2)+f'" stroke="#e2bd6b" stroke-width="1.400" fill="none" opacity="{op}"/>' for q in range(5))
  if e==0: o+=S(cx+140,base-120,48)+sky(W,base,e,5,24,64,58,.55)+sh(g(eiffel(A,d),cx-(70 if card else 0),base,k*(.93 if card else 1)))
  if e==0 and card: o+=sh(g(f'<path d="M-26 40L-18 -70H18L26 40z" fill="{A}"/><path d="M-22 -70Q0 -104 22 -70z" fill="{A}"/><g stroke="#f3d587" stroke-width="5">'+''.join(f'<path d="M0 -84L{56*math.cos(math.radians(q)):.0f} {-84+56*math.sin(math.radians(q)):.0f}"/>' for q in(25,115,205,295))+'</g>',cx+140,base,.95))
  if e==1: o+=sky(W,base,e,4,70,140,56,.35)+sky(W,base,e,8,34,96,60,.7,True,(cx-70*k,cx+70*k))+sh(g(chrysler(A,d),cx,base,k*(.88 if card else 1)))
  if e==2: o+=S(cx+160,base-150,40)+sea(base-30)+g(f'<path d="M-200 200V0Q-150 -40 -120 -52Q-70 -70 -46 -128Q-22 -164 6 -150Q30 -136 52 -84Q80 -40 130 -30T210 0V200z" fill="{mix(a,b,.5)}" stroke="#f0d081" stroke-width="3"/>'+''.join(f'<path d="M{-14+q*9} {-146+q*7}Q{20+q*17} {-60+q*4} {60+q*24} 10" stroke="#e2bd6b" stroke-width="1.400" fill="none" opacity=".55"/>' for q in range(6)),cx+(20 if card else 0),base,k)+sh(g(f'<g transform="translate(-14 -150) scale(1.12)"><path d="M-7 4L-5 -40H-46V-49H-5Q-7 -62 0 -64Q7 -62 5 -49H46V-40H5L7 4z" fill="{A}"/><rect x="-12" y="2" width="24" height="9" fill="{A}"/></g>',cx+(20 if card else 0),base,k))+(sh(g(palm(A),44,base+40,.62)+g(palm(A),618,base+40,.56,-1)) if card else '')
  if e==3: o+=S(cx-150,base-150,34)+(sh(g(pine(A),92,base,1.1)+g(pine(A),584,base,1.25)) if card else '')+sh(g(colos(A,d),cx+(0 if card else 5),base+6,k*(1 if card else .52)))
  if e==4: o+=S(cx-170,base-140,42)+sky(W,base,e,3,34,78,58,.6)+sh(g(bigben(A,d),cx-(0 if card else 30),base,k*(.84 if card else 1)))
  if e==5: o+=gsun(cx if card else 948,base-86*k if card else 84,(62 if card else 40),i)+sea(base-24)+sh(g(gate(A,d),cx if card else cx+118,base+8,k*(1.05 if card else .82)))
  if e==6: o+=gsun(cx if card else 890,base-96*k,104*k*(1 if card else .8),i)+sea(base-22)+sh((g(palm(A),cx-250,base+40,.8)+g(palm(A),cx+268,base+44,.72,-1)) if card else g(palm(A),1000,base+44,1.22,-1))
  if e==7: o+=S(cx-200,base-130,42)+sky(W,base,e,9,24,64,64,.6,True)+sh(g(berlin(A,d),cx+(0 if card else 8),base,k*(1 if card else .6)))
  if e==8: o+=S(cx-190,base-168,36)+sea(base-26)+sh(g(sydney('#000' if bw else d,'#fff' if bw else A,'#d9b05c'),cx-(20 if card else 22),base-10,k*(1.05 if card else .5)))
  if e==9: o+=sky(W,base,e,12,46,120,46,.7,True,(cx-46*k,cx+46*k))+sh(g(ntower(A,d),cx,base-10*k,k*(.8 if card else .92)))
  if e==10: o+=S(cx-190,base-150,40)+sky(W,base,e,21,30,84,50,.6,True,(cx-150*k,cx+60*k))+sh(g(burj(A,d),cx+(20 if card else 10),base,k*(.82 if card else 1)))
  return o
def foil(t,x,y,z,i,f='play',w=900,ls=0,dk='#1a0d04',ex='',n='fo',sw=.05): # объёмная золотая надпись
  a=f'x="{x}" text-anchor="middle" font-family="{f}" font-weight="{w}" font-size="{z}" letter-spacing="{ls}" style="font-feature-settings:\'lnum\';paint-order:stroke" {ex}'
  return f'<text y="{y+z*.035:.1f}" {a} fill="{dk}" stroke="{dk}" stroke-width="{z*sw:.1f}" opacity=".75">{t}</text><text y="{y}" {a} fill="url(#{n}{i})" stroke="#fff3c6" stroke-width=".8">{t}</text>'
def frame(i,W=660,H=660,m=22):
  s=26;q=lambda m:f'M{m+s} {m}H{W-m-s}V{m+s/2}H{W-m-s/2}V{m+s}H{W-m}V{H-m-s}H{W-m-s/2}V{H-m-s/2}H{W-m-s}V{H-m}H{m+s}V{H-m-s/2}H{m+s/2}V{H-m-s}H{m}V{m+s}H{m+s/2}V{m+s/2}H{m+s}z'
  return f'<path d="{q(m)}" fill="none" stroke="url(#fr{i})" stroke-width="4"/><path d="{q(m+9)}" fill="none" stroke="url(#fr{i})" stroke-width="1.500"/>'
def ptitle(t,cx,cy,w,h,a=78,b=38):
  T0='«'+t+'»';W=T0.split(' ')
  def lay(z):
    best=None
    for n in(1,2):
      if n==1: c=[[T0]]
      else: c=[[' '.join(W[:k]),' '.join(W[k:])] for k in range(1,len(W))]
      for L in c:
        m=max(pf(l) for l in L)*z
        if m<=w and n*z*1.06<=h and (best is None or n<len(best) or (n==len(best) and m<max(pf(l) for l in best)*z)): best=L
      if best: return best
  for z in range(a,b-1,-1):
    L=lay(z)
    if L: break
  else: raise SystemExit('не влезло '+t)
  n=len(L);return ''.join(f'<text x="{cx}" y="{cy+(k-(n-1)/2)*z*1.06+z*.33:.1f}" text-anchor="middle" font-family="play" font-weight="900" font-size="{z}" fill="{IV}" style="font-feature-settings:\'lnum\'">{html.escape(l)}</text>' for k,l in enumerate(L))
def gglobe(cx,cy,r,i,op=1):
  o=f'<g opacity="{op}"><circle cx="{cx}" cy="{cy}" r="{r}" fill="#000" fill-opacity=".22" stroke="url(#fr{i})" stroke-width="4"/><circle cx="{cx}" cy="{cy}" r="{r+9}" fill="none" stroke="url(#fr{i})" stroke-width="1.400"/>'
  o+=''.join(f'<ellipse cx="{cx}" cy="{cy}" rx="{r*q:.0f}" ry="{r}" fill="none" stroke="#e2bd6b" stroke-width="1.500" opacity=".6"/>' for q in(.2,.42,.62,.8,.93))+f'<path d="M{cx} {cy-r}V{cy+r}" stroke="#e2bd6b" stroke-width="1.500" opacity=".6"/>'
  o+=''.join(f'<path d="M{cx-r*math.sqrt(1-q*q):.0f} {cy+q*r:.0f}H{cx+r*math.sqrt(1-q*q):.0f}" stroke="#e2bd6b" stroke-width="1.500" opacity=".6"/>' for q in(-.86,-.64,-.38,-.13,.13,.38,.64,.86))
  o+=f'<clipPath id="gk{i}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath><g clip-path="url(#gk{i})"><g transform="translate({cx-r} {cy-r}) scale({r/100})" fill="url(#fg{i})"><path d="M20 34Q34 14 60 16Q78 20 74 34Q62 38 60 52Q50 62 42 58Q30 56 20 34zM58 74Q74 66 86 80Q92 96 80 114Q74 136 66 150Q58 140 60 118Q50 92 58 74zM106 26Q128 14 156 24Q184 36 196 60Q184 74 170 70Q160 84 148 76Q140 64 126 62Q112 60 104 48Q100 36 106 26zM104 74Q124 66 142 80Q152 90 142 104Q138 126 126 140Q116 128 116 110Q98 100 104 74zM166 118Q182 110 192 122Q188 138 172 136Q162 130 166 118z"/></g></g></g>'
  return o
NAVY=('#1b2b52','#070c1c')
def plabel(e=None):
  i=f'P{e}'
  if e is None:
    W,H=1016,448;o=ground(i,NAVY,W,H,.5)+f'<defs>{FO(i,140,30,880,130)}{FO(i,0,0,W,H,"fr")}{FO(i,0,0,200,200,"fg")}{AU("x")}</defs>'+grays(508,276,170,700,i,150,.42,0,360)+gglobe(508,276,214,i,.8)
    o+=f'<path d="M0 0H{W}V146H0z" fill="#070c1c" opacity=".82"/><path d="M0 146H{W}" stroke="url(#fr{i})" stroke-width="5"/><path d="M0 155H{W}" stroke="url(#fr{i})" stroke-width="2"/>'+foil('МИРОВЫЕ ХИТЫ',510,112,96,i,'play',900,5)
    A=f'url(#au{i})';o+=g(eiffel(A,'#070c1c'),76,436,1.02)+g(bigben(A,'#070c1c'),930,436,.92)
    return o+f'<rect x="9" y="9" width="{W-18}" height="{H-18}" fill="none" stroke="url(#fr{i})" stroke-width="5"/><rect x="19" y="19" width="{W-38}" height="{H-38}" fill="none" stroke="url(#fr{i})" stroke-width="1.800"/>',H
  W,H=1016,496;A,B=TN[e]
  o=ground(i,e,W,H,.4)+f'<defs>{FO(i,0,0,W,H,"fr")}</defs>'+psc(e,i,W,H,484,892,1.42,False)
  o+=f'<rect x="34" y="232" width="752" height="230" rx="6" fill="{B}" opacity=".93"/><rect x="34" y="232" width="752" height="230" rx="6" fill="none" stroke="url(#fr{i})" stroke-width="6"/><rect x="44" y="242" width="732" height="210" rx="3" fill="none" stroke="url(#fr{i})" stroke-width="1.800"/>'
  return o+f'<rect x="9" y="9" width="{W-18}" height="{H-18}" fill="none" stroke="url(#fr{i})" stroke-width="5"/>',H
# ---------- карты: фон картинкой, буквы вектором
BW={'#e9c777':'#000','#f3d587':'#000','#e2bd6b':'#000','#f0d081':'#000','#ffe3a0':'#000','#d9b05c':'#000'}
def bgback(e):
  i=f'u{e}';A,B=TN[e]
  o=ground(i,e,660,660)+f'<defs>{FO(i,0,0,660,660,"fr")}<clipPath id="cp{i}"><rect x="31" y="31" width="598" height="411"/></clipPath><linearGradient id="fd{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{B}"/><stop offset=".6" stop-color="{B}" stop-opacity="0"/></linearGradient></defs><g clip-path="url(#cp{i})">{psc(e,i,660,460,442,330,1)}<rect width="660" height="230" fill="url(#fd{i})" opacity=".55"/></g>'
  return o+f'<rect x="31" y="442" width="598" height="187" fill="{B}"/><path d="M31 442H629" stroke="url(#fr{i})" stroke-width="4"/><path d="M31 449H629" stroke="url(#fr{i})" stroke-width="1.300"/>'+frame(i)
def bgfront():
  i='uq';o=ground(i,NAVY,660,660,.55)+f'<defs>{FO(i,90,50,570,130)}{FO(i,0,0,660,660,"fr")}{FO(i,0,0,200,200,"fg")}</defs>'+grays(330,386,232,470,i,120,.4,0,360)+gglobe(330,386,216,i)
  o+=f'<rect x="158" y="214" width="344" height="344" rx="8" fill="{IV}"/><rect x="158" y="214" width="344" height="344" rx="8" fill="none" stroke="url(#fr{i})" stroke-width="8"/><rect x="168" y="224" width="324" height="324" rx="3" fill="none" stroke="#b98a35" stroke-width="1.500"/>'
  return o+foil('МИРОВЫЕ ХИТЫ',331,114,57,i,'play',900,.5)+f'<path d="M120 146H252M408 146H540" stroke="url(#fr{i})" stroke-width="2.500"/>'+T('100 ЛЕТ',333,155,25,'Oswald','#f6dc92',500,'',0,7)+frame(i)
def light(s): # золото → чёрный контур для светлых листов
  for a,b in BW.items(): s=s.replace(a,b)
  return re.sub(r'url\(#(au|fr|fg|fo)\w*\)','#000',re.sub(r' filter="url\(#ds\w+\)"','',s))
def ggback(e):
  old=TN[e];TN[e]=('#ffffff','#ffffff')
  try: s=light(psc(e,f'w{e}',660,460,442,330,1,True,True))
  finally: TN[e]=old
  return f'<rect width="660" height="660" fill="#fff"/><clipPath id="cw{e}"><rect x="31" y="31" width="598" height="411"/></clipPath><g clip-path="url(#cw{e})">{s}</g>'
def ggfront(): return f'<rect width="660" height="660" fill="#fff"/>'+light(grays(330,386,232,330,'wq',90,.55,0,360)+gglobe(330,386,216,'wq')).replace('fill="#000" fill-opacity=".22"','fill="none"').replace('<g transform="translate(114 170) scale(2.16)" fill="#000">','<g transform="translate(114 170) scale(2.16)" fill="#c9c9c9">')+'<rect x="158" y="214" width="344" height="344" rx="8" fill="#fff" stroke="#000" stroke-width="7"/>'
B10={}
async def paint(jobs,px=880):
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=await b.new_page(viewport={'width':660,'height':660},device_scale_factor=px/660)
    for n,svg,gray in jobs:
      await pg.set_content(f'<meta charset=utf-8><style>{JF}body{{margin:0;background:#fff}}</style><svg width="660" height="660" viewBox="0 0 660 660">{svg}</svg>');await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(150)
      im=Image.open(io.BytesIO(await pg.screenshot())).convert('L' if gray else 'RGB');o=io.BytesIO();im.save(o,'JPEG',quality=90 if gray else 87)
      B10[n]='data:image/jpeg;base64,'+base64.b64encode(o.getvalue()).decode()
    await b.close()
def jobs10(): return [(f'wb{e}',bgback(e),0) for e in range(11)]+[('wf',bgfront(),0)]+[(f'wg{e}',ggback(e),1) for e in range(11)]+[('wq',ggfront(),1)]
def wcss(): return ''.join(f'.B{n}{{background-image:url({u})}}' for n,u in B10.items())
MZ=[99,99]
def wback(s,col=1):
  y,a,t,n=s['year'],s['artist'],s['title'],s['card'];e=era(y);c=CI[e][0];B=TN[e][1];i=f'k{n}{col}';w=pw(c)*22+len(c)*7
  gold,iv,ln=('#f1cf7c',IV,'#f0d081') if col else ('#000','#000','#000')
  if col: sv=f'<defs>{FO(i,120,40,520,180)}</defs>'+foil(str(y),330,166,158,i)
  else: sv=f'<text x="330" y="166" text-anchor="middle" font-family="play" font-weight="900" font-size="158" stroke="#fff" stroke-width="16" stroke-linejoin="round" style="font-feature-settings:\'lnum\';paint-order:stroke">{y}</text>'
  sv+=T(c,333,209,22,'Oswald','#f6dc92' if col else '#000',500,'' if col else 'stroke="#fff" stroke-width="10" stroke-linejoin="round" style="paint-order:stroke"',0,6)+f'<path d="M{330-w/2-70:.0f} 201h48M{330+w/2+22:.0f} 201h48" stroke="{ln}" stroke-width="2"/>'
  ar=T(a.upper(),331,496,40,'Oswald',gold,500,'',540,2.5);ti=ptitle(t,330,564,560,112).replace(IV,iv)
  MZ[0]=min(MZ[0],float(re.search(r'font-size="([\d.]+)"',ti)[1]));MZ[1]=min(MZ[1],float(re.search(r'font-size="([\d.]+)"',ar)[1]))
  sv+=ar+ti+f'<rect x="288" y="622" width="84" height="22" fill="{B if col else "#fff"}"/>'+T(f'№ {n}',331,641,21,'Oswald','#e2bd6b' if col else '#000',500,'',0,1)
  if not col: sv+='<path d="M31 442H629" stroke="#000" stroke-width="4"/><path d="M31 449H629" stroke="#000" stroke-width="1.300"/>'+light(frame(i))
  return card9(f'wb{e}' if col else f'wg{e}',sv,'',B if col else '#fff')
def wfront(s,col=1):
  q=f'<div style="position:absolute;left:182px;top:238px;width:296px;height:296px">{qr(s["code"],37).replace("37mm","296px")}</div>'
  if col: return card9('wf','',q,NAVY[1])
  sv='<text x="331" y="114" text-anchor="middle" font-family="play" font-weight="900" font-size="57" letter-spacing=".5">МИРОВЫЕ ХИТЫ</text><path d="M120 146H252M408 146H540" stroke="#000" stroke-width="2.500"/>'+T('100 ЛЕТ',333,155,25,'Oswald','#000',500,'',0,7)+light(frame('q'))
  return card9('wq',sv,q,'#fff')
def sheet10(cards,front_,col,n,tot):
  cells=bg=m=''
  if col:
    rows=(len(cards)+2)//3;bg=f'<div style="position:absolute;left:{GX-BL}mm;top:{GY-BL}mm;width:{3*CARD+2*BL}mm;height:{rows*CARD+2*BL}mm;background:{NAVY[1] if front_ else "#0b0b0f"}"></div>'
  for i,s in enumerate(cards):
    r,c=divmod(i,3); c=c if front_ else 2-c   # оборот зеркально: переворот по длинному краю
    cells+=f'<div style="position:absolute;left:{GX+c*CARD}mm;top:{GY+r*CARD}mm">{(wfront if front_ else wback)(s,col)}</div>'
  for i in range(4):
    x=GX+i*CARD
    for t in (GY-BL-5,GY+4*CARD+BL+1): m+=f'<i style="left:{x-.1}mm;top:{t}mm;width:.2mm;height:4mm"></i>'
  for i in range(5):
    y=GY+i*CARD
    for l in (.5,207): m+=f'<i style="top:{y-.1}mm;left:{l}mm;height:.2mm;width:2.5mm"></i>'
  return f'<section class="{"neon" if col else "bw"}">{bg}{cells}{m}<div class="lb">HITSTAR RUS · Мировые хиты · {"цветные" if col else "чёрно-белые"} · лист {n} из {tot} · {"Лицо" if front_ else "Оборот"}</div></section>'
async def main10():
  P=[S10[i:i+12] for i in range(0,len(S10),12)];await paint(jobs10())
  h=''.join(sheet10(c,f,col,i+1,len(P)) for col in (0,1) for i,c in enumerate(P) for f in (True,False))
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=await b.new_page(viewport={'width':900,'height':1200})
    await pg.set_content(f'<!doctype html><html lang="ru"><meta charset="utf-8"><title>Hitstar RUS — Мировые хиты</title><style>{JF+CSS+JCSS+DP+wcss()}</style><body>{h}</body></html>',timeout=180000)
    await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(2500);print('самые мелкие, мм: название',MZ[0]/10,'исполнитель',MZ[1]/10)
    await pg.pdf(path=ROOT+'/print/hitstar-rus-koloda-10.pdf',width='210mm',height='297mm',print_background=True,prefer_css_page_size=True);await b.close()
async def cassette():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=await b.new_page(viewport={'width':1016,'height':496})
    for n,e in [('front',None)]+[(f'b{e}',e) for e in range(11)]:
      s,H=plabel(e);await pg.set_content(f'<meta charset=utf-8><style>{JF}body{{margin:0}}</style><svg width="1016" height="{H}" viewBox="0 0 1016 {H}">{s}</svg>');await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(200)
      Image.open(io.BytesIO(await pg.screenshot(clip=dict(x=0,y=0,width=1016,height=H)))).convert('RGB').save(f'{ROOT}/assets/cassette/world-{n}.webp',quality=86,method=6)
    await b.close()
if __name__=='__main__': asyncio.run(cassette() if sys.argv[1:]==['cassette'] else main10())
