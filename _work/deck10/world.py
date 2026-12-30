import sys;sys.path.insert(0,'/home/claude/hitstar-rus/_work/deck10')
from mock import *
from mock import FF
import os,subprocess,json,time
# город, небо (сверху вниз), тёмный цвет, бумага, акцент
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
def bl(W,base,c,seed,lo,hi,w=46,win=None,skip=None,op=1): # силуэты домов
  r=random.Random(seed);o='';x=-10
  while x<W+10:
    ww=r.randint(int(w*.7),int(w*1.3));h=r.randint(lo,hi)
    if skip and skip[0]<x+ww/2<skip[1]: h=lo*.6
    o+=f'<rect x="{x}" y="{base-h:.0f}" width="{ww+1}" height="{h+220:.0f}" fill="{c}"/>'
    if win: o+=''.join(f'<rect x="{x+7+a*11}" y="{base-h+9+b*15:.0f}" width="6" height="8" fill="{r.choice(win)}" opacity="{r.choice([.2,.85,.85])}"/>' for a in range(int((ww-8)//11)) for b in range(int(h//15)-0))
    x+=ww
  return f'<g opacity="{op}">{o}</g>'
def eiffel(c,l): return f'<g transform="scale(.52) translate(-235 -640)"><path fill="{c}" fill-rule="evenodd" d="M165 640Q204 560 213 470L224 360L231 236V214H239V236L246 360L257 470Q266 560 305 640H268Q256 584 235 584T202 640z"/><g fill="{c}"><rect x="196" y="528" width="78" height="14"/><rect x="209" y="444" width="52" height="12"/><rect x="225" y="236" width="20" height="10"/><path d="M233 216L235 176L237 216z"/></g><g stroke="{l}" stroke-width="3.200" fill="none">'+''.join(f'<path d="M{216-j*2.4:.0f} {462+j*22}L{254+j*2.6:.0f} {484+j*22}M{254+j*2.4:.0f} {462+j*22}L{216-j*2.6:.0f} {484+j*22}"/>' for j in range(3))+''.join(f'<path d="M{227-j*1.2:.0f} {300+j*24}L{243+j*1.4:.0f} {322+j*24}M{243+j*1.2:.0f} {300+j*24}L{227-j*1.4:.0f} {322+j*24}"/>' for j in range(6))+'</g></g>'
def chrysler(c,l):
  return f'<g transform="scale(.86) translate(-330 -452)"><path d="M262 700V470H276V400H292V350H306V322Q306 290 330 262Q354 290 354 322V350H368V400H384V470H398V700z" fill="{c}"/><path d="M326 266L330 180L334 266z" fill="{c}"/>'+''.join(f'<path d="M{330-r} {330+k*7}A{r} {r} 0 0 1 {330+r} {330+k*7}" fill="none" stroke="{l}" stroke-width="3.500"/>' for k,r in enumerate((8,14,20)))+''.join(f'<rect x="{282+q*17}" y="410" width="6" height="250" fill="{l}" opacity=".75"/>' for q in range(6))+'</g>'
def rio(c,l): return f'<path d="M-200 200V0Q-150 -40 -120 -52Q-70 -70 -46 -128Q-22 -164 6 -150Q30 -136 52 -84Q80 -40 130 -30T210 0V200z" fill="{c}"/><path d="M6 -150Q30 -136 52 -84Q80 -40 130 -30T210 0V200H60Q70 -60 6 -150z" fill="#000" opacity=".18"/><g fill="{l}" transform="translate(-14 -150)"><path d="M-7 4L-5 -40H-46V-49H-5Q-7 -62 0 -64Q7 -62 5 -49H46V-40H5L7 4z"/><rect x="-11" y="2" width="22" height="9"/></g>'
def colos(c,l):
  o=f'<path d="M-150 30V-124Q-146 -132 -60 -142L-46 -128L-26 -142L-8 -126L14 -140L30 -112L52 -118L64 -92L96 -90L150 -72V30z" fill="{c}"/>'
  for r,(y,h,n,x0,x1) in enumerate(((-34,30,11,-140,140),(-76,30,11,-140,140),(-116,28,6,-140,10))):
    for q in range(n):
      x=x0+(x1-x0)*(q+.5)/n;o+=f'<path d="M{x-8:.0f} {y+h}V{y+9}A8 8 0 0 1 {x+8:.0f} {y+9}V{y+h}z" fill="{l}"/>'
  o+=''.join(f'<path d="M-150 {y}H{x}" stroke="{l}" stroke-width="3" opacity=".6"/>' for y,x in((-41,150),(-83,150)))
  return o
def pine(c): return f'<path d="M-4 0L-3 -110H4L6 0z" fill="{c}"/><path d="M-52 -106Q-46 -146 0 -148T54 -106Q30 -96 0 -100T-52 -106z" fill="{c}"/>'
def bigben(c,l): return f'<path d="M-24 200V-150H24V200z" fill="{c}"/><path d="M-29 -192H29V-144H-29z" fill="{c}"/><path d="M-26 -192L-14 -214H14L26 -192zM-10 -214L0 -252L10 -214z" fill="{c}"/><circle cy="-168" r="19" fill="{l}"/><path d="M0 -168V-182M0 -168L9 -162" stroke="{c}" stroke-width="3.500" stroke-linecap="round"/>'+''.join(f'<rect x="{x}" y="-134" width="4" height="330" fill="{l}" opacity=".45"/>' for x in(-15,-6,3,12))+f'<path d="M24 200V-64H52V-78L60 -92L68 -78V-64H100V-78L108 -92L116 -78V-64H150V200z" fill="{c}"/>'+''.join(f'<rect x="{x}" y="-50" width="8" height="24" rx="4" fill="{l}" opacity=".55"/>' for x in range(34,146,17))
def bus(): return '<g><rect x="-52" y="-58" width="104" height="52" rx="7" fill="#d3222f"/><rect x="-46" y="-52" width="92" height="13" fill="#fbe9c8"/><rect x="-46" y="-32" width="74" height="13" fill="#fbe9c8"/><path d="M-22 -52V-19M2 -52V-19M26 -52V-19" stroke="#d3222f" stroke-width="5"/><circle cx="-30" cy="-5" r="9" fill="#15151c"/><circle cx="30" cy="-5" r="9" fill="#15151c"/></g>'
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
def scene(e,i,W,H,base,cx,k,card=True):
  n,S,D,P,A=CI[e];o=f'<defs>{gr("sk"+i,[(0,S[0]),(.55,S[1]),(1,S[2])])}</defs><rect width="{W}" height="{H}" fill="url(#sk{i})"/>'
  sun=lambda x,y,r,c,op=1:f'<circle cx="{x if card else 962}" cy="{y if card else 92}" r="{r if card else r*.8}" fill="{c}" opacity="{op}"/>'
  sun0=lambda x,y,r,c,op=1:f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity="{op}"/>'
  m=mix(D,S[1],.45);m2=mix(D,S[1],.68);L=lambda q:cx+q*k
  if e==0: o+=rays(cx,base-60,'#fff3c9',22,.1)+sun(L(150) if card else L(-150),base-120*k,50*k,'#fff3c9')+bl(W,base,m2,2,40,86,54)+bl(W,base,m,5,18,54,60)+g(eiffel(D,S[1]),cx-(70 if card else 0),base,k)+g(f'<path d="M-26 40L-18 -70H18L26 40z" fill="{D}"/><path d="M-22 -70Q0 -104 22 -70z" fill="{D}"/><g stroke="{D}" stroke-width="5">'+''.join(f'<path d="M0 -84L{56*math.cos(math.radians(a)):.0f} {-84+56*math.sin(math.radians(a)):.0f}"/>' for a in(25,115,205,295))+'</g>',cx+140 if card else cx-190,base,k*.95)
  if e==1: o+=rays(cx,base-20,'#ffe2a0',22,.15)+bl(W,base,m2,4,70,150,56)+bl(W,base,m,8,40,110,60,['#ffcf72'],(cx-70*k,cx+70*k))+g(chrysler(D,'#ffcf72'),cx,base,k)
  if e==2: o+=sun(L(150) if card else L(-160),base-150*k,44*k,'#fff6d0')+f'<path d="M0 {base-34}H{W}V{H}H0z" fill="#2f9c95"/>'+g(f'<path d="M-90 40Q-80 -96 -20 -112Q40 -100 66 40z" fill="{m}"/>',cx-(190 if card else 210),base,k*.95)+g(rio(D,'#fff6d8'),cx+(20 if card else 0),base,k)+(g(palm('#0a2f27'),44,base+40,.62)+g(palm('#0a2f27'),618,base+40,.56,-1) if card else '')
  if e==3: o+=sun(L(-170),base-150*k,34*k,'#fff8dc')+f'<path d="M0 {base-40}Q{W*.3:.0f} {base-78} {W*.6:.0f} {base-44}T{W} {base-50}V{H}H0z" fill="{mix("#8fae6a",S[2],.25)}"/>'+(g(pine('#2f5a3a'),92,base,1.1)+g(pine('#2f5a3a'),584,base,1.25) if card else '')+g(colos('#c9814c','#6b2f1a'),cx+(0 if card else 5),base+6,k*(1 if card else .52))
  if e==4: o+=sun(L(-170),base-150*k,40*k,'#fbe9d0',.9)+bl(W,base,m2,3,34,80,58)+g(bigben(D,'#ffe6b0'),cx-(40 if card else 30),base,k*(.92 if card else 1))+(g(bus(),130,base-6,1.25) if card else '')
  if e==5: o+=sun0(cx,base-86*k,62*k,'#ffe9a8')+f'<path d="M0 {base-70}Q{W*.2:.0f} {base-128} {W*.42:.0f} {base-60}T{W} {base-92}V{H}H0z" fill="{mix("#5a1616",S[1],.5)}"/><path d="M0 {base-26}H{W}V{H}H0z" fill="#3f1730"/>'+g(gate('#c22d14','#fff'),cx if card else cx+118,base+8,k*(1.05 if card else .82))+f'<g fill="#ffeed2" opacity=".5"><rect x="{cx-240*k:.0f}" y="{base-54*k:.0f}" width="{150*k:.0f}" height="12" rx="6"/><rect x="{cx+70*k:.0f}" y="{base-40*k:.0f}" width="{170*k:.0f}" height="12" rx="6"/></g>'
  if e==6:
    R=118*k;cy=base-96*k;o+=f'<defs>{gr("ms"+i,[(0,"#fff08a"),(1,"#ff4f8b")])}<clipPath id="mk{i}">'+''.join(f'<rect x="0" y="{cy+a*R:.0f}" width="{W}" height="{b*R:.0f}"/>' for a,b in((-1.1,1.2),(.17,.17),(.4,.14),(.6,.11),(.77,.2)))+f'</clipPath></defs><circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#ms{i})" clip-path="url(#mk{i})"/><rect y="{base-22}" width="{W}" height="{H}" fill="#2a1259"/>'+''.join(f'<path d="M{cx-w/2:.0f} {base-14+q*9}h{w}" stroke="#ff7fb0" stroke-width="3.500" stroke-linecap="round" opacity=".8"/>' for q,w in enumerate((210*k,130*k)))
    o+=(g(palm(D),cx-226,base+40,.98)+g(palm(D),cx+262,base+44,.86,-1)) if card else g(palm(D),1000,base+44,1.22,-1)
  if e==7: o+=sun(L(-190),base-120*k,46*k,'#ffd9a0')+bl(W,base,m2,6,40,96,58)+bl(W,base,m,9,16,40,70,['#ffd27a'])+g(berlin(D,'#ffd27a'),cx+(0 if card else 8),base,k*(1 if card else .6))
  if e==8: o+=sun(L(-190),base-168*k,38*k,'#fff')+f'<path d="M0 {base-30}H{W}V{H}H0z" fill="#0c6fb4"/>'+g(sydney(D,'#ffffff',mix(D,S[1],.35)),cx-(20 if card else 22),base-10,k*(1.05 if card else .5))+''.join(f'<path d="M{x} {base-6}q14 -9 28 0t28 0" stroke="#d9f3f7" stroke-width="3" fill="none" opacity=".7"/>' for x in range(20,W,120))
  if e==9:
    r=random.Random(9);o+=''.join(f'<circle cx="{r.uniform(0,W):.0f}" cy="{r.uniform(20,base*.7):.0f}" r="{r.uniform(1,2.6):.1f}" fill="#fff" opacity=".7"/>' for _ in range(46))+f'<path d="M0 {base-40}Q{cx-160*k:.0f} {base-60} {cx} {base-104*k:.0f}T{W} {base-50}V{H}H0z" fill="#16308a"/>'+g(ntower(D,'#ff4fa3'),cx,base-60*k,k*.72)+bl(W,base,'#050a22',12,46,128,44,['#ffd84d','#ff4fa3','#3df2ff','#fff'],(cx-46*k,cx+46*k))
  if e==10: o+=sun(L(-190) if card else L(-170),base-150*k,42*k,'#fff0c9')+bl(W,base,m2,14,40,120,44)+bl(W,base,m,21,26,76,50,['#ffd9a0'],(cx-150*k,cx+50*k))+g(burj(D,'#ffd9a0'),cx+(20 if card else 10),base,k*(.92 if card else 1))+f'<path d="M0 {base-8}Q{W*.25:.0f} {base-34} {W*.5:.0f} {base-8}T{W} {base-14}V{H}H0z" fill="{D}"/>'
  return o
def back(y,a,t,i):
  e=era(y);n,S,D,P,A=CI[e];sh=mix(D,A,.35);w=pw(n)*23+len(n)*3+44
  o=scene(e,i,660,460,452,330,1)+f'<rect y="452" width="660" height="208" fill="{P}"/><path d="M0 452H660" stroke="{A}" stroke-width="5"/>'
  o+=T(str(y),334,166,146,'dela',D,400,f'stroke="{D}" stroke-width="10" stroke-linejoin="round"')+T(str(y),330,160,146,'dela',P,400)+f'<rect x="{330-w/2:.0f}" y="182" width="{w:.0f}" height="34" rx="17" fill="{A}"/>'+T(n,331.5,207,23,'Oswald',P,600,'',0,3)
  o+=T(a.upper(),330,506,44,'Oswald',A,700,'',570,1)+title(t,330,576,592,112,D,84,34)
  return o+f'<rect x="9" y="9" width="642" height="642" fill="none" stroke="{P}" stroke-width="20"/><rect x="27" y="27" width="606" height="425" fill="none" stroke="{P}" stroke-width="3"/>'
PL='<path d="M-62 0Q-20 -14 44 -9Q66 0 44 9Q-20 14 -62 0z"/><path d="M-8 -6L-34 -52H-18L22 -8zM-8 6L-34 52H-18L22 8z"/><path d="M-54 -2L-70 -22H-58L-38 -4z"/>'
def label(e=None):
  i=f'L{e}'
  if e is None:
    W,H=1016,448;o=f'<defs>{gr("lf"+i,[(0,"#0f4a63"),(1,"#2fae9f")])}</defs><rect width="{W}" height="{H}" fill="url(#lf{i})"/>'+rays(508,470,'#fff',26,.1)+globe(508,470,330,'#58c6d8','#0d4f79','#f3c15a','g'+i)
    d='#0b2c3f';o+=f'<rect y="414" width="{W}" height="40" fill="{d}"/>'
    X=[(eiffel(d,'#2fae9f'),72,1.1),(bigben(d,'#ffe6b0'),936,.98)]
    o+=bl(W,418,d,3,14,40,34)
    o+=''.join(g(s,x,418,k) for s,x,k in X)
    o+=f'<path d="M0 14H{W}V134H0z" fill="#e2502f"/><path d="M0 22H{W}M0 126H{W}" stroke="#f8ecd0" stroke-width="4"/>'+T('МИРОВЫЕ ХИТЫ',436,108,90,'Oswald','#f8ecd0',700,'',0,8)
    o+=f'<g transform="translate(906 76) rotate(-16) scale(1.1)" fill="#f8ecd0" stroke="#7a2417" stroke-width="3">{PL}</g>'
    return o,H
  W,H=1016,496;n,S,D,P,A=CI[e]
  o=scene(e,i,W,H,496,892,1.45,False)+f'<rect x="34" y="258" width="744" height="204" rx="12" fill="#000" opacity=".3" transform="translate(5 8)"/><rect x="34" y="258" width="744" height="204" rx="12" fill="{P}" stroke="{A}" stroke-width="7"/>'
  return o,H
