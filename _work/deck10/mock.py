import sys,math,random,asyncio,html
sys.path.insert(0,'/home/claude/hitstar-rus/_tools')
from cardsjoke import JF,gr,rg,mix,GOLD,pw,tt,fit,wrap,ROOT
import base64
from playwright.async_api import async_playwright
fx=lambda n,f,w=400:''.join(f'@font-face{{font-family:{n};font-weight:{w};src:url(data:font/woff2;base64,{base64.b64encode(open(f"{ROOT}/_tools/fonts/{q}.woff2","rb").read()).decode()}) format("woff2");unicode-range:{r}}}' for q,r in f)
CY='U+0400-052F,U+2116';LA='U+0000-00FF,U+2013-201E'
FF=JF+fx('lime',[('limelight',LA)])+fx('yes',[('yeseva-cyrillic',CY),('yeseva-latin',LA)])+fx('russo',[('russo-one','U+0000-052F')])+fx('paci',[('pacifico-cyrillic',CY),('pacifico-latin',LA)])
import qrcode
def qr(x,y,w,col='#14110f'):
  q=qrcode.QRCode(border=0,error_correction=qrcode.constants.ERROR_CORRECT_M);q.add_data('https://vinograddd.github.io/hitstar-rus/?c=12345678');q.make();m=q.get_matrix();k=w/len(m)
  return f'<path d="'+''.join(f'M{x+c*k:.2f} {y+r*k:.2f}h{k+.15:.2f}v{k+.15:.2f}h-{k+.15:.2f}z' for r,R in enumerate(m) for c,v in enumerate(R) if v)+f'" fill="{col}"/>'
def T(t,x,y,z,f='Oswald',c='#fff',w=700,ex='',mw=0,ls=0,a='middle'):
  if mw: z=min(z,mw/(pw(t)+.001)*1.0)
  return f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="{f}" font-weight="{w}" font-size="{z:.1f}" letter-spacing="{ls}" fill="{c}" {ex}>{html.escape(t)}</text>'
def title(t,cx,cy,w,h,c,a=70,b=36):
  z,q=tt({'title':t},w,h,a,b);L=q.split('<br>');n=len(L)
  return ''.join(f'<text x="{cx}" y="{cy+(i-(n-1)/2)*z*1.08+z*.36:.1f}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="{z}" fill="{c}">{l}</text>' for i,l in enumerate(L))
def card(b,i): return f'<svg viewBox="0 0 660 660" width="470" height="470" style="border-radius:26px;box-shadow:0 10px 24px rgba(0,0,0,.55)"><defs><clipPath id="cc{i}"><rect width="660" height="660"/></clipPath></defs><g clip-path="url(#cc{i})">{b}</g></svg>'
# ---------- 1. туристические плакаты
def rays(cx,cy,c,n=18,o=.2): return ''.join(f'<path d="M{cx} {cy}L{cx+1000*math.cos(math.radians(a)):.0f} {cy+1000*math.sin(math.radians(a)):.0f}L{cx+1000*math.cos(math.radians(a+180/n)):.0f} {cy+1000*math.sin(math.radians(a+180/n)):.0f}z" fill="{c}" opacity="{o}"/>' for a in [k*360/n for k in range(n)])
def ny(i):
  o=f'<defs>{gr("ny"+i,[(0,"#0e2b3f"),(.55,"#1f6a74"),(1,"#f2b45c")])}</defs><rect width="660" height="660" fill="url(#ny{i})"/>'+rays(330,430,'#ffe2a0',20,.16)
  for c,B in (('#17465a',[(0,360,70),(62,300,60),(118,390,60),(478,330,62),(536,372,58),(590,290,80)]),('#0c2a3a',[(-10,430,82),(68,392,70),(150,452,70),(440,440,72),(506,400,76),(580,450,90)])):
    for x,y,w in B:
      o+=f'<path d="M{x} 700V{y+34}h{w*.16}V{y+16}h{w*.16}V{y}h{w*.36}v16h{w*.16}v18h{w*.16}V700z" fill="{c}"/>'+''.join(f'<rect x="{x+w*.2+q*w*.17:.0f}" y="{y+50}" width="{w*.07:.0f}" height="230" fill="#ffcf72" opacity=".32"/>' for q in range(4))
  # центральная башня ар-деко
  o+='<path d="M262 700V470H276V400H292V350H306V322Q306 290 330 262Q354 290 354 322V350H368V400H384V470H398V700z" fill="#081c28"/><path d="M327 266L330 176L333 266z" fill="#081c28"/>'
  o+=''.join(f'<path d="M{330-r} {330+k*7}A{r} {r} 0 0 1 {330+r} {330+k*7}" fill="none" stroke="#ffcf72" stroke-width="3.500"/>' for k,r in enumerate((8,14,20)))
  o+=''.join(f'<rect x="{282+q*17}" y="410" width="6" height="250" fill="#ffcf72" opacity=".75"/>' for q in range(6)); return o
