import sys;sys.path.insert(0,'/home/claude/hitstar-rus/_work/deck10')
from world import *
from PIL import ImageFont
# город: тон карты (светлее, темнее)
TN=[('#6d1628','#2a060f'),('#12444f','#041a20'),('#12573f','#04211a'),('#7a3a22','#2d1109'),('#243a78','#0a1230'),('#6f3a12','#28120a'),('#64155c','#230520'),('#343a48','#0e1016'),('#0d4f8f','#04203f'),('#35259a','#100a3a'),('#155a63','#06211f')]
IV='#fbf3df'
PF=ImageFont.truetype('/tmp/playfair-latin.ttf',200)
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
def psc(e,i,W,H,base,cx,k,card=True):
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
  if e==8: o+=S(cx-190,base-168,36)+sea(base-26)+sh(g(sydney(d,A,'#d9b05c'),cx-(20 if card else 22),base-10,k*(1.05 if card else .5)))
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
def pback(y,a,t,i):
  e=era(y);n=CI[e][0];A,B=TN[e];w=pw(n)*22+len(n)*7
  o=ground(i,e,660,660)+f'<defs>{FO(i,120,40,520,180)}{FO(i,0,0,660,660,"fr")}<clipPath id="cp{i}"><rect x="31" y="31" width="598" height="411"/></clipPath><linearGradient id="fd{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{B}"/><stop offset=".6" stop-color="{B}" stop-opacity="0"/></linearGradient></defs><g clip-path="url(#cp{i})">{psc(e,i,660,460,442,330,1)}<rect width="660" height="230" fill="url(#fd{i})" opacity=".55"/></g>'
  o+=f'<rect x="31" y="442" width="598" height="187" fill="{B}"/><path d="M31 442H629" stroke="url(#fr{i})" stroke-width="4"/><path d="M31 449H629" stroke="url(#fr{i})" stroke-width="1.300"/>'
  o+=foil(str(y),330,166,158,i)+T(n,333,209,22,'Oswald','#f6dc92',500,'',0,6)+f'<path d="M{330-w/2-70:.0f} 201h48M{330+w/2+22:.0f} 201h48" stroke="#f0d081" stroke-width="2"/>'
  o+=T(a.upper(),331,496,40,'Oswald','#f1cf7c',500,'',540,2.5)+ptitle(t,330,564,560,112)
  return o+frame(i)
def gglobe(cx,cy,r,i,op=1):
  o=f'<g opacity="{op}"><circle cx="{cx}" cy="{cy}" r="{r}" fill="#000" fill-opacity=".22" stroke="url(#fr{i})" stroke-width="4"/><circle cx="{cx}" cy="{cy}" r="{r+9}" fill="none" stroke="url(#fr{i})" stroke-width="1.400"/>'
  o+=''.join(f'<ellipse cx="{cx}" cy="{cy}" rx="{r*q:.0f}" ry="{r}" fill="none" stroke="#e2bd6b" stroke-width="1.500" opacity=".6"/>' for q in(.2,.42,.62,.8,.93))+f'<path d="M{cx} {cy-r}V{cy+r}" stroke="#e2bd6b" stroke-width="1.500" opacity=".6"/>'
  o+=''.join(f'<path d="M{cx-r*math.sqrt(1-q*q):.0f} {cy+q*r:.0f}H{cx+r*math.sqrt(1-q*q):.0f}" stroke="#e2bd6b" stroke-width="1.500" opacity=".6"/>' for q in(-.86,-.64,-.38,-.13,.13,.38,.64,.86))
  o+=f'<clipPath id="gk{i}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath><g clip-path="url(#gk{i})"><g transform="translate({cx-r} {cy-r}) scale({r/100})" fill="url(#fg{i})"><path d="M20 34Q34 14 60 16Q78 20 74 34Q62 38 60 52Q50 62 42 58Q30 56 20 34zM58 74Q74 66 86 80Q92 96 80 114Q74 136 66 150Q58 140 60 118Q50 92 58 74zM106 26Q128 14 156 24Q184 36 196 60Q184 74 170 70Q160 84 148 76Q140 64 126 62Q112 60 104 48Q100 36 106 26zM104 74Q124 66 142 80Q152 90 142 104Q138 126 126 140Q116 128 116 110Q98 100 104 74zM166 118Q182 110 192 122Q188 138 172 136Q162 130 166 118z"/></g></g></g>'
  return o
NAVY=('#1b2b52','#070c1c')
def pfront(i):
  o=ground(i,NAVY,660,660,.55)+f'<defs>{FO(i,90,50,570,130)}{FO(i,0,0,660,660,"fr")}{FO(i,0,0,200,200,"fg")}</defs>'+grays(330,386,232,470,i,120,.4,0,360)+gglobe(330,386,216,i)
  o+=f'<rect x="158" y="214" width="344" height="344" rx="8" fill="{IV}"/><rect x="158" y="214" width="344" height="344" rx="8" fill="none" stroke="url(#fr{i})" stroke-width="8"/><rect x="168" y="224" width="324" height="324" rx="3" fill="none" stroke="#b98a35" stroke-width="1.500"/>'+qr(182,238,296,'#0d1226')
  o+=foil('МИРОВЫЕ ХИТЫ',331,114,57,i,'play',900,.5)
  o+=f'<path d="M120 146H252M408 146H540" stroke="url(#fr{i})" stroke-width="2.500"/>'+T('100 ЛЕТ',333,155,25,'Oswald','#f6dc92',500,'',0,7)
  return o+frame(i)
def plabel(e=None):
  i=f'P{e}'
  if e is None:
    W,H=1016,448;o=ground(i,NAVY,W,H,.5)+f'<defs>{FO(i,140,30,880,130)}{FO(i,0,0,W,H,"fr")}{FO(i,0,0,200,200,"fg")}{AU("x")}</defs>'+grays(508,276,170,700,i,150,.42,0,360)+gglobe(508,276,214,i,.8)
    o+=f'<path d="M0 0H{W}V146H0z" fill="#070c1c" opacity=".82"/><path d="M0 146H{W}" stroke="url(#fr{i})" stroke-width="5"/><path d="M0 155H{W}" stroke="url(#fr{i})" stroke-width="2"/>'+foil('МИРОВЫЕ ХИТЫ',510,112,96,i,'play',900,5)
    A=f'url(#au{i})';o+=g(eiffel(A,'#070c1c'),76,436,1.02)+g(bigben(A,'#070c1c'),930,436,.92)
    return o+f'<rect x="9" y="9" width="{W-18}" height="{H-18}" fill="none" stroke="url(#fr{i})" stroke-width="5"/><rect x="19" y="19" width="{W-38}" height="{H-38}" fill="none" stroke="url(#fr{i})" stroke-width="1.800"/>',H
  W,H=1016,496;A,B=TN[e]
  o=ground(i,e,W,H,.4)+f'<defs>{FO(i,0,0,W,H,"fr")}</defs>'+psc(e,i,W,H,484,892,1.42,False)
  o+=f'<rect x="34" y="254" width="752" height="206" rx="6" fill="{B}" opacity=".93"/><rect x="34" y="254" width="752" height="206" rx="6" fill="none" stroke="url(#fr{i})" stroke-width="6"/><rect x="45" y="265" width="730" height="184" rx="3" fill="none" stroke="url(#fr{i})" stroke-width="1.800"/>'
  return o+f'<rect x="9" y="9" width="{W-18}" height="{H-18}" fill="none" stroke="url(#fr{i})" stroke-width="5"/>',H
