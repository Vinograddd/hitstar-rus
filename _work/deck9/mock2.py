import sys;sys.path.insert(0,'/home/claude/hitstar-rus/_tools')
from cardsjoke import *
FD='/tmp/fnt/node_modules/@fontsource/'
def ff(n,p,w=400): return ''.join(f'@font-face{{font-family:{n};font-weight:{w};src:url(data:font/woff2;base64,{base64.b64encode(open(f"{FD}{p}/files/{p}-{u}-{w}-normal.woff2","rb").read()).decode()}) format("woff2");unicode-range:{r}}}' for u,r in(('cyrillic',CY),('latin',LA)))
FN=ff('oi','oi')+ff('mono','pt-mono')+ff('hand2','marck-script')+ff('play','playfair-display',900)+ff('rmo','rubik-mono-one')+ff('oran','oranienbaum')
QRB=lambda s,px:qr(s['code'],37).replace('37mm',f'{px}px')
def T(x,y,w,h,s,st): return f'<div class="t" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{st}"><span>{s}</span></div>'
def card(svg,h='',bg='#fff'): return f'<div class="c" style="background:{bg}"><div class="p j"><svg viewBox="0 0 660 660">{svg}</svg>{h}</div></div>'
def tt(s,w,h,a,b,lh=1.1):
  z=fit('«'+s['title']+'»',w,h,a,b)
  T0='«'+s['title']+'»';n=len(wrap(T0,z,w));q=w   # строки поровну, без одинокого слова внизу
  while q>40 and len(wrap(T0,z,q-6))==n and max(pw(l) for l in wrap(T0,z,q-6))*z<=w: q-=6
  return z,'<br>'.join(html.escape(l) for l in wrap(T0,z,q))
D='#23140f'
# ---------- 1. «Рот до ушей»
MO='M42 240Q40 210 74 212Q330 238 586 212Q620 210 618 240C612 470 500 634 330 634S48 470 42 240z'
def eyes(kind):
  e=''
  arc=lambda x,s=1:f'<path d="M{x-62} 176Q{x} 92 {x+62} 176" fill="none" stroke="{D}" stroke-width="20" stroke-linecap="round"/>'
  if kind=='q': return arc(150)+arc(510)
  if kind=='old': # монокль и усы
    return arc(150)+f'<circle cx="510" cy="142" r="52" fill="#fff" stroke="{D}" stroke-width="12"/><circle cx="500" cy="148" r="19" fill="{D}"/><circle cx="507" cy="141" r="6" fill="#fff"/><circle cx="510" cy="142" r="66" fill="none" stroke="#ffd25a" stroke-width="10"/><path d="M574 160Q620 200 610 300" fill="none" stroke="#ffd25a" stroke-width="6"/>'
  if kind=='90': # прищур и брови
    return ''.join(f'<ellipse cx="{x}" cy="152" rx="50" ry="36" fill="#fff" stroke="{D}" stroke-width="12"/><circle cx="{x+8}" cy="156" r="18" fill="{D}"/><circle cx="{x+15}" cy="149" r="6" fill="#fff"/>' for x in(150,510))+f'<path d="M84 122L212 146M576 122L448 146" stroke="{D}" stroke-width="28" stroke-linecap="round"/>'
def nose(c,d): return f'<path d="M300 200Q276 214 288 186Q296 128 330 122Q364 128 372 186Q384 214 360 200" fill="{c}" stroke="{D}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/><path d="M318 150q3 -12 12 -14" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round" opacity=".7"/>'
def mouth(year,gold=-1,ton='#ff6f7d',qrm=0):
  o=f'<clipPath id="mo{year}"><path d="{MO}"/></clipPath><path d="{MO}" fill="#6d0f1e"/><g clip-path="url(#mo{year})">'
  if qrm: return o+f'<path d="M120 690Q100 560 330 572T540 690z" fill="{ton}"/></g><path d="{MO}" fill="none" stroke="{D}" stroke-width="14" stroke-linejoin="round"/>'
  o+=f'<path d="M20 640Q30 398 200 402Q290 404 330 424Q370 404 460 402Q630 398 640 640V680H20z" fill="{ton}" stroke="#4a0813" stroke-width="7"/>'
  for i in range(4):
    x=72+i*130;y=[196,206,206,196][i];g=i==gold
    o+=f'<path d="M{x} {y}H{x+126}V{y+152}Q{x+126} {y+180} {x+98} {y+180}H{x+28}Q{x} {y+180} {x} {y+152}z" fill="{"#ffcf3a" if g else "#fffdf4"}" stroke="#4a0813" stroke-width="7"/>'+(f'<path d="M{x+16} {y+140}V{y+44}" stroke="#fff3b0" stroke-width="9" stroke-linecap="round"/>' if g else '')
    o+=f'<text x="{x+63}" y="{y+152}" text-anchor="middle" font-family="dela" font-size="132" textLength="104" lengthAdjust="spacingAndGlyphs" fill="{D}">{year[i]}</text>'
  return o+f'</g><path d="{MO}" fill="none" stroke="{D}" stroke-width="14" stroke-linejoin="round"/>'