def paris(i):
  o=f'<defs>{gr("pa"+i,[(0,"#ef6a4c"),(.6,"#f9b85f"),(1,"#fbe3a6")])}</defs><rect width="660" height="660" fill="url(#pa{i})"/><circle cx="450" cy="318" r="66" fill="#fff3c9"/>'
  o+='<path d="M0 420Q120 380 240 410T470 392T660 410V660H0z" fill="#c8452f"/>'
  t='#3a1730'
  o+=f'<g transform="translate(180 454) scale(.62) translate(-235 -640)"><g fill="{t}"><path d="M172 640Q206 560 214 470L224 360L232 236L238 236L246 360L256 470Q264 560 298 640H266Q254 588 235 588T204 640z"/><rect x="198" y="528" width="74" height="13"/><rect x="211" y="444" width="48" height="11"/><rect x="226" y="236" width="18" height="10"/><path d="M233 238L235 196L237 238z"/></g><g stroke="#fbb665" stroke-width="2.600" opacity=".7" fill="none">'+''.join(f'<path d="M{217-k*1.2:.0f} {470+k*0+j*18}L{253+j*1.6:.0f} {488+j*18}M{253+j*1.2:.0f} {470+j*18}L{217-j*1.6:.0f} {488+j*18}"/>' for k in (0,) for j in range(3))+''.join(f'<path d="M{225-j*.6:.0f} {380+j*16}L{245+j*.8:.0f} {394+j*16}M{245+j*.6:.0f} {380+j*16}L{225-j*.8:.0f} {394+j*16}"/>' for j in range(4))+'</g></g><g transform="translate(0 -196)">'
  # крыши и зонтик кафе
  o+=f'<path d="M330 660V560H372V536H396V560H470V520H500V546H560V560H660V660z" fill="{t}"/>'+''.join(f'<rect x="{x}" y="582" width="16" height="26" fill="#ffd98a"/>' for x in(348,384,420,486,522,574,610))+'</g>'
  return o
def miami(i):
  o=f'<defs>{gr("mi"+i,[(0,"#2a1065"),(.42,"#c22d8f"),(.72,"#ff8a5c"),(1,"#ffd36b")])}{gr("ms"+i,[(0,"#fff08a"),(1,"#ff4f8b")])}<clipPath id="mk{i}">'+''.join(f'<rect x="0" y="{y}" width="660" height="{h}"/>' for y,h in((200,150),(357,26),(392,22),(424,18),(453,14)))+f'</clipPath></defs><rect width="660" height="660" fill="url(#mi{i})"/><circle cx="330" cy="360" r="150" fill="url(#ms{i})" clip-path="url(#mk{i})"/><rect y="478" width="660" height="190" fill="#23114e"/>'
  r=random.Random(4);o+=''.join(f'<path d="M{330-w/2+r.uniform(-12,12):.0f} {y}h{w:.0f}" stroke="#ff7fb0" stroke-width="4" stroke-linecap="round" opacity=".7"/>' for y,w in((492,250),(508,200),(526,236),(546,150),(568,190),(594,110)))
  def palm(x,y,k,m):
    s=f'<g transform="translate({x} {y}) scale({k*m} {k})" fill="#0d0626"><path d="M-9 0Q14 -150 58 -262L70 -256Q34 -140 14 0z"/>'
    for a in(-160,-128,-88,-46,-12,20): s+=f'<path transform="translate(64 -260) rotate({a})" d="M0 0Q56 -34 128 6Q100 2 92 14Q74 0 66 14Q50 -2 40 12Q24 -2 0 0z"/>'
    return s+'</g>'
  return o+palm(60,640,1.5,1)+palm(610,650,1.25,-1)
