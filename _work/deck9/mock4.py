import sys;sys.path.insert(0,'/home/claude/hitstar-rus/_work/deck9')
from mock3 import *
# ---- буквы и цифры из лампочек: средние линии, по ним и рисуем, и расставляем лампы
def arc(cx,cy,rx,ry,a,b,n=40): return [(cx+rx*math.cos(math.radians(a+(b-a)*i/n)),cy+ry*math.sin(math.radians(a+(b-a)*i/n))) for i in range(n+1)]
six=[(74,14),(56,22),(38,42),(24,66)]+arc(50,98,36,37,195,555,50)
SK={'0':[arc(50,75,35,60,-90,270)],'1':[[(24,40),(54,15),(54,135)]],'2':[arc(50,48,34,34,190,390)+[(16,135),(86,135)]],'3':[arc(47,44,31,30,205,450)[:-1]+arc(47,104,35,31,-90,155)],'4':[[(66,135),(66,15),(12,98),(90,98)]],
 '5':[[(80,15),(26,15),(22,66)]+arc(48,95,38,40,-128,150)],'6':[six],'7':[[(14,15),(86,15),(42,135)]],'8':[arc(50,43,29,28,90,450),arc(50,104,35,32,-90,270)],'9':[[(100-x,150-y) for x,y in six]],
 'Х':[[(14,15),(86,135)],[(86,15),(14,135)]],'О':[arc(50,75,38,60,-90,270)],'М':[[(8,135),(16,15),(50,92),(84,15),(92,135)]],'А':[[(8,135),(50,15),(92,135)],[(26,96),(74,96)]]}
def samp(P,st):
  L=[0]
  for a,b in zip(P,P[1:]): L.append(L[-1]+math.dist(a,b))
  cl=math.dist(P[0],P[-1])<2;n=max(2,round(L[-1]/st));o=[]
  for i in range(n if cl else n+1):
    d=L[-1]*i/n;j=max(0,min(len(P)-2,next((q for q in range(len(L)-1) if L[q+1]>=d-1e-6),len(P)-2)));t=(d-L[j])/max(1e-6,L[j+1]-L[j]);o.append((P[j][0]+(P[j+1][0]-P[j][0])*t,P[j][1]+(P[j+1][1]-P[j][1])*t))
  return o