def d1b(s,kind,bg,lt,gold=-1):
  z,t=tt(s,400,150,64,36);Y=str(s['year'])
  sv=f'<rect width="660" height="660" fill="{bg}"/><circle cx="330" cy="330" r="470" fill="{lt}" opacity=".35"/>'+eyes(kind)+nose(lt,D)+mouth(Y,gold)
  if kind=='old': sv+=f'<path d="M330 200Q262 158 190 190Q134 216 92 172Q98 240 186 238Q280 238 330 214Q380 238 474 238Q562 240 568 172Q526 216 470 190Q398 158 330 200z" fill="{D}"/>'
  h=T(24,16,612,64,html.escape(s['artist']),f'font-weight:700;font-size:{min(50,int(560/pw(s["artist"].upper())))}px;text-transform:uppercase;letter-spacing:.02em;color:{D}')
  h+=T(110,424,440,156,t,f'font-weight:700;font-size:{z}px;color:{D}')+f'<div class="t" style="left:14px;top:618px;width:110px;height:30px;font-weight:600;font-size:22px;color:{D}">№ {s["card"]}</div>'
  return card(sv,h,bg)
def d1f(s):
  bg='#ffc928';sv=f'<rect width="660" height="660" fill="{bg}"/><circle cx="330" cy="330" r="470" fill="#ffdf6b" opacity=".6"/><g transform="translate(0 -62)">{eyes("q")}</g><g transform="translate(66 -58) scale(.8)">{nose("#ffdf6b",D)}</g>'
  m='M22 160Q20 126 58 130Q330 150 602 130Q640 126 638 160C640 430 620 652 330 652S20 430 22 160z'
  sv+=f'<clipPath id="qm"><path d="{m}"/></clipPath><path d="{m}" fill="#6d0f1e"/><g clip-path="url(#qm)"><path d="M90 700Q60 552 330 560T570 700z" fill="#ff6f7d" stroke="#4a0813" stroke-width="7"/></g><rect x="129" y="146" width="402" height="402" rx="26" fill="#fff" stroke="#4a0813" stroke-width="7"/><path d="{m}" fill="none" stroke="{D}" stroke-width="14"/>'
  return card(sv,f'<div style="position:absolute;left:153px;top:170px;width:354px;height:354px">{QRB(s,354)}</div>'+T(170,560,320,70,'ХОХМА',f'font-family:dela;font-size:46px;color:{D}'),bg)
# ---------- 2. Отрывной календарь
def sunf(x,y,r,c,bg): # солнышко-гравюра, хохочет
  o=''.join(f'<path d="M0 {-r*1.18}L{r*.13} {-r*1.62 if i%2 else -r*1.9}L{-r*.13} {-r*1.18}z" transform="rotate({i*22.5})" fill="{c}"/>' for i in range(16))
  return f'<g transform="translate({x} {y})">{o}<circle r="{r}" fill="{bg}" stroke="{c}" stroke-width="5"/><path d="M{-r*.6} {-r*.1}q{r*.22} {-r*.34} {r*.44} 0M{r*.16} {-r*.1}q{r*.22} {-r*.34} {r*.44} 0" fill="none" stroke="{c}" stroke-width="5" stroke-linecap="round"/><path d="M{-r*.62} {r*.16}Q0 {r*.42} {r*.62} {r*.16}Q{r*.5} {r*.78} 0 {r*.78}T{-r*.62} {r*.16}z" fill="{c}"/></g>'