def seoul(i):
  o=f'<defs>{gr("se"+i,[(0,"#08143a"),(.55,"#2737a8"),(1,"#19c3d6")])}</defs><rect width="660" height="660" fill="url(#se{i})"/>'
  r=random.Random(9);o+=''.join(f'<circle cx="{r.uniform(0,660):.0f}" cy="{r.uniform(150,380):.0f}" r="{r.uniform(1,2.6):.1f}" fill="#fff" opacity=".7"/>' for _ in range(40))
  o+='<path d="M0 560Q170 440 330 500T660 470V660H0z" fill="#122a7c"/><g fill="#060d2b"><path d="M318 500L324 330H336L342 500z"/><path d="M292 330H368L358 296H302z"/><rect x="306" y="284" width="48" height="12"/><path d="M325 284L330 190L335 284z"/></g><rect x="298" y="306" width="64" height="8" fill="#ff4fa3"/><circle cx="330" cy="190" r="5" fill="#ff4fa3"/>'
  o+='<g transform="translate(0 -206)">'
  for k in range(15):
    x=k*46-10;h=r.randint(60,150)
    if 270<x<380: h=44
    o+=f'<rect x="{x}" y="{660-h}" width="42" height="{h}" fill="#050a22"/>'+''.join(f'<rect x="{x+6+a*11}" y="{660-h+10+b*16}" width="6" height="8" fill="{r.choice(["#ffd84d","#ff4fa3","#3df2ff","#ffffff"])}" opacity="{r.choice([.25,.9,.9])}"/>' for a in range(3) for b in range(h//16-1))
  return o+'</g>'
def poster(bg,i,y,a,t,city,ink,paper,sh):
  A=a.upper();fr=f'<rect x="9" y="9" width="642" height="642" fill="none" stroke="{paper}" stroke-width="20"/><rect x="28" y="28" width="604" height="604" fill="none" stroke="{paper}" stroke-width="3"/>'
  return bg+f'<g font-size="150">'+T(str(y),334,170,150,'dela',sh,400)+T(str(y),330,164,150,'dela',paper,400)+f'</g><rect y="452" width="660" height="208" fill="{paper}"/>'+T(A,330,500,44,'Oswald',sh,700,'',560,1)+title(t,330,566,590,104,ink,68,34)+fr+f'<rect x="250" y="186" width="160" height="34" rx="17" fill="{sh}"/>'+T(city,330,211,23,'Oswald',paper,600,'',0,3)
def globe(cx,cy,r,a,b,l,i):
  o=f'<defs>{rg("gl"+i,[(0,a,1),(1,b,1)],.36,.32,.85)}<clipPath id="gc{i}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath></defs><circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#gl{i})"/><g clip-path="url(#gc{i})"><g transform="translate({cx-100*r/100} {cy-r}) scale({r/100})" fill="{l}"><path d="M20 34Q34 14 60 16Q78 20 74 34Q62 38 60 52Q50 62 42 58Q30 56 20 34zM58 74Q74 66 86 80Q92 96 80 114Q74 136 66 150Q58 140 60 118Q50 92 58 74zM106 26Q128 14 156 24Q184 36 196 60Q184 74 170 70Q160 84 148 76Q140 64 126 62Q112 60 104 48Q100 36 106 26zM104 74Q124 66 142 80Q152 90 142 104Q138 126 126 140Q116 128 116 110Q98 100 104 74zM166 118Q182 110 192 122Q188 138 172 136Q162 130 166 118z"/></g><g fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="2"><ellipse cx="{cx}" cy="{cy}" rx="{r*.45}" ry="{r}"/><ellipse cx="{cx}" cy="{cy}" rx="{r*.8}" ry="{r}"/><path d="M{cx-r} {cy}H{cx+r}M{cx-r} {cy-r*.5}H{cx+r}M{cx-r} {cy+r*.5}H{cx+r}"/></g></g>'
  return o
def front1(i):
  o=f'<defs>{gr("f1"+i,[(0,"#134a63"),(1,"#2aa198")])}</defs><rect width="660" height="660" fill="url(#f1{i})"/>'+rays(330,360,'#fff',22,.09)+globe(330,372,268,'#58c6d8','#0d4f79','#f3c15a','a'+i)
  o+='<rect x="146" y="170" width="368" height="368" rx="18" fill="#f8ecd0" stroke="#7a2417" stroke-width="7"/>'+qr(171,195,318,'#1b1512')
  o+='<path d="M14 14H646V132H14z" fill="#e2502f"/>'+T('МИРОВЫЕ ХИТЫ',330,104,74,'Oswald','#f8ecd0',700,'',0,5)
  o+='<g transform="translate(560 214) rotate(-24)" fill="#f8ecd0" stroke="#7a2417" stroke-width="3"><path d="M-62 0Q-20 -14 44 -9Q66 0 44 9Q-20 14 -62 0z"/><path d="M-8 -6L-34 -52H-18L22 -8zM-8 6L-34 52H-18L22 8z"/><path d="M-54 -2L-70 -22H-58L-38 -4z"/></g><path d="M30 610Q250 640 500 262" fill="none" stroke="#f8ecd0" stroke-width="5" stroke-dasharray="4 16" stroke-linecap="round" opacity="0"/>'
  o+='<rect x="190" y="560" width="280" height="54" rx="27" fill="#7a2417"/>'+T('100 ЛЕТ',330,600,38,'Oswald','#f3c15a',700,'',0,6)
  return o+'<rect x="9" y="9" width="642" height="642" fill="none" stroke="#f8ecd0" stroke-width="20"/>'
# ---------- 2. шкала радиоприёмника
CIT=[['ПАРИЖ','РИМ','ЛОНДОН','ВЕНА'],['НЬЮ-ЙОРК','ГАВАНА','МИЛАН'],['МОСКВА','ТОКИО','БЕРЛИН','РИО']]
def grain(i,c,d): return f'<defs><filter id="gn{i}" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".006 .16" numOctaves="4" seed="7"/><feColorMatrix values="0 0 0 0 {int(d[1:3],16)/255:.2f} 0 0 0 0 {int(d[3:5],16)/255:.2f} 0 0 0 0 {int(d[5:7],16)/255:.2f} 0 0 0 2.6 -1"/></filter></defs><rect width="660" height="660" fill="{c}"/><rect width="660" height="660" filter="url(#gn{i})" opacity=".8"/>'
def knob(x,y,r,i,c1='#4a2f1c',c2='#120a06'):
  return f'<defs>{rg("kn"+i,[(0,c1,1),(1,c2,1)],.35,.3,.8)}{gr("kg"+i,GOLD)}</defs><circle cx="{x}" cy="{y+7}" r="{r+3}" fill="#000" opacity=".5"/><circle cx="{x}" cy="{y}" r="{r}" fill="url(#kg{i})"/><circle cx="{x}" cy="{y}" r="{r-7}" fill="url(#kn{i})"/>'+''.join(f'<path d="M{x+(r-9)*math.cos(math.radians(a)):.1f} {y+(r-9)*math.sin(math.radians(a)):.1f}L{x+(r-19)*math.cos(math.radians(a)):.1f} {y+(r-19)*math.sin(math.radians(a)):.1f}" stroke="#000" stroke-opacity=".55" stroke-width="3"/>' for a in range(0,360,15))+f'<path d="M{x} {y-r+16}V{y-r*.35}" stroke="#ffe7ae" stroke-width="6" stroke-linecap="round"/>'
def scale(x,y,w,h,i,g1,g2,ink,needle,cities):
  o=f'<defs>{rg("sg"+i,[(0,g1,1),(1,g2,1)],.5,.45,.75)}{gr("sb"+i,GOLD)}{gr("sh"+i,[(0,"#ffffff"),(1,"#ffffff")])}</defs><rect x="{x-12}" y="{y-12}" width="{w+24}" height="{h+24}" rx="20" fill="url(#sb{i})"/><rect x="{x-4}" y="{y-4}" width="{w+8}" height="{h+8}" rx="14" fill="#160d08"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="11" fill="url(#sg{i})"/>'
  for yy,L,k in cities:
    n=len(L);o+=''.join(T(t,x+w*(q+.5)/n,yy,23,'Oswald',ink,600,f'opacity="{k}"',0,1.5) for q,t in enumerate(L))
  return o
def ticks(x,w,y,ink,n=44,u=1): return ''.join(f'<path d="M{x+18+q*(w-36)/n:.1f} {y}v{u*(18 if q%4==0 else 9)}" stroke="{ink}" stroke-width="{3 if q%4==0 else 2}" opacity=".8"/>' for q in range(n+1))
def back2(i,y,a,t,wood,g1,g2,ink,yc,needle,nx,cl,cd,kn):
  o=wood+scale(38,38,584,296,i,g1,g2,ink,needle,[(74,CIT[0],.8),(322,CIT[2],.8)])+ticks(38,584,90,ink)+ticks(38,584,292,ink,44,-1)
  o+=f'<path d="M{nx} 48V324" stroke="{needle}" stroke-width="7"/><path d="M{nx} 48V324" stroke="#fff" stroke-width="2" opacity=".6"/>'
  o+=T(str(y),330,246,164,'dela',yc,400,f'stroke="{g1}" stroke-width="14" stroke-linejoin="round" style="paint-order:stroke"')
  o+=f'<rect x="38" y="366" width="584" height="204" rx="14" fill="{cl}"/><g opacity=".5">'+''.join(f'<path d="M38 {v}H622" stroke="{cd}" stroke-width="2"/>' for v in range(374,568,8))+''.join(f'<path d="M{v} 366V570" stroke="{cd}" stroke-width="2"/>' for v in range(46,620,8))+f'</g><rect x="58" y="380" width="544" height="176" rx="10" fill="#fff6df" stroke="{cd}" stroke-width="4"/>'
  o+=T(a.upper(),330,428,42,'Oswald','#9c1f17',700,'',510,1)+title(t,330,494,520,104,'#17120e',66,34)
  return o+knob(76,614,34,'l'+i,*kn)+knob(584,614,34,'r'+i,*kn)+''.join(f'<rect x="{188+q*74}" y="594" width="62" height="38" rx="6" fill="#f3e4bf" stroke="#000" stroke-opacity=".5" stroke-width="3"/>'+T(z,219+q*74,621,22,'Oswald','#2a1a10',700) for q,z in enumerate(('ДВ','СВ','КВ','УКВ')))
def front2(i):
  o=grain('f'+i,'#7a3d1a','#2c1206')+scale(38,34,584,118,'f'+i,'#ffe9a8','#e09a2c','#5b2308','#d8261c',[])+ticks(38,584,40,'#5b2308')
  o+=T('МИРОВЫЕ ХИТЫ',330,126,66,'Oswald','#4a1606',700,'',0,4)+'<path d="M560 36V150" stroke="#d8261c" stroke-width="6"/>'
  o+='<rect x="38" y="178" width="584" height="402" rx="16" fill="#d9b779"/><g opacity=".55">'+''.join(f'<path d="M38 {v}H622" stroke="#8a6428" stroke-width="2.500"/>' for v in range(186,580,8))+''.join(f'<path d="M{v} 178V580" stroke="#8a6428" stroke-width="2.500"/>' for v in range(46,620,8))+'</g>'
  o+='<rect x="142" y="191" width="376" height="376" rx="16" fill="#fff6df" stroke="#5b2308" stroke-width="6"/>'+qr(168,217,324)
  return o+knob(82,616,32,'a'+i)+knob(578,616,32,'b'+i)+T('100 ЛЕТ В ЭФИРЕ',330,630,38,'Oswald','#ffe3a0',700,'',0,3)
# ---------- 3. носители: от граммофонной пластинки до телефона
def disc(i,R,c,g,st=6): return f'<defs>{rg("dc"+i,[(0,g,1),(1,c,1)],.5,.5,.6)}</defs><circle cx="330" cy="330" r="{R}" fill="{c}"/>'+''.join(f'<circle cx="330" cy="330" r="{r}" fill="none" stroke="#fff" stroke-opacity="{.05+.09*((r//st)%3==0)}" stroke-width="1.600"/>' for r in range(250,R,st))+''.join(f'<path d="M330 330L{330+520*math.cos(math.radians(a-w)):.0f} {330+520*math.sin(math.radians(a-w)):.0f}L{330+520*math.cos(math.radians(a+w)):.0f} {330+520*math.sin(math.radians(a+w)):.0f}z" fill="#fff" opacity=".08"/>' for a,w in((-45,9),(-45,4),(135,9),(135,4)))
def back3a(i,y,a,t):
  o='<rect width="660" height="660" fill="#b48a55"/>'+rays(330,330,'#5f3a16',30,.14)+disc(i,452,'#161210','#2a2320')
  o+=f'<defs>{gr("la"+i,GOLD)}</defs><circle cx="330" cy="330" r="286" fill="#7c1518"/><circle cx="330" cy="330" r="274" fill="none" stroke="url(#la{i})" stroke-width="5"/><circle cx="330" cy="330" r="262" fill="none" stroke="url(#la{i})" stroke-width="2"/>'
  o+=T(str(y),330,232,136,'lime','#f4cf74',400)+'<path d="M120 262H540" stroke="#f4cf74" stroke-width="3"/>'+T(a.upper(),330,316,44,'Oswald','#ffe9b8',700,'',480,1)+title(t,330,400,470,120,'#fff',66,34)+T('78 ОБ/МИН',330,506,24,'Oswald','#f4cf74',600,'',0,3)
  return o+'<circle cx="330" cy="344" r="0" fill="#000"/>'
def back3b(i,y,a,t):
  o='<rect width="660" height="660" fill="#f2a33a"/>'+''.join(f'<circle cx="{x}" cy="{yy}" r="{r}" fill="{c}"/>' for x,yy,r,c in((40,60,150,'#e2562c'),(640,620,190,'#1f8a8c'),(640,40,90,'#fbe2a4'),(20,640,100,'#7a2448')))+disc(i,350,'#15131a','#2a2733')
  o+='<circle cx="330" cy="330" r="272" fill="#fbe2a4"/><path d="M58 330A272 272 0 0 1 602 330z" fill="#e2562c"/><path d="M82 330h496" stroke="#fbe2a4" stroke-width="8"/>'
  o+=T(str(y),330,246,140,'dela','#fbe2a4',400,'stroke="#7a2448" stroke-width="12" stroke-linejoin="round" style="paint-order:stroke"')+T(a.upper(),330,304,40,'Oswald','#fff',700,'',500,1)+title(t,330,400,490,118,'#2a1420',66,34)+T('45 ОБ/МИН · СТЕРЕО',330,508,23,'Oswald','#7a2448',700,'',0,2)
  return o
def back3c(i,y,a,t):
  st=[(0,'#ff8fd0'),(.2,'#ffe08a'),(.4,'#8dffc4'),(.6,'#7cc7ff'),(.8,'#c79bff'),(1,'#ff8fd0')]
  o=f'<rect width="660" height="660" fill="#10142c"/><foreignObject x="-14" y="-14" width="688" height="688"><div xmlns="http://www.w3.org/1999/xhtml" style="width:688px;height:688px;border-radius:50%;background:conic-gradient(from 20deg,#dfe6ee,#ffb3dd,#ffe9a6,#a8f5d0,#a5d5ff,#d8bcff,#eef2f7,#ffb3dd,#fff0b8,#a8f5d0,#a5d5ff,#d8bcff,#dfe6ee)"></div></foreignObject>'
  o+=''.join(f'<circle cx="330" cy="330" r="{r}" fill="none" stroke="#fff" stroke-opacity=".22" stroke-width="1.500"/>' for r in range(292,342,7))+'<circle cx="330" cy="330" r="284" fill="#f4f6fb"/><path d="M46 330A284 284 0 0 1 614 330z" fill="#2430a8"/>'
  o+=T(str(y),330,246,140,'russo','#fff',400)+T(a.upper(),330,308,42,'Oswald','#ffe14d',700,'',510,1)+title(t,330,402,500,118,'#11163a',66,34)+T('COMPACT · 1:36',330,512,22,'Oswald','#5a63a8',600,'',0,2)
  return o
def back3d(i,y,a,t):
  o=f'<defs>{gr("ph"+i,[(0,"#ff5f8f"),(.5,"#8a4dff"),(1,"#1ec8ff")],1,1)}{gr("pw"+i,[(0,"#241348"),(1,"#0b1230")])}</defs><rect width="660" height="660" fill="url(#ph{i})"/><rect x="62" y="-40" width="536" height="760" rx="60" fill="#0a0a12"/><rect x="78" y="-40" width="504" height="760" rx="46" fill="url(#pw{i})"/>'
  r=random.Random(3);o+=''.join(f'<rect x="{104+q*15.3:.1f}" y="{136-h:.0f}" width="9" height="{2*h:.0f}" rx="4.500" fill="{"#ff7fb6" if q<17 else "#6a6f9a"}" opacity=".55"/>' for q in range(30) for h in [r.uniform(14,78)*(1-abs(q-15)/26)])
  o+=T(str(y),330,186,138,'russo','#fff',400,'stroke="#1a1038" stroke-width="16" stroke-linejoin="round" style="paint-order:stroke"')+T(a.upper(),330,280,44,'Oswald','#ff9cc7',700,'',470,1)+title(t,330,374,470,130,'#fff',68,34)
  o+='<path d="M112 490H548" stroke="#4c4f7c" stroke-width="8" stroke-linecap="round"/><path d="M112 490H340" stroke="#ff7fb6" stroke-width="8" stroke-linecap="round"/><circle cx="340" cy="490" r="13" fill="#fff"/><circle cx="330" cy="580" r="46" fill="#fff"/><path d="M316 556L354 580L316 604z" fill="#1a1038"/><path d="M196 580L230 558V602zM190 558h7v44h-7zM464 580L430 558V602zM463 558h7v44h-7z" fill="#fff"/>'
  return o
def front3(i):
  o='<rect width="660" height="660" fill="#141726"/>'+rays(330,330,'#3b4aa0',26,.28)+disc('f'+i,322,'#0d0d13','#23232d')+''.join(f'<circle cx="330" cy="330" r="{r}" fill="none" stroke="{c}" stroke-width="9"/>' for r,c in((308,'#7c1518'),(297,'#f2a33a'),(286,'#1f8a8c'),(275,'#8a4dff')))
  o+='<rect x="146" y="146" width="368" height="368" rx="18" fill="#fff8e6"/>'+qr(171,171,318)
  for yy,t,z in((14,'МИРОВЫЕ ХИТЫ',66),(568,'100 ЛЕТ НА ПЛАСТИНКАХ',44)): o+=f'<rect x="0" y="{yy}" width="660" height="{88 if yy<99 else 74}" fill="#f2a33a"/>'+T(t,330,yy+(67 if yy<99 else 53),z,'Oswald','#141726',700,'',0,4)
  return o
S=[(1937,'The Andrews Sisters','Bei Mir Bist Du Schön'),(1969,'Joe Dassin','Les Champs-Élysées'),(1989,'Kaoma','Lambada'),(2012,'PSY','Gangnam Style')]
w=lambda i,c,d:grain(i,c,d)
rows=[('1. «Вокруг света» — у каждой эпохи свой город',[front1('a'),poster(ny('b'),'b',*S[0],'НЬЮ-ЙОРК','#10202b','#f7e6bd','#a33a1c'),poster(paris('c'),'c',*S[1],'ПАРИЖ','#3a1730','#fff0cc','#b03524'),poster(miami('d'),'d',*S[2],'МАЙАМИ','#23114e','#ffe9f2','#7d1a77'),poster(seoul('e'),'e',*S[3],'СЕУЛ','#08143a','#e9fbff','#c51f78')]),
('2. «Радиоприёмник» — весь мир на одной шкале',[front2('a'),back2('g',*S[0],w('g','#6b3216','#260f05'),'#ffe7a0','#d98a24','#5b2308','#4a1606','#d8261c',470,'#c9a263','#7a5520',('#4a2f1c','#120a06')),back2('h',*S[1],w('h','#b9803f','#6e431a'),'#f3ffd2','#8fc06a','#1d4a22','#123d1c','#e2401f',210,'#efe3c4','#a8946a',('#f2ead6','#a59a80')),back2('j',*S[2],'<rect width="660" height="660" fill="#23262c"/><path d="M0 0H660V8H0z" fill="#e0287d"/>','#ffd0e6','#d3297f','#4a0b2c','#4d0a30','#19e0ff',430,'#3a3f48','#15171b',('#5a606b','#17191d')),back2('k',*S[3],'<rect width="660" height="660" fill="#e8ecf2"/>','#d8fbff','#2bb8ea','#063a5c','#062f4d','#ff3b6b',250,'#cfd6e0','#a9b3c1',('#ffffff','#b6bec9'))]),
('3. «Пластинки» — от граммофона до телефона',[front3('a'),back3a('l',*S[0]),back3b('m',*S[1]),back3c('n',*S[2]),back3d('o',*S[3])])]
if __name__=='__main__':
  h=''.join(f'<h2>{t}</h2><div class="r">'+''.join(card(c,f'{q}{k}') for k,c in enumerate(C))+'</div>' for q,(t,C) in enumerate(rows))
  async def go():
    async with async_playwright() as p:
      b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=await b.new_page(viewport={'width':2540,'height':1760})
      await pg.set_content(f'<meta charset=utf-8><style>{FF}body{{margin:0;background:#2b2f36;padding:14px 30px}}h2{{font:600 40px Oswald;color:#fff;margin:14px 0 12px}}.r{{display:flex;gap:28px}}</style>{h}');await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(900)
      await pg.screenshot(path='/home/claude/out/mirovye-varianty.png',full_page=True);await b.close()
  asyncio.run(go())