def marq(t,x,y,k,gap,i,face,rim='#fff0cf',ext='#1a0d0a',wsc=1):
  t=str(t);W=len(t)*100+(len(t)-1)*gap;P=[];B=[]
  for n,ch in enumerate(t):
    for l in SK[ch]: Q=[(px+n*(100+gap),py) for px,py in l];P.append('M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in Q)+('z' if math.dist(Q[0],Q[-1])<2 else ''));B+=samp(Q,16.5)
  d=''.join(P);C=[]
  for b in B:
    if all(math.dist(b,c)>10 for c in C): C.append(b)
  p=lambda w,c,e='':f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {e}/>'
  o=f'<defs>{rg("bl"+i,[(0,"#ffffff",1),(.35,"#fff6c2",1),(.75,"#ffcf5a",1),(1,"#f09a1c",1)],.42,.38,.62)}{rg("gl"+i,[(0,"#fff0a8",.85),(1,"#ffd76a",0)],.5,.5,.5)}<filter id="mb{i}" x="-20%" y="-30%" width="140%" height="160%"><feGaussianBlur stdDeviation="17"/></filter></defs><g transform="translate({x-W*k/2:.1f} {y}) scale({k})">'
  o+=p(46,'#ffc65a',f'opacity=".6" filter="url(#mb{i})"')+''.join(f'<g transform="translate({q*.9:.1f} {q*1.15:.1f})">{p(41,ext)}</g>' for q in(11,8,5,2))+p(41,rim)+p(32,'#000','opacity=".28"')+p(30,face)
  o+=''.join(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="12" fill="url(#gl{i})"/>' for a,b in C)+''.join(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="5.600" fill="url(#bl{i})" stroke="#7a3a08" stroke-opacity=".55" stroke-width="1"/>' for a,b in C)
  return o+'</g>'
# ---- микрофон-комик
J='#1d1512'
def hat(e):
  if e==0: return f'<path d="M-60 -176V-226Q0 -238 60 -226V-176z" fill="#f4dc9c" stroke="{J}" stroke-width="5"/><path d="M-60 -196Q0 -184 60 -196V-176Q0 -166 -60 -176z" fill="#c4322c" stroke="{J}" stroke-width="4"/><path d="M-96 -178Q0 -150 96 -178Q100 -166 88 -162Q0 -136 -88 -162Q-100 -166 -96 -178z" fill="#fbe9b8" stroke="{J}" stroke-width="5" stroke-linejoin="round"/>'
  if e==1: return f'<path d="M-64 -140Q-78 -196 -50 -206Q-66 -242 -22 -240Q10 -272 58 -250Q108 -240 96 -200Q88 -178 62 -180Q68 -160 62 -140Q54 -166 40 -172Q0 -158 -36 -172Q-56 -164 -64 -140z" fill="#2c1a12" stroke="{J}" stroke-width="5" stroke-linejoin="round"/><path d="M-32 -212Q6 -240 62 -226M-20 -194Q30 -212 74 -202" stroke="#8a5a34" stroke-width="6" fill="none" stroke-linecap="round"/>'
  if e==2:
    P=[(-74,-112),(-84,-146),(-78,-182),(-54,-212),(-20,-230),(20,-230),(54,-212),(78,-182),(84,-146),(74,-112)]
    return f'<path d="M-58 -96V-140Q-50 -172 0 -174T58 -140V-96Q80 -88 90 -112Q106 -240 0 -246Q-106 -240 -90 -112Q-80 -88 -58 -96z" fill="#5a2f16" stroke="{J}" stroke-width="5"/>'+''.join(f'<circle cx="{a}" cy="{b}" r="25" fill="#5a2f16"/>' for a,b in P)+''.join(f'<path d="M{a-11} {b-4}q11 -14 22 0" fill="none" stroke="#9a5f34" stroke-width="4" stroke-linecap="round"/>' for a,b in P)
  if e==3: return f'<path d="M-66 -150Q-74 -232 0 -236T66 -150z" fill="#6b6f7a" stroke="{J}" stroke-width="5"/><path d="M-78 -186Q0 -216 78 -186Q92 -160 78 -138Q0 -166 -78 -138Q-92 -160 -78 -186z" fill="#8a5f3c" stroke="{J}" stroke-width="5"/><path d="M-74 -160Q-108 -132 -98 -76Q-78 -60 -62 -80V-146zM74 -160Q108 -132 98 -76Q78 -60 62 -80V-146z" fill="#8a5f3c" stroke="{J}" stroke-width="5" stroke-linejoin="round"/><path d="M-56 -178q8 10 0 20M-28 -186q8 10 0 20M0 -188q8 10 0 20M28 -186q8 10 0 20M54 -178q8 10 0 20" stroke="#b98a5c" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M-98 -76q-10 20 -6 36M98 -76q10 20 6 36" stroke="{J}" stroke-width="4" fill="none"/>'
  if e==4: return f'<path d="M-66 -158Q-80 -214 -20 -222Q50 -228 70 -178Q76 -160 64 -152Q0 -172 -66 -158z" fill="#26262e" stroke="{J}" stroke-width="5"/><path d="M-70 -160Q0 -178 66 -154Q100 -150 112 -134Q60 -140 0 -146T-70 -148z" fill="#3a3a46" stroke="{J}" stroke-width="5" stroke-linejoin="round"/><path d="M-46 -198Q0 -214 44 -196" stroke="#5a5a68" stroke-width="5" fill="none" stroke-linecap="round"/><circle cx="4" cy="-222" r="7" fill="#3a3a46" stroke="{J}" stroke-width="4"/>'
  if e==5: return f'<path d="M-66 -120Q-80 -214 0 -218T66 -120Q104 -60 92 26Q76 40 62 22V-120Q58 -176 0 -182Q-44 -178 -62 -120V22Q-76 40 -92 26Q-104 -60 -66 -120z" fill="#f7d774" stroke="{J}" stroke-width="5" stroke-linejoin="round"/><path d="M-80 -20Q-84 -70 -70 -106M80 -20Q84 -70 70 -106M-30 -202Q0 -210 30 -202" stroke="#d9a93a" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M34 -204L6 -232V-184zM34 -204L70 -232V-184z" fill="#ff4f97" stroke="{J}" stroke-width="5" stroke-linejoin="round"/><circle cx="35" cy="-206" r="9" fill="#ff86b8" stroke="{J}" stroke-width="4"/>'
  if e==6: return f'<path d="M-66 -146Q-76 -234 0 -238T66 -146Q0 -168 -66 -146z" fill="#ff7a3c" stroke="{J}" stroke-width="5"/><path d="M-70 -166Q0 -194 70 -166L68 -138Q0 -164 -68 -138z" fill="#e2582a" stroke="{J}" stroke-width="5" stroke-linejoin="round"/><path d="M-72 -110Q-92 -256 0 -256T72 -110" fill="none" stroke="{J}" stroke-width="17"/><path d="M-72 -110Q-92 -256 0 -256T72 -110" fill="none" stroke="#22c1c3" stroke-width="8"/><rect x="-92" y="-134" width="34" height="58" rx="15" fill="#22c1c3" stroke="{J}" stroke-width="5"/><rect x="58" y="-134" width="34" height="58" rx="15" fill="#22c1c3" stroke="{J}" stroke-width="5"/>'
  return f'<path d="M-60 -150Q-70 -212 -30 -226Q-104 -262 -122 -178Q-104 -196 -78 -176Q-70 -160 -60 -150z" fill="#d8392b" stroke="{J}" stroke-width="5" stroke-linejoin="round"/><path d="M60 -150Q70 -212 30 -226Q104 -262 122 -178Q104 -196 78 -176Q70 -160 60 -150z" fill="#1f8f8a" stroke="{J}" stroke-width="5" stroke-linejoin="round"/><path d="M-62 -148Q-52 -230 0 -282Q52 -230 62 -148Q0 -172 -62 -148z" fill="#ffc928" stroke="{J}" stroke-width="5" stroke-linejoin="round"/><path d="M-64 -150Q0 -176 64 -150" stroke="{J}" stroke-width="17" fill="none" stroke-linecap="round"/><path d="M-64 -150Q0 -176 64 -150" stroke="#fff3d6" stroke-width="8" fill="none" stroke-linecap="round"/>'+''.join(f'<circle cx="{a}" cy="{b}" r="13" fill="#ffd95a" stroke="{J}" stroke-width="5"/><path d="M{a-6} {b+3}h12" stroke="{J}" stroke-width="3"/>' for a,b in((-122,-170),(122,-170),(0,-288)))
def fac(e):
  ey=lambda dx,dy:f'<circle cx="-23" cy="-112" r="20" fill="#fff" stroke="{J}" stroke-width="5"/><circle cx="23" cy="-112" r="20" fill="#fff" stroke="{J}" stroke-width="5"/><circle cx="{-23+dx}" cy="{-112+dy}" r="8.500" fill="{J}"/><circle cx="{23+dx}" cy="{-112+dy}" r="8.500" fill="{J}"/><circle cx="{-20+dx}" cy="{-115+dy}" r="3" fill="#fff"/><circle cx="{26+dx}" cy="{-115+dy}" r="3" fill="#fff"/>'
  lau=f'<path d="M-43 -108Q-24 -138 -6 -108M6 -108Q24 -138 43 -108" fill="none" stroke="#fff" stroke-width="16" stroke-linecap="round"/><path d="M-43 -108Q-24 -138 -6 -108M6 -108Q24 -138 43 -108" fill="none" stroke="{J}" stroke-width="8" stroke-linecap="round"/>'
  sh=lambda c,l='':f'<path d="M-52 -128H-5L-9 -100Q-28 -88 -46 -102zM5 -128H52L46 -102Q28 -88 9 -100z" fill="{c}" stroke="{J}" stroke-width="5" stroke-linejoin="round"/><path d="M-6 -120H6" stroke="{J}" stroke-width="7"/><path d="M-42 -120l12 10M16 -120l12 10" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".8"/>'
  e_={0:ey(-4,2),1:sh('#15151c'),2:f'<circle cx="-26" cy="-112" r="23" fill="#ff9b2f" fill-opacity=".9" stroke="#fff3d6" stroke-width="8"/><circle cx="26" cy="-112" r="23" fill="#ff9b2f" fill-opacity=".9" stroke="#fff3d6" stroke-width="8"/><circle cx="-26" cy="-112" r="28" fill="none" stroke="{J}" stroke-width="3"/><circle cx="26" cy="-112" r="28" fill="none" stroke="{J}" stroke-width="3"/><path d="M-36 -118l12 -8M16 -118l12 -8" stroke="#fff" stroke-width="5" stroke-linecap="round"/>',3:ey(3,3),4:ey(-5,1)+f'<path d="M-48 -140L-6 -126M48 -140L6 -126" stroke="{J}" stroke-width="11" stroke-linecap="round"/>',
   5:''.join(f'<path d="M{x} -88C{x-34} -108 {x-28} -138 {x-12} -136Q{x-3} -135 {x} -126Q{x+3} -135 {x+12} -136C{x+28} -138 {x+34} -108 {x} -88z" fill="#ff3d8b" stroke="{J}" stroke-width="5" stroke-linejoin="round"/><path d="M{x-14} -124l7 -4" stroke="#fff" stroke-width="5" stroke-linecap="round"/>' for x in(-27,27)),6:ey(-6,0),7:lau}[e]
  m=f'<path d="M-46 -72Q0 -54 46 -72Q44 -16 0 -14T-46 -72z" fill="#7a0f1c" stroke="{J}" stroke-width="5" stroke-linejoin="round"/><path d="M-39 -65Q0 -50 39 -65L36 -52Q0 -42 -36 -52z" fill="#fffdf4"/><path d="M-22 -24Q0 -42 22 -24Q0 -12 -22 -24z" fill="#ff6f7d"/>'
  if e==0: m+=f'<path d="M0 -76Q-18 -92 -36 -78Q-50 -70 -58 -82Q-54 -58 -30 -62Q-12 -64 0 -70Q12 -64 30 -62Q54 -58 58 -82Q50 -70 36 -78Q18 -92 0 -76z" fill="{J}"/>'
  if e==4: m+=f'<path d="M6 -56h13v11h-13z" fill="#ffcf3a"/>'
  if e==5: m=f'<path d="M-40 -66Q-18 -82 0 -70Q18 -82 40 -66Q34 -22 0 -22T-40 -66z" fill="#e2264d" stroke="{J}" stroke-width="5" stroke-linejoin="round"/><path d="M-26 -58Q0 -50 26 -58Q22 -36 0 -36T-26 -58z" fill="#7a0f1c"/><path d="M-24 -57Q0 -49 24 -57L21 -48Q0 -42 -21 -48z" fill="#fff"/>'
  if e==6: m=f'<path d="M-58 -92Q-60 -6 -26 10Q0 24 26 10Q60 -6 58 -92Q44 -78 0 -80T-58 -92z" fill="#7a4320" stroke="{J}" stroke-width="5" stroke-linejoin="round"/><g transform="translate(0 -2) scale(.82)">{m}</g>'
  return e_+m
def neckw(e):
  if e in(0,): return f'<path d="M0 34L-44 14V54zM0 34L44 14V54z" fill="#c4322c" stroke="{J}" stroke-width="5" stroke-linejoin="round"/><circle cy="34" r="10" fill="#e2503f" stroke="{J}" stroke-width="5"/>'
  if e==1: return f'<path d="M-12 24H12L8 44L17 112L0 130L-17 112L-8 44z" fill="#d8392b" stroke="{J}" stroke-width="5" stroke-linejoin="round"/><path d="M-13 74l26 -12M-15 98l30 -13" stroke="#ffd95a" stroke-width="7"/>'
  if e==2: return f'<path d="M0 32L-52 6Q-60 34 -52 62zM0 32L52 6Q60 34 52 62z" fill="#ff8a3c" stroke="{J}" stroke-width="5" stroke-linejoin="round"/><circle cx="-34" cy="34" r="6" fill="#fff3d6"/><circle cx="34" cy="34" r="6" fill="#fff3d6"/><rect x="-10" y="20" width="20" height="26" rx="6" fill="#e2582a" stroke="{J}" stroke-width="5"/>'
  if e==3: return f'<path d="M-40 12Q0 40 40 12L46 34Q0 64 -46 34z" fill="#c4322c" stroke="{J}" stroke-width="5" stroke-linejoin="round"/><path d="M12 46L34 120L6 126L-8 50z" fill="#c4322c" stroke="{J}" stroke-width="5" stroke-linejoin="round"/><path d="M4 74l22 -5M8 96l22 -5" stroke="#fff3d6" stroke-width="7"/>'
  if e==4: return f'<path d="M-48 0Q-40 84 0 92T48 0" fill="none" stroke="{J}" stroke-width="17"/><path d="M-48 0Q-40 84 0 92T48 0" fill="none" stroke="#ffc936" stroke-width="9" stroke-dasharray="12 3"/><circle cy="102" r="19" fill="#ffc936" stroke="{J}" stroke-width="5"/><path d="M-7 104V94l7 5 7 -5v10z" fill="{J}"/>'
  if e==5: return ''.join(f'<circle cx="{x}" cy="{y}" r="8" fill="#fff" stroke="{J}" stroke-width="3.500"/>' for x,y in((-42,16),(-32,30),(-18,40),(0,44),(18,40),(32,30),(42,16)))
  if e==7: return f'<path d="M-56 10L-40 44L-26 20L-12 52L0 24L12 52L26 20L40 44L56 10Q0 34 -56 10z" fill="#ffc928" stroke="{J}" stroke-width="5" stroke-linejoin="round"/>'
  return ''
def comic(x,y,k,i,e,r=0):
  m=mic(0,0,1,i).replace('<circle cy="-89" r="9" fill="#e3202c" stroke="#5a0a10" stroke-width="3"/>','')
  return f'<g transform="translate({x} {y}) scale({k}) rotate({r})">{hat(5) if e==5 else ""}{m}{fac(e)}{neckw(e)}{hat(e) if e!=5 else ""}</g>'
def crowd(i,rim,seed=0): # затылки хохочущих зрителей с подсветкой со сцены
  H=[(34,634,29),(110,640,32),(186,632,28),(262,641,33),(340,633,29),(416,641,32),(492,634,29),(566,642,32),(638,634,28)];o=''
  for n,(x,y,r) in enumerate(H):
    k=(n*5+seed)%9;b=f'<path d="M{x-r*1.75:.0f} 720Q{x-r*1.7:.0f} {y+r*.95:.0f} {x-r*.45:.0f} {y+r*.82:.0f}H{x+r*.45:.0f}Q{x+r*1.7:.0f} {y+r*.95:.0f} {x+r*1.75:.0f} 720z"/><ellipse cx="{x}" cy="{y}" rx="{r*.88:.1f}" ry="{r}"/><circle cx="{x-r*.88:.1f}" cy="{y+3}" r="{r*.2:.1f}"/><circle cx="{x+r*.88:.1f}" cy="{y+3}" r="{r*.2:.1f}"/>'
    if k==1: b+=f'<circle cx="{x}" cy="{y-r-7}" r="13"/>'
    if k==3: b+=f'<path d="M{x-r-8} {y-10}Q{x} {y-r-26} {x+r+8} {y-10}L{x+r+20} {y-4}H{x-r-20}z"/>'
    if k==4: b+=f'<path d="M{x-r} {y-6}q-22 -4 -18 26M{x+r} {y-6}q22 -4 18 26" stroke-width="15" stroke-linecap="round" class="hs"/>'
    if k==6: b+=''.join(f'<path d="M{x+dx} {y-r+4}l{dx/3:.0f} -13" stroke-width="7" stroke-linecap="round" class="hs"/>' for dx in(-15,-5,5,15))
    if k in(2,7): b+=f'<path d="M{x+r+8} {y+30}L{x+r+20} {y-36}" stroke-width="15" stroke-linecap="round" class="hs"/><circle cx="{x+r+21}" cy="{y-44}" r="11"/>'
    o+=f'<g transform="translate(0 -3)" fill="{rim}" stroke="{rim}" stroke-width="5">{b.replace("stroke-width=\"15\"","stroke-width=\"20\"").replace("stroke-width=\"7\"","stroke-width=\"12\"").replace("class=\"hs\"","fill=\"none\"")}</g><g fill="#120b0c" stroke="#120b0c" stroke-width="0">{b.replace("class=\"hs\"","stroke=\"#120b0c\" fill=\"none\"")}</g>'
  return o
def ha(x,y,s,r,c,t='ха!'): return f'<text transform="translate({x} {y}) rotate({r})" text-anchor="middle" font-family="dela" font-size="{s}" fill="{c}" stroke="#120b0c" stroke-width="7" stroke-linejoin="round" paint-order="stroke">{t}</text>'
def stage(i,a,b,c,fl):
  return brick(i,a,b,c)+f'<defs>{gr("sg"+i,[(0,"#fff2c4"),(1,"#fff2c4")])}{rg("spt"+i,[(0,"#fff0bf",.62),(1,"#fff0bf",0)],.5,.5,.5)}{gr("fl"+i,fl)}</defs><path d="M470 -30H640L700 596H440z" fill="#fff2c4" opacity=".1"/><rect y="566" width="660" height="100" fill="url(#fl{i})"/><path d="M0 566H660" stroke="#fff" stroke-opacity=".25" stroke-width="3"/>'+''.join(f'<path d="M{330+(x-330)*.72:.0f} 567L{x} 660" stroke="#000" stroke-opacity=".28" stroke-width="2.500"/>' for x in range(-80,780,60))+f'<ellipse cx="566" cy="592" rx="150" ry="24" fill="url(#spt{i})"/>'
FL=[(0,'#9a5c2c'),(1,'#4a250d')]
ERA=[('#8f3b2a','#7d3021','#35130d','#c4322c','#ffb98a'),('#2f7f7c','#286d6b','#0d2c2e','#e2582a','#9fe6dc'),('#8a7a2e','#776926','#2c270c','#d9531e','#f3e08a'),('#8a5a34','#784c2a','#2c190c','#b5332a','#ffcf94'),('#4a5688','#3f4a78','#141a33','#b3174a','#b4c0ff'),('#94407a','#80356a','#320f2a','#e2267a','#ffb0dc'),('#2c7186','#266377','#0a222b','#7a3cf0','#9af0f2')]
def c4b(s):
  e=era9(s['year']);a,b,c,f,rm=ERA[e];i=f'k{s["card"]}';z,t=tt(s,404,142,62,36)
  sv=stage(i,a,b,c,FL)+marq(s['year'],330,34,1.0,38,i,f)+box(34,300,436,176,i,1)+f'<path d="M92 291V262M412 291V262" stroke="#15171a" stroke-width="0"/>'
  sv+=comic(560,522,.8,i,e,4)+crowd(i,rm,s['card'])+[lambda:ha(74,546,34,-12,'#ffe27a','ха!')+ha(212,540,44,5,'#fff6e2','ха-ха!')+ha(384,548,32,-6,'#ffe27a','хо-хо!'),lambda:ha(104,542,40,-6,'#fff6e2','хо-хо!')+ha(256,550,32,8,'#ffe27a','хи-хи!')+ha(400,540,40,-8,'#fff6e2','ха!'),lambda:ha(84,548,32,8,'#ffe27a','хе-хе!')+ha(250,540,46,-5,'#fff6e2','ха-ха!')+ha(410,548,32,9,'#ffe27a','ой!')][s['card']%3]()
  A=s['artist'].upper();h=T(24,214,612,62,html.escape(s['artist']),f'font-weight:700;font-size:{min(48,int(560/(pw(A)+.04*len(A))))}px;text-transform:uppercase;letter-spacing:.04em;color:#fff6e2;text-shadow:0 3px 3px rgba(0,0,0,.9)')
  h+=T(42,304,420,154,t,f'font-weight:700;font-size:{z}px;color:#17191c')+T(392,448,70,24,f'№ {s["card"]}','font-weight:600;font-size:19px;color:#8a7a50;justify-content:flex-end')
  return card(sv,h,c)
def c4f(s):
  i='kq';a,b,c,f,rm=ERA[0];sv=stage(i,a,b,c,FL)+marq('ХОХМА',330,20,.62,24,i,'#c4322c')+box(100,146,398,398,i,1)+comic(562,540,.66,i,7,5)+crowd(i,rm,5)+ha(48,250,30,-14,'#ffe27a','ха!')+ha(52,380,36,10,'#fff6e2','хи!')+ha(48,506,30,-10,'#ffe27a','хо!')
  return card(sv,f'<div style="position:absolute;left:122px;top:168px;width:354px;height:354px">{QRB(s,354)}</div>'+T(100,553,398,34,'Микрофон включён. Какой год?','font-weight:600;font-size:26px;color:#ffe7a8;text-shadow:0 2px 3px #000'),c)
async def go4():
  f=lambda t:next(s for s in S9 if s['title'].startswith(t))
  X=[f(t) for t in('Всё хорошо','Я одессит','Канатчикова','Тридцать','Я на тебе','Dancing','Skibidi')]
  H='<div class="r">'+''.join(f'<div class="w">{c}</div>' for c in [c4f(X[0])]+[c4b(s) for s in X])+'</div>'
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=await b.new_page(viewport={'width':550,'height':600},device_scale_factor=2.6)
    await pg.set_content(f'<meta charset=utf-8><style>{FN+JF+CSS+JCSS}body{{background:#ebe7df;margin:0;padding:4mm}}.r{{display:grid;grid-template-columns:repeat(2,66mm);gap:4mm}}.w{{position:relative;width:66mm;height:66mm;border-radius:4mm;overflow:hidden;box-shadow:0 1mm 3mm rgba(0,0,0,.25)}}</style>{H}')
    await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(700);print(await pg.evaluate(CHKJ));await pg.screenshot(path='/tmp/v4.png',full_page=True);await b.close()
if __name__=='__main__': asyncio.run(go4())