def paper(col='#fbf3df'):
  zig='M0 74'+''.join(f'L{x} {74+(7 if i%2 else -4)}' for i,x in enumerate(range(0,672,11)))
  return f'<rect width="660" height="660" fill="{col}"/><path d="{zig}V0H0z" fill="#b3261e"/><path d="M0 0H660V56H0z" fill="#c62f26"/><g fill="#8d1a14"><circle cx="150" cy="30" r="13"/><circle cx="510" cy="30" r="13"/></g><g fill="#d9c9a4"><circle cx="150" cy="28" r="7"/><circle cx="510" cy="28" r="7"/></g>'
def d2b(s,jl,jr,jb,red=1):
  c='#c4261d' if red else '#1d1a17';k='#1d1a17';z,t=tt(s,590,128,66,38)
  sv=paper()+sunf(330,142,29,c,'#fbf3df')+f'<path d="M30 226H630M30 398H630" stroke="{k}" stroke-width="0"/><path d="M30 588H630" stroke="{k}" stroke-width="3"/><path d="M30 594H630" stroke="{k}" stroke-width="1.500"/><path d="M660 588V660H588z" fill="#8f8674"/><path d="M588 660Q604 632 598 598Q632 604 660 588z" fill="#e9dcbc" stroke="#cbbb93" stroke-width="2"/>'
  h=T(180,8,300,42,'ХОХМА','font-family:dela;font-size:34px;color:#fff7e3')
  h+=T(28,88,220,100,jl,f'font-family:oran;font-size:29px;line-height:1.12;color:{k};text-align:left;justify-content:flex-start')+T(412,88,220,100,jr,f'font-family:oran;font-size:29px;line-height:1.12;color:{k};text-align:right;justify-content:flex-end')
  h+=T(0,172,660,214,s['year'],f'font-family:play;font-weight:900;font-size:232px;line-height:1;letter-spacing:-.02em;font-feature-settings:\'lnum\' 1;color:{c}')
  h+=T(30,398,600,50,html.escape(s['artist']),f'font-weight:600;font-size:{min(42,int(570/pw(s["artist"].upper())))}px;text-transform:uppercase;letter-spacing:.05em;color:{k}')
  h+=T(30,450,600,130,t,f'font-weight:700;font-size:{z}px;color:{c}')+T(30,602,540,44,f'№ {s["card"]} · {jb}',f'font-family:oran;font-size:27px;color:{k};justify-content:flex-start;white-space:nowrap')
  return card(sv,h,'#fbf3df')
def d2f(s):
  k='#1d1a17';sv=paper()+f'<rect x="129" y="146" width="402" height="402" fill="#fff" stroke="{k}" stroke-width="4"/><rect x="121" y="138" width="418" height="418" fill="none" stroke="{k}" stroke-width="1.500"/><path d="M660 588V660H588z" fill="#8f8674"/><path d="M588 660Q604 632 598 598Q632 604 660 588z" fill="#e9dcbc" stroke="#cbbb93" stroke-width="2"/>{sunf(62,226,24,"#c4261d","#fbf3df")}{sunf(598,226,24,"#c4261d","#fbf3df")}'
  side=lambda x,t,r:f'<div class="t" style="left:{x-190}px;top:390px;width:380px;height:40px;transform:rotate({r}deg);font-family:oran;font-size:30px;color:{k}">{t}</div>'
  h=T(180,8,300,42,'ХОХМА','font-family:dela;font-size:34px;color:#fff7e3')+T(30,84,600,48,'Сегодня: день смеха',f'font-family:oran;font-size:42px;color:#c4261d')
  h+=f'<div style="position:absolute;left:153px;top:170px;width:354px;height:354px">{QRB(s,354)}</div>'+side(62,'какой сегодня год?',-90)+side(598,'сорви и угадай',90).replace('390px','390px')
  return card(sv,h+T(30,570,560,76,'Восход солнца: когда проснётесь.<br>Заход: в гости, к 19:00',f'font-family:oran;font-size:30px;line-height:1.15;color:{k}'),'#fbf3df')
# ---------- 3. Справка
def guil(c): return ''.join(f'<path d="M-20 {y}'+''.join(f'q15 {-16 if (i+j)%2 else 16} 30 0' for i in range(24))+f'" fill="none" stroke="{c}" stroke-width="1.600" opacity=".55"/>' for j,y in enumerate(range(20,660,22)))
def rstamp(x,y,r,c,rot=-14,mid='ХОХМА'):
  i=f'{x}{y}';return f'<g transform="translate({x} {y}) rotate({rot})" fill="{c}" opacity=".86"><circle r="{r}" fill="none" stroke="{c}" stroke-width="6"/><circle r="{r-9}" fill="none" stroke="{c}" stroke-width="2"/><circle r="{r*.56:.0f}" fill="none" stroke="{c}" stroke-width="3"/><path id="a{i}" d="M0 {r*.66:.1f}A{r*.66:.1f} {r*.66:.1f} 0 1 1 .1 {r*.66:.1f}" fill="none"/><text font-family="Oswald" font-weight="600" font-size="{r*.225:.0f}" letter-spacing="1.500"><textPath href="#a{i}" startOffset="1%" textLength="{r*4:.0f}">БЮРО ШУТОК И СПРАВОК · ДЛЯ СМЕХА · </textPath></text><text y="{r*.12:.0f}" text-anchor="middle" font-family="dela" font-size="{r*.23:.0f}">{mid}</text></g>'
def frame(bg,g,c): return f'<rect width="660" height="660" fill="{bg}"/>{guil(g)}<rect x="22" y="22" width="616" height="616" fill="{bg}" opacity=".62"/><rect x="22" y="22" width="616" height="616" fill="none" stroke="{c}" stroke-width="7"/><rect x="33" y="33" width="594" height="594" fill="none" stroke="{c}" stroke-width="2"/>'
def d3b(s,bg,g,c,yc,tail):
  k='#22303a';z,t=tt(s,560,136,68,38)
  sv=frame(bg,g,c)+f'<path d="M150 172H600M56 582H250" stroke="{k}" stroke-width="2"/>'+rstamp(538,540,82,'#3a4fb5')+f'<path d="M70 574q20 -46 34 -10t26 -14q4 34 20 6t28 -6q-10 26 14 16t44 -22" fill="none" stroke="#2336a0" stroke-width="5" stroke-linecap="round"/>'
  h=T(40,40,580,62,'СПРАВКА',f'font-family:rmo;font-size:50px;color:{c};letter-spacing:.06em')+T(40,98,580,28,f'№ {s["card"]} · бюро «ХОХМА»',f'font-family:mono;font-size:23px;color:{k}')
  h+=T(56,136,100,38,'Дана:',f'font-family:mono;font-size:25px;color:{k};justify-content:flex-start')+T(150,124,460,50,html.escape(s['artist']),f'font-weight:700;font-size:{min(42,int(440/pw(s["artist"].upper())))}px;text-transform:uppercase;color:{k}')
  h+=T(40,180,580,32,'в том, что песня',f'font-family:mono;font-size:25px;color:{k}')+T(44,212,572,142,t,f'font-weight:700;font-size:{z}px;color:{k}')+T(40,356,580,32,tail,f'font-family:mono;font-size:25px;color:{k}')
  h+=T(44,392,440,120,s['year'],f'font-family:rmo;font-size:124px;line-height:1;letter-spacing:-.04em;color:{yc}')+T(56,588,330,34,'Начальник смеха',f'font-family:mono;font-size:21px;color:{k};justify-content:flex-start')
  return card(sv,h,bg)
def d3f(s):
  bg,g,c,k='#dcebdf','#8fbf9f','#1f6b46','#22303a'
  sv=frame(bg,g,c)+f'<rect x="54" y="150" width="402" height="402" fill="#fff" stroke="{c}" stroke-width="5"/>'+rstamp(540,464,82,'#c4261d',14)
  h=T(40,42,580,62,'ПРОПУСК',f'font-family:rmo;font-size:50px;color:{c};letter-spacing:.06em')+T(40,102,580,36,'в колоду «ХОХМА» · HITSTAR RUS',f'font-family:mono;font-size:24px;color:{k}')
  h+=f'<div style="position:absolute;left:78px;top:174px;width:354px;height:354px">{QRB(s,354)}</div>'+T(464,160,158,210,'Предъ-<br>явитель<br>имеет<br>право<br>громко<br>хохотать',f'font-family:mono;font-size:27px;line-height:1.2;color:{k}')
  return card(sv,h+T(40,562,580,56,'Год назвать устно. Без пропуска не петь!',f'font-family:mono;font-size:22px;color:{k}'),bg)
# ---------- 4. Цирк
def tent(a,b,cx=330,cy=690): return f'<rect width="660" height="660" fill="{a}"/>'+''.join(f'<path d="M{cx} {cy}L{cx+1100*math.cos(math.pi+i*math.pi/18):.0f} {cy+1100*math.sin(math.pi+i*math.pi/18):.0f}L{cx+1100*math.cos(math.pi+(i+.5)*math.pi/18):.0f} {cy+1100*math.sin(math.pi+(i+.5)*math.pi/18):.0f}z" fill="{b}"/>' for i in range(18))
def bulbs(x,y,w,h,n,m): 
  P=[(x+i*w/n,yy) for i in range(n+1) for yy in(y,y+h)]+[(xx,y+i*h/m) for i in range(1,m) for xx in(x,x+w)]
  return ''.join(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="8.500" fill="#fff3b8" stroke="#8a4b12" stroke-width="3"/>' for a,b in P)
def clown(x,y,k): return f'<g transform="translate({x} {y}) scale({k})"><path d="M-70 -34Q-122 -70 -112 -6Q-138 34 -84 44zM70 -34Q122 -70 112 -6Q138 34 84 44z" fill="#ff7a1a" stroke="{D}" stroke-width="7" stroke-linejoin="round"/><ellipse rx="78" ry="82" fill="#ffe3cc" stroke="{D}" stroke-width="7"/><path d="M-30 -74L-10 -142L44 -84z" fill="#1d62b8" stroke="{D}" stroke-width="7" stroke-linejoin="round"/><circle cx="-10" cy="-146" r="13" fill="#ffd23f" stroke="{D}" stroke-width="6"/><path d="M-50 -14Q-34 -46 -16 -14M16 -14Q34 -46 50 -14" fill="none" stroke="{D}" stroke-width="9" stroke-linecap="round"/><path d="M-56 18Q0 40 56 18Q50 72 0 72T-56 18z" fill="#fff" stroke="{D}" stroke-width="6"/><path d="M-42 28Q0 44 42 28Q36 60 0 60T-42 28z" fill="#a5131f"/><circle cy="6" r="21" fill="#e3202c" stroke="{D}" stroke-width="6"/><circle cx="-7" cy="-1" r="6" fill="#fff" opacity=".85"/></g>'
def bow(x,y,k,c): return f'<g transform="translate({x} {y}) scale({k})"><path d="M0 0L-86 -40V40zM0 0L86 -40V40z" fill="{c}" stroke="{D}" stroke-width="7" stroke-linejoin="round"/><circle r="19" fill="{c}" stroke="{D}" stroke-width="7"/></g>'
def d4b(s,a,b,rb,yc,sh):
  z,t=tt(s,376,124,60,34)
  sv=tent(a,b)+f'<rect x="14" y="14" width="632" height="632" rx="20" fill="none" stroke="{sh}" stroke-width="18"/>'+bulbs(14,14,632,632,14,14)
  sv+=f'<path d="M26 92L74 108L56 142L74 176L26 188zM634 92L586 108L604 142L586 176L634 188z" fill="{sh}"/><path d="M56 96Q330 48 604 96V170Q330 122 56 170z" fill="{rb}" stroke="{D}" stroke-width="6" stroke-linejoin="round"/><path id="arc{s["card"]}" d="M60 152Q330 104 600 152" fill="none"/><text font-family="Oswald" font-weight="700" font-size="{min(44,int(480/pw(s["artist"].upper())))}" letter-spacing="1" fill="#fff" text-anchor="middle"><textPath href="#arc{s["card"]}" startOffset="50%">{html.escape(s["artist"].upper())}</textPath></text>'
  yt=lambda dx,dy,e:f'<text x="{330+dx}" y="{352+dy}" text-anchor="middle" font-family="oi" font-size="196" textLength="540" lengthAdjust="spacingAndGlyphs" {e}>{s["year"]}</text>'
  sv+=yt(9,11,f'fill="{sh}" stroke="{sh}" stroke-width="20" stroke-linejoin="round"')+yt(0,0,f'fill="#fff8e6" stroke="#fff8e6" stroke-width="20" stroke-linejoin="round"')+yt(0,0,f'fill="{yc}"')
  sv+=f'<rect x="216" y="430" width="410" height="150" rx="14" fill="#fff8e6" stroke="{D}" stroke-width="7"/>'+clown(116,512,.82)
  h=T(222,438,398,134,t,f'font-weight:700;font-size:{z}px;color:{D}')+T(216,588,410,36,f'№ {s["card"]} · сегодня на арене',f'font-weight:600;font-size:25px;color:#fff8e6;text-shadow:0 2px 0 {sh},0 0 6px {sh},0 0 6px {sh}')
  return card(sv,h,'#fff8e6')
def d4f(s):
  a,b,sh='#fff3d6','#e3202c','#7a0d16'
  sv=tent(a,b)+f'<rect x="14" y="14" width="632" height="632" rx="20" fill="none" stroke="{sh}" stroke-width="18"/>'+bulbs(14,14,632,632,14,14)
  sv+=f'<rect x="116" y="128" width="428" height="428" rx="16" fill="{sh}"/><rect x="129" y="141" width="402" height="402" rx="8" fill="#fff"/>'+clown(86,566,.62)+bow(566,590,.62,'#1d62b8')
  yt=lambda dx,dy,e:f'<text x="{330+dx}" y="{104+dy}" text-anchor="middle" font-family="oi" font-size="78" textLength="450" lengthAdjust="spacingAndGlyphs" {e}>ХОХМА</text>'
  sv+=yt(4,6,f'fill="{sh}" stroke="{sh}" stroke-width="16" stroke-linejoin="round"')+yt(0,0,'fill="#fff8e6" stroke="#fff8e6" stroke-width="14" stroke-linejoin="round"')+yt(0,0,'fill="#1d62b8"')
  return card(sv,f'<div style="position:absolute;left:153px;top:165px;width:354px;height:354px">{QRB(s,354)}</div>'+T(158,568,330,54,'Алле — ап! Какой год?',f'font-weight:700;font-size:31px;white-space:nowrap;color:{D};background:#fff8e6;border:5px solid {D};border-radius:12px;box-sizing:border-box'),a)
async def go():
  f=lambda t:next(s for s in S9 if s['title'].startswith(t))
  A,B,C=f('Всё хорошо'),f('Я на тебе'),f('Skibidi')
  V=[('1. Рот до ушей',[d1f(A),d1b(A,'old','#f2a65a','#ffd29b'),d1b(B,'90','#6fc3e8','#b9e6fa',2)]),
     ('2. Отрывной календарь',[d2f(A),d2b(A,'32 января<br>день смеха','ясно,<br>местами хохот','Долгота дня: до ужина'),d2b(B,'31 июня<br>выходной','без осадков,<br>кроме слёз','Свадьба отменяется',0)]),
     ('3. Справка',[d3f(A),d3b(A,'#f3e8d0','#cdb98c','#7a4a1c','#c4261d','исполнена с выражением в'),d3b(B,'#dfe9f3','#9db9d6','#2a4d7a','#c4261d','исполнена без уважит. причины в')]),
     ('4. Цирк',[d4f(A),d4b(A,'#ffd98a','#f3b23f','#b3261e','#c4261d','#5a1a0e'),d4b(B,'#a9dcf2','#6bbfe4','#7b2a8c','#7b2a8c','#2b1a52')])]
  H=''.join(f'<h2>{n}</h2><div class="r">'+''.join(f'<div class="w">{c}</div>' for c in cs)+'</div>' for n,cs in V)
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=await b.new_page(viewport={'width':806,'height':600},device_scale_factor=2)
    await pg.set_content(f'<meta charset=utf-8><style>{FN+JF+CSS+JCSS}body{{background:#ebe7df;margin:0;padding:5mm 4mm}}h2{{font:700 24px Oswald;margin:0 0 2.5mm 1mm;color:#2a2622}}.r{{display:grid;grid-template-columns:repeat(3,66mm);gap:4mm;margin-bottom:6mm}}.w{{position:relative;width:66mm;height:66mm;border-radius:4mm;overflow:hidden;box-shadow:0 1mm 3mm rgba(0,0,0,.25)}}</style>{H}')
    await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(700);print(await pg.evaluate(CHKJ));await pg.screenshot(path='/tmp/v.png',full_page=True);await b.close()
if __name__=='__main__': asyncio.run(go())
