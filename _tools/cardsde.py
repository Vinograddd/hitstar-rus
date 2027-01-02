# PDF колоды 8 «Deutsch»: карты 66 мм, лицо — почтовая карточка, оборот — открытка с видом Германии своей эпохи (7 видов).
# В одном файле сначала чёрно-белые листы, потом цветные. Шрифты Pacifico и Caveat — свободные (OFL), лежат в _tools/fonts.
# Запуск: python3 _tools/cardsde.py  →  print/hitstar-rus-koloda-8.pdf
# Карта нарисована в поле 660×660 (10 единиц = 1 мм) и уменьшается до 66 мм.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cards80 import *
import html
S8=sorted(json.load(open(ROOT+'/data/songs-8.json'))['songs'],key=lambda s:s['card'])
CY='U+0400-052F,U+2116';LA='U+0000-00FF,U+2013-201E'
DF=''.join(f'@font-face{{font-family:"{n}";src:url(data:font/woff2;base64,{base64.b64encode(open(f"{ROOT}/_tools/fonts/{f}-{u}.woff2","rb").read()).decode()}) format("woff2");unicode-range:{r}}}' for n,f in(('scr','pacifico'),('hand','caveat')) for u,r in(('cyrillic',CY),('latin',LA)))
DCSS='.p{position:absolute;left:0;top:0;width:660px;height:660px;zoom:.3779528;font-family:Oswald;color:#000;overflow:hidden}.p>svg{position:absolute;inset:0;width:660px;height:660px}.t{position:absolute;text-align:center;line-height:1.1;text-wrap:balance;display:flex;align-items:center;justify-content:center}.y{position:absolute;font-family:scr;line-height:1;white-space:nowrap;text-align:center}'
def era(y): return 0 if y<1940 else 1 if y<1960 else 2 if y<1980 else 3 if y<1990 else 4 if y<2000 else 5 if y<2010 else 6
KK='#000'
class Pal:
  """Цвет в цветной версии; в чёрно-белой — белая заливка с чёрным контуром."""
  def __init__(s,col): s.c=col
  def f(s,c,w=4,bw='#fff',ln=None): return f'fill="{c}"'+(f' stroke="{ln}" stroke-width="{w}"' if ln else '') if s.c else f'fill="{bw}" stroke="#000" stroke-width="{w}" stroke-linejoin="round"'
  def s(s,c): return c if s.c else '#000'
  def w(s,c): return c if s.c else '#fff'
_n=[0]
def grad(a,b,v=0,op=''):
  """Линейный градиент; возвращает (описание, ссылку)."""
  _n[0]+=1;i=f'g{_n[0]}';return f'<linearGradient id="{i}" x1="0" y1="0" x2="{1-v}" y2="{v}"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>',f'url(#{i})'
def shadow(x,y,rx,P): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="6" fill="#000" opacity=".28"/>' if P.c else ''
def birds(L,P,c='#fff'): return ''.join(f'<path d="M{x} {y}q{7*k} {-7*k} {12*k} 0q{5*k} {-7*k} {12*k} 0" fill="none" stroke="{P.s(c)}" stroke-width="3" stroke-linecap="round"/>' for x,y,k in L)
def band(x,y,w,P,o=.5): return f'<g fill="#fff" opacity="{o}"><rect x="{x}" y="{y}" width="{w}" height="10" rx="5"/><rect x="{x+w*.18:.0f}" y="{y-10}" width="{w*.5:.0f}" height="12" rx="6"/><rect x="{x+w*.3:.0f}" y="{y+8}" width="{w*.62:.0f}" height="9" rx="4.5"/></g>' if P.c else ''
def tower(x,P):
  if not P.c: g='';a=b='#000';w='#fff';r='#000'
  else: g,a=grad('#f3f6f8','#93a2ac');b='#8496a1';w='#fff';r='#e2352b'
  o=f'<defs>{g}</defs>' if g else ''
  o+=f'<path d="M{x-1.5} 30H{x+1.5}L{x+4.5} 178H{x-4.5}z" fill="{P.s("#fff")}"/>'+''.join(f'<path d="M{x-2-i*.6:.1f} {y}H{x+2+i*.6:.1f}V{y+16}H{x-2-i*.6:.1f}z" fill="{r}"/>' for i,y in enumerate((44,76,108,140)))
  o+=f'<path d="M{x-9} 232L{x-15} 520L{x-20} 607H{x+20}L{x+15} 520L{x+9} 232z" fill="{a}"/><circle cx="{x}" cy="206" r="37" fill="{a}"/><path d="M{x-10} 170H{x+10}L{x+7} 160H{x-7}z" fill="{b}"/>'
  o+=f'<path d="M{x-37} 201H{x+37}M{x-35} 213H{x+35}" stroke="{w if not P.c else "#5f7280"}" stroke-width="{4 if not P.c else 5}"/>'
  if P.c: o+=f'<path d="M{x-35} 201H{x+35}" stroke="#ffe08a" stroke-width="2.4" stroke-dasharray="5 4"/><ellipse cx="{x-13}" cy="187" rx="9" ry="6" fill="#fff" opacity=".9"/><path d="M{x-24} 590H{x+24}V607H{x-24}z" fill="#7f8f99"/>'
  return o
def wheel(x,y,r,P,hub='#eef1f2'): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{P.s("#1d2830")}"/><circle cx="{x}" cy="{y}" r="{r*.52}" fill="{hub if P.c else "#fff"}"/>'+(f'<circle cx="{x}" cy="{y}" r="{r*.2}" fill="#8b979e"/>' if P.c else '')
def trabi(x,y,k,P,b='#86cbd6',d='#4d9fb0'):
  ln=P.s('#1f3039')
  o=f'<g transform="translate({x} {y}) scale({k})">'+shadow(107,93,112,P)
  o+=f'<path d="M8 62C6 44 14 40 40 38L62 10Q66 4 76 4H136Q146 4 152 10L172 36C196 38 206 42 206 62V74H8z" {P.f(b,4,ln=ln)}/>'
  if P.c: o+=f'<path d="M10 60H204V72H10z" fill="{d}"/><path d="M66 9Q70 7 78 7H134Q142 7 147 11" stroke="#fff" stroke-width="3" fill="none" opacity=".7"/>'
  o+=f'<path d="M58 36L74 14H104V36zM112 14H136Q142 14 146 18L160 36H112z" {P.f("#dff2f7",3,ln=ln)}/>'
  if P.c: o+='<path d="M72 34L86 16H94L80 34zM122 34L132 16H138L128 34z" fill="#fff" opacity=".85"/>'
  o+=f'<path d="M8 56H206" stroke="{P.s("#f7f7f2")}" stroke-width="{4 if P.c else 3}"/><path d="M108 38V70M120 46H130" stroke="{ln}" stroke-width="2.4"/><circle cx="17" cy="50" r="7.500" fill="{P.w("#fff3b8")}" stroke="{ln}" stroke-width="3"/><rect x="198" y="44" width="8" height="12" rx="2" fill="{P.s("#e2352b")}"/><rect y="68" width="214" height="7" rx="3" {P.f("#dfe5e8",2,ln=ln)}/>{wheel(52,76,18,P)}{wheel(162,76,18,P)}</g>'
  return o
def block(x,y,w,h,c,d,P,bal=''):
  o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" {P.f(c)}/>'
  if P.c: o+=f'<rect x="{x+w-14}" y="{y}" width="14" height="{h}" fill="{d}"/><rect x="{x-3}" y="{y-5}" width="{w+6}" height="7" fill="{d}"/>'
  n=int((w-24)//22)
  for j in range(int((h-14)//24)):
    for i in range(n):
      lit=(i*7+j*5+x)%6==0
      o+=f'<rect x="{x+9+i*22}" y="{y+12+j*24}" width="13" height="13" fill="{P.s("#ffe9a3" if lit else "#6f93a5")}"/>'
      if P.c and bal and (i+j)%2==0: o+=f'<rect x="{x+7+i*22}" y="{y+25+j*24}" width="17" height="5" fill="{bal}"/>'
  return o
def ground(P,c,d=None): return (f'<path d="M0 606H660V660H0z" fill="{c}"/>'+(f'<path d="M0 606H660V612H0z" fill="{d}"/>' if d else '')) if P.c else '<path d="M0 606H660" stroke="#000" stroke-width="5"/>'
def note(x,y,k,c): return f'<g transform="translate({x} {y}) scale({k})"><path d="M8 40V8L34 2V34" fill="none" stroke="{c}" stroke-width="5"/><path d="M8 12L34 6" stroke="{c}" stroke-width="8"/><ellipse cx="2" cy="41" rx="8" ry="6" fill="{c}"/><ellipse cx="28" cy="35" rx="8" ry="6" fill="{c}"/></g>'
def tree(x,y,r,P,a='#5f9a4a',b='#3f7a3a'): return f'<path d="M{x} {y+r}V{y+r*2:.0f}" stroke="#6b4a2a" stroke-width="{r*.24:.0f}"/><circle cx="{x}" cy="{y}" r="{r}" fill="{b}"/><circle cx="{x-r*.2:.0f}" cy="{y-r*.18:.0f}" r="{r*.76:.0f}" fill="{a}"/>' if P.c else ''
def fir(x,y,h,P,a='#2f6f4a',b='#235a3c'): return f'<path d="M{x} {y-h}L{x-h*.28:.1f} {y}H{x+h*.28:.1f}z" fill="{a}"/><path d="M{x} {y-h}L{x+h*.28:.1f} {y}H{x}z" fill="{b}"/>' if P.c else ''
def waves(y,c,P,w=4): return f'<path d="M-20 {y}q15 -7 30 0'+'t30 0'*23+f'" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>' if P.c else ''
def pick(n,*a): return a[n%len(a)]
# --- виды: рисунок стоит на земле y=606; n — номер карты, от него зависит цвет машины ---
def v0(P,n): # Бранденбургские ворота, старый автомобиль, фонарь
  ln=P.s('#4d2c13');o=''
  if P.c:
    o+=''.join(tree(a,b,r,P,'#a98f4f','#86703a') for a,b,r in((30,548,30),(84,556,26),(250,552,28),(300,560,24)))
    g,a=grad('#f3d7a4','#c08c52');o+=f'<defs>{g}</defs>'
  else: a='#fff'
  G=f'stroke="{ln}" stroke-width="4" stroke-linejoin="round"'
  o+='<g transform="translate(634 606) scale(.72) translate(-654 -606)">'
  if P.c: o+='<path d="M318 606V500H640V606z" fill="#6f4522"/>'+''.join(f'<path d="M{x} 516H{x+38}V606H{x}z" fill="#f7d9a0" opacity=".5"/>' for x in(396,454,512))
  o+=f'<rect x="302" y="466" width="352" height="26" fill="{a}" {G}/><rect x="314" y="492" width="328" height="14" fill="{P.w("#b98650")}" {G}/><path d="M384 466V438H572V466z" fill="{a}" {G}/><path d="M374 438H582" stroke="{ln}" stroke-width="7" stroke-linecap="round"/>'
  o+=''.join(f'<path d="M{x} 506H{x+20}V606H{x}z" fill="{a}" {G}/><path d="M{x-3} 509H{x+23}M{x-3} 603H{x+23}" stroke="{ln}" stroke-width="5"/>' for x in(320,376,434,492,550,616))
  q=P.s('#3f6e58') # квадрига: четыре коня и возница с жезлом
  o+=f'<g fill="{q}">'+''.join(f'<path transform="translate({dx} 0)" d="M432 432V416Q430 402 440 400L446 390Q449 385 455 386L462 388L460 394L453 396Q452 404 460 406H474Q482 408 482 416V432H476V420H444L439 432z"/>' for dx in(-22,0,22))+f'<path d="M500 432Q498 412 514 412H534V432z"/><path d="M512 412V392Q512 384 518 384T524 392V412z"/><circle cx="518" cy="377" r="6"/><path d="M526 394L540 384" stroke="{q}" stroke-width="4"/></g><path d="M541 410V360M534 366H548" stroke="{q}" stroke-width="4"/><circle cx="541" cy="358" r="5" fill="{q}"/><path d="M514 392Q500 384 494 392Q502 398 514 398z" fill="{q}"/></g>'
  o+=ground(P,'#7d5a34','#94703f')+(''.join(f'<path d="M{x} {y}h{w}" stroke="#94703f" stroke-width="3" stroke-linecap="round"/>' for x,y,w in((40,622,40),(110,630,60),(210,620,44),(290,632,30),(20,640,34))) if P.c else '')
  o+=f'<path d="M34 606V478M22 606H46M26 490Q34 482 42 490" stroke="{P.s("#2f2015")}" stroke-width="5" fill="none"/><circle cx="34" cy="468" r="13" {P.f("#fff0b8",4,ln=P.s("#2f2015"))}/>'
  c,d=pick(n,('#8a3226','#611f18'),('#2f5d50','#1e4239'),('#3b4f7a','#263556'))
  o+=f'<g transform="translate(58 512)">'+shadow(120,97,116,P)+f'<path d="M58 62V8Q58 2 64 2H150Q158 2 158 10V62z" {P.f(c,4,ln=ln)}/><path d="M52 4Q104 -8 162 4" stroke="{ln}" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M70 14H102V40H70zM110 14H146V40H110z" {P.f("#f6e6c2",3,ln=ln)}/><path d="M158 34H214Q222 34 222 44V74H20V62H158z" {P.f(c,4,ln=ln)}/>'+(f'<path d="M22 66H220V73H22z" fill="{d}"/><path d="M160 38H212" stroke="#fff" stroke-width="3" opacity=".5"/>' if P.c else '')+f'<path d="M170 46V62M182 46V62M194 46V62M206 46V62" stroke="{ln}" stroke-width="3"/><circle cx="228" cy="48" r="10" {P.f("#fff0b8",4,ln=ln)}/><path d="M12 76Q22 48 54 48T94 78H146Q154 50 184 50T226 80" fill="none" stroke="{ln}" stroke-width="7" stroke-linecap="round"/>{wheel(54,80,20,P)}{wheel(186,80,20,P)}<circle cx="24" cy="54" r="13" {P.f("#1d2830",3,ln=ln)}/></g>'
  return o,'#7d5a34'
def v1(P,n): # Рейн: замок, виноградники, пароход
  ln=P.s('#17403b');o=''
  if P.c:
    o+='<path d="M0 520Q90 440 200 500T420 470T660 400V606H0z" fill="#a5d0b4"/><path d="M0 566Q130 490 270 548T470 510V606H0z" fill="#6fb08c"/>'
    g,a=grad('#fff0cf','#d9b67c');o+=f'<defs>{g}</defs>'
  else: a='#fff'
  o+=f'<path d="M316 606C400 590 440 540 484 488H628L660 520V606z" {P.f("#33795c",4)}/>'
  if P.c: o+='<path d="M560 488H628L660 520V606H600z" fill="#28634b"/>'+''.join(f'<path d="M{430+i*16-j*22} {520+j*17}q9 -7 18 0" stroke="#8fc67a" stroke-width="4" fill="none" stroke-linecap="round"/>' for j in range(5) for i in range(8) if 430+i*16-j*22>452-j*30 and 430+i*16-j*22<600)
  else: o+=''.join(f'<path d="M{x} {y}q16 -6 30 0" stroke="#000" stroke-width="3" fill="none"/>' for x,y in((470,556),(540,540),(596,566),(520,580)))
  G=f'stroke="{ln}" stroke-width="4" stroke-linejoin="round"';r=lambda d:f'<path d="{d}" {P.f("#c9502e",4,ln=ln,bw="#000")}/>'
  o+='<g transform="translate(634 490) scale(.8) translate(-624 -490)">'
  o+=f'<rect x="498" y="436" width="118" height="54" fill="{a}" {G}/><path d="M498 436V424h14v12h14v-12h14v12h14v-12h14v12h14v-12h14v12h20" fill="{a}" {G}/><rect x="478" y="404" width="34" height="86" fill="{a}" {G}/>'+r('M472 406L495 364L518 406z')+f'<rect x="580" y="384" width="42" height="106" fill="{a}" {G}/>'+r('M573 386L601 334L629 386z')
  if P.c: o+='<path d="M495 364L518 406H498zM601 334L629 386H604z" fill="#99381d"/><path d="M536 490V468M516 470h10M520 480h12M548 450h12" stroke="#c9a468" stroke-width="3"/>'
  o+=f'<path d="M601 336V312L622 319L601 326" fill="{P.s("#e2352b")}" stroke="{ln}" stroke-width="3" stroke-linejoin="round"/><path d="M540 490V470a13 13 0 0 1 26 0V490z" fill="{ln}"/>'+''.join(f'<rect x="{b}" y="{c}" width="{w}" height="{h}" rx="{w/2}" fill="{P.s("#ffdf7a") if P.c else "#000"}" stroke="{ln}" stroke-width="{2.4 if P.c else 0}"/>' for b,c,w,h in((595,402,12,19),(595,436,12,19),(489,420,11,17),(489,450,11,17)))+'</g>'
  o+=birds(((330,452,1),(372,436,.8),(300,430,.7)),P,'#ffffff')
  if P.c: o+='<path d="M0 590H660V660H0z" fill="#2b7f93"/><path d="M470 590H660V600Q560 612 470 600z" fill="#1f6678" opacity=".7"/>'+waves(604,'#7fd0d4',P)+waves(622,'#4fa9b6',P,3)
  if P.c: o+='<g fill="#fff" opacity=".9"><circle cx="152" cy="502" r="10"/><circle cx="168" cy="488" r="13"/><circle cx="190" cy="472" r="16"/></g>'
  o+=f'<g transform="translate(34 514)"><rect x="96" y="0" width="24" height="46" {P.f("#e2352b",4,ln=ln,bw="#000")}/>'+('<rect x="98" y="8" width="20" height="8" fill="#fffaf0"/>' if P.c else '')+f'<rect x="44" y="38" width="160" height="32" rx="4" {P.f("#fff8e6",4,ln=ln)}/><path d="M36 38H212" stroke="{ln}" stroke-width="5" stroke-linecap="round"/>'+''.join(f'<rect x="{54+i*24}" y="47" width="14" height="14" rx="2" fill="{P.s("#2b7f93")}"/>' for i in range(6))+f'<path d="M6 70H242L218 106H34z" {P.f("#174f60",4,ln=ln)}/>'+('<path d="M10 77H238" stroke="#e2352b" stroke-width="5"/>' if P.c else '')+f'<circle cx="122" cy="86" r="19" {P.f("#ffcf5a",4,ln=ln)}/><path d="M122 67V105M103 86H141M109 73L135 99M135 73L109 99" stroke="{ln}" stroke-width="3"/><path d="M228 70V44L246 50L228 56" fill="{P.s("#ffcf5a")}" stroke="{ln}" stroke-width="3"/></g>'+note(214,452,.72,P.s('#17403b'))
  return o,'#1f6678'
def v2(P,n): # Восточный Берлин: телебашня, новостройки, машинка
  o=''
  if P.c: o+='<path d="M0 540H40V520H96V546H190V512H236V536H330V508H372V540H470V524H660V606H0z" fill="#8fbfc4" opacity=".55"/>'
  o+=block(24,500,120,106,'#f6dfb4','#d3ab76',P,'#e2352b')+block(252,516,150,90,'#f8ecd2','#d5bd92',P,'#3f8fb0')+block(150,466,98,140,'#eec08a','#c48d55',P,'#fff4dc')+block(410,480,94,126,'#f0b98c','#c98658',P,'#3f8fb0')
  if P.c: o+='<path d="M196 461V438M190 446H202M454 475V452M448 460H460" stroke="#7a5a3a" stroke-width="3"/>'
  o+=tower(588,P)+''.join(tree(a,b,r,P) for a,b,r in((526,582,22),(556,590,16),(636,582,24)))
  o+=birds(((330,470,1),(362,456,.8)),P,'#ffffff')
  o+=ground(P,'#5c6e76','#78898f')+(''.join(f'<path d="M{x} 630h26" stroke="#f8e6bf" stroke-width="4"/>' for x in(20,)) if 0 else '')
  c,d=pick(n,('#86cbd6','#4d9fb0'),('#f2d28a','#cda04c'),('#e98a6a','#bf5a3c'),('#a9cf9a','#73a263'))
  return o+trabi(48,526,1.02,P,c,d),'#5c6e76'
def v3(P,n): # Западный Берлин: радиобашня, огни, расписанная стена
  c=P.s('#1d0f38');x=588;o=''
  if P.c:
    o+='<circle cx="82" cy="452" r="34" fill="#ffe9b0" opacity=".9"/><path d="M0 520V470H34V452H70V486H112V440H150V478H196V460H232V492H280V446H322V476H366V456H410V486H452V464H500V500H660V520z" fill="#4b2a78"/>'
    o+=''.join(f'<rect x="{a}" y="{b}" width="6" height="8" fill="{q}"/>' for i,(a,b) in enumerate([(a+d,b+e) for a,b in((8,478),(42,460),(118,450),(160,486),(204,468),(286,456),(330,484),(374,466),(420,494),(460,472)) for d,e in((0,0),(12,0),(12,14),(0,14)) if (a+d*3+e)%5]) for q in(('#ffd84a','#ff9fd0','#7fe3ff')[i%3],))
  o+=f'<path d="M{x-5} 26H{x+5}M{x} 20V110" stroke="{c}" stroke-width="5"/><circle cx="{x}" cy="24" r="5" fill="{P.s("#ff3b5c")}"/><path d="M{x-14} 110H{x+14}L{x+18} 176H{x-18}zM{x-26} 176H{x+26}V190H{x-26}z" fill="{c}"/>'
  if P.c: o+=f'<path d="M{x-10} 134H{x+10}M{x-12} 152H{x+12}" stroke="#ffd84a" stroke-width="5" stroke-dasharray="5 3"/>'
  o+=f'<g fill="none" stroke="{c}" stroke-width="6"><path d="M{x-14} 190L{x-46} 606M{x+14} 190L{x+46} 606"/></g><g fill="none" stroke="{c}" stroke-width="3.4">'
  ys=[190,232,276,322,370,420,472,526,582]
  for a,b in zip(ys,ys[1:]):
    f=lambda y:14+(y-190)*32/416
    o+=f'<path d="M{x-f(a):.0f} {a}L{x+f(b):.0f} {b}M{x+f(a):.0f} {a}L{x-f(b):.0f} {b}M{x-f(b):.0f} {b}H{x+f(b):.0f}"/>'
  o+=f'</g><rect x="{x-36}" y="316" width="72" height="30" rx="3" fill="{c}"/><path d="M{x-29} 331H{x+29}" stroke="{P.w("#ffd84a")}" stroke-width="9" stroke-dasharray="9 5"/>'
  W=P.f('#efe9f2',4,ln='#b3a7c2')
  o+=''.join(f'<rect x="{a}" y="512" width="82" height="96" {W}/>' for a in range(0,660,82))+f'<rect x="-6" y="500" width="672" height="19" rx="9" {P.f("#dcd3e4",4,ln="#a99bb9")}/>'
  C=lambda q:P.s(q);tx=lambda x,y,s,z,q,r:f'<text x="{x}" y="{y}" font-family="scr" font-size="{z}" fill="{C(q)}" transform="rotate({r} {x} {y})"'+(f' stroke="#fff" stroke-width="7" stroke-linejoin="round" paint-order="stroke"' if P.c else '')+f'>{s}</text>'
  if P.c: o+='<g fill="none" stroke-width="7">'+''.join(f'<path d="M{496-r} 604a{r} {r} 0 0 1 {2*r} 0" stroke="{q}"/>' for r,q in((62,'#ff3b5c'),(53,'#ff9a2e'),(44,'#ffd84a'),(35,'#3fce8a'),(26,'#2fa8ff')))+'</g><circle cx="300" cy="560" r="36" fill="#19b6d8" opacity=".25"/><path d="M396 604l12-34 10 18 12-30 14 46z" fill="#7a3cff" opacity=".3"/>'
  o+=tx(284,584,'Hallo!',56,'#19a3c8',-5)
  o+=f'<path transform="translate(462 536) scale(.9) rotate(8)" d="M0 8C-9-10-32-2-22 14L0 36 22 14C32-2 9-10 0 8z" fill="{C("#ff2f7d")}" stroke="{"#fff" if P.c else "#000"}" stroke-width="4"/>'+note(560,540,1.15,C('#7a3cff'))+note(614,556,.8,C('#ff2f7d'))
  k,d=pick(n,('#f2c23a','#cf9418'),('#ff6f7d','#cf4152'),('#6fd0e0','#3a9db2'))
  return o+ground(P,'#2f1c48','#4a2f6b')+trabi(34,528,1,P,k,d),'#2f1c48'
def v4(P,n): # Кёльн: собор, мост и подержанная машина с багажом на крыше
  ln='#232c44' if P.c else '#000';o=''
  if P.c:
    g,a=grad('#8b98b8','#4c587a');o+=f'<defs>{g}</defs>';b='#2f3957'
    o+='<path d="M0 548q60-22 120 0t120-6 120 6 120-4 180 4V606H0z" fill="#8cc779"/>'
    o+='<g fill="none" stroke="#3f6a58" stroke-width="6">'+''.join(f'<path d="M{x} 586Q{x+58} 500 {x+116} 586M{x} 586Q{x+58} 516 {x+116} 586"/>'+''.join(f'<path d="M{x+q} 586V{586-h}" stroke-width="3"/>' for q,h in((20,24),(39,38),(58,42),(77,38),(96,24))) for x in(18,134,250))+'<path d="M0 588H400" stroke-width="9"/></g>'+''.join(f'<rect x="{x}" y="586" width="16" height="22" fill="#b98d62"/>' for x in(10,126,242,358))
  else: a,b='#fff','#000'
  S=f'stroke="{ln}" stroke-width="4" stroke-linejoin="round"'
  o+=f'<path d="M524 606V470L548 440H616L642 470V606z" fill="{b if P.c else "#fff"}" {S}/>'
  for x in(552,610):
    o+=f'<path d="M{x-25} 606V330H{x+25}V606z" fill="{a}" {S}/><path d="M{x-23} 330L{x} 156L{x+23} 330z" fill="{a}" {S}/><path d="M{x} 164V136M{x-7} 147H{x+7}" stroke="{ln}" stroke-width="4"/>'
    o+=''.join(f'<path d="M{x+s} 330V300L{x+s+5} 280L{x+s+10} 300V330z" fill="{a}" {S}/>' for s in(-26,16))
    o+=''.join(f'<path d="M{x-12} {y+42}V{y+14}Q{x-12} {y+2} {x} {y-4}Q{x+12} {y+2} {x+12} {y+14}V{y+42}z" fill="{b}"/>'+(f'<path d="M{x} {y}V{y+42}" stroke="#ffd98a" stroke-width="3"/>' if P.c else '') for y in(346,410,474))+''.join(f'<path d="M{x-25} {y}H{x+25}" stroke="{ln}" stroke-width="4"/>' for y in(396,460,524))
    o+=''.join(f'<path d="M{x-w} {y}L{x} {y-16}L{x+w} {y}" fill="none" stroke="{ln}" stroke-width="3"/>' for w,y in((16,318),(12,284),(8,250),(5,220)))
  o+=f'<path d="M554 606V556L581 508L608 556V606z" fill="{a}" {S}/><circle cx="581" cy="554" r="12" fill="{P.w("#ffcf5a")}" {S}/><path d="M581 542V566M569 554H593" stroke="{ln}" stroke-width="2.4"/><path d="M570 606V590Q570 580 581 574Q592 580 592 590V606z" fill="{b}"/>'
  o+=ground(P,'#4f5966','#6d7886')
  k=P.s('#1f2a33');c,d=pick(n,('#e0342c','#a81f1a'),('#2f7fd0','#1d579a'),('#3fa36a','#27734a'))
  o+=f'<g transform="translate(168 520) scale(1.06)">'+shadow(106,90,106,P)
  o+=f'<path d="M58 -2H160M68 -2V4M150 -2V4" stroke="{k}" stroke-width="5"/><rect x="60" y="-36" width="54" height="32" rx="4" {P.f("#c98a3f",4,ln=k)}/><rect x="118" y="-28" width="42" height="24" rx="3" {P.f("#3f9f8a",4,ln=k)}/><path d="M78 -36v-8h18v8M60 -20H114M74 -36V-4M100 -36V-4" fill="none" stroke="{k}" stroke-width="3"/><rect x="70" y="-62" width="78" height="20" rx="10" {P.f("#f2b632",4,ln=k)}/><path d="M88 -62V-42M130 -62V-42" stroke="{k}" stroke-width="3"/>'
  o+=f'<path d="M10 70V46Q10 38 20 36L44 32L62 6Q66 0 76 0H160Q170 0 174 8L190 40Q200 42 200 52V72H10z" {P.f(c,4,ln=k)}/>'+(f'<path d="M12 58H198V70H12z" fill="{d}"/><path d="M66 6Q70 3 78 3H158" stroke="#fff" stroke-width="3" opacity=".6" fill="none"/>' if P.c else '')+f'<path d="M56 32L72 10H102V32zM110 10H156Q162 10 165 16L174 32H110z" {P.f("#dff3fb",3,ln=k)}/>'+('<path d="M70 30L82 12H90L78 30zM124 30L134 12H141L131 30z" fill="#fff" opacity=".85"/>' if P.c else '')+f'<path d="M10 56H200M106 34V68" stroke="{k}" stroke-width="3"/><circle cx="19" cy="47" r="7" fill="{P.w("#fff3b8")}" stroke="{k}" stroke-width="3"/><rect x="192" y="44" width="8" height="12" fill="{P.s("#ffb03a")}"/>{wheel(50,74,18,P)}{wheel(158,74,18,P)}</g>'
  return o,'#4f5966'
def v5(P,n): # Бавария: замок, горы, автобус с туристами
  o='';ln=P.s('#24425e')
  if P.c:
    o+='<path d="M0 548L90 446L150 502L250 436L350 516L430 432L540 520L660 416V606H0z" fill="#a9cfea"/><path d="M90 446L150 502L128 548H96zM250 436L350 516L330 560H262zM430 432L540 520L520 560H440zM660 416V560H600z" fill="#7fb0d6"/><path d="M250 436L220 466L238 474L252 462L270 478L286 466zM90 446L68 472L86 480L98 468L112 474L114 468zM430 432L404 458L424 470L438 458L458 468L462 458z" fill="#fff"/>'
    o+='<path d="M0 570Q150 526 330 562T660 526V606H0z" fill="#7cc05a"/>'+''.join(fir(x,y,h,P) for x,y,h in((18,586,52),(44,590,42),(300,584,46),(326,590,58),(354,588,44),(380,594,54),(404,592,40)))
    g,a=grad('#ffffff','#d3dbe6');o+=f'<defs>{g}</defs>'
  else: o+='<path d="M0 556L90 450L150 508L250 446L350 524L404 470" fill="none" stroke="#000" stroke-width="4"/>';a='#fff'
  o+=f'<path d="M430 606L486 522H634L660 560V606z" {P.f("#5b8a45",4)}/>'
  if P.c: o+='<path d="M486 522H634L660 560V606H560z" fill="#477236"/>'+''.join(fir(x,y,h,P) for x,y,h in((462,604,46),(484,606,36),(646,604,54),(620,606,40)))
  G=f'stroke="{ln}" stroke-width="4" stroke-linejoin="round"';rf=lambda d:f'<path d="{d}" {P.f("#3f72ad",4,ln=ln,bw="#000")}/>'
  o+='<g transform="translate(634 524) scale(.7) translate(-632 -524)">'
  o+=f'<rect x="476" y="440" width="140" height="84" fill="{a}" {G}/>'+rf('M470 442L496 404H600L622 442z')
  for x,y,w in((470,410,26),(604,392,30),(536,352,34)): o+=f'<rect x="{x}" y="{y}" width="{w}" height="{524-y}" fill="{a}" {G}/>'+rf(f'M{x-6} {y+2}L{x+w/2} {y-w*1.8:.0f}L{x+w+6} {y+2}z')+(f'<path d="M{x+w/2} {y-w*1.8:.0f}L{x+w+4} {y}H{x+w/2+3}z" fill="#2b5383"/>' if P.c else '')+f'<rect x="{x+w/2-5}" y="{y+16}" width="10" height="16" rx="5" fill="{P.s("#ffcf5a")}" stroke="{ln}" stroke-width="2.4"/>'
  o+=''.join(f'<rect x="{x}" y="{y}" width="10" height="17" rx="5" fill="{ln}"/>' for y in(456,486) for x in(504,520,580,594))+f'<path d="M541 524V500a12 13 0 0 1 24 0V524z" fill="{ln}"/><path d="M553 291V272L572 278L553 284" fill="{P.s("#e2352b")}" stroke="{ln}" stroke-width="3"/></g>'
  k=P.s('#1f2a33');o+=ground(P,'#5f6b52','#8b9a6c')
  c,d=pick(n,('#ffcf2e','#e0a214'),('#ff7a4a','#d14f24'),('#5fc0b0','#35917f'))
  sk=('#f4c9a0','#e8b088','#f7d6b4','#d99a70','#f4c9a0')
  o+=f'<g transform="translate(32 504)">'+shadow(138,108,138,P)+f'<path d="M6 86V14Q6 2 18 2H238Q256 2 260 18L268 60V90H6z" {P.f(c,4,ln=k)}/>'+(f'<path d="M8 74H266V88H8z" fill="{d}"/><path d="M18 6H238" stroke="#fff" stroke-width="3" opacity=".7"/>' if P.c else '')
  o+=''.join(f'<rect x="{16+i*42}" y="14" width="36" height="32" rx="4" {P.f("#cfeaf6",3,ln=k)}/><path d="M{25+i*42} 45Q{25+i*42} 36 {34+i*42} 36T{43+i*42} 45z" fill="{P.s(("#e2352b","#3f72ad","#3fa36a","#f2b632","#7a3cff")[i])}"/><circle cx="{34+i*42}" cy="29" r="7" fill="{P.s(sk[i])}"/>' for i in range(5))
  o+=f'<path d="M228 14H242Q248 14 250 22L256 48H228z" {P.f("#cfeaf6",3,ln=k)}/><path d="M6 60H266" stroke="{P.s("#e2352b")}" stroke-width="{8 if P.c else 4}"/><circle cx="260" cy="72" r="6" {P.f("#fff3b8",3,ln=k)}/>{wheel(58,92,19,P)}{wheel(212,92,19,P)}</g>'
  return o,'#5f6b52'
def v6(P,n): # Гамбург: концертный зал-волна, краны и сухогруз
  ln=P.s('#211f52');o=''
  if P.c:
    o+='<circle cx="236" cy="566" r="74" fill="#ffd9a0" opacity=".75"/><path d="M0 590V540H26V524H40V540H70V500L78 470L86 500V552H130V534H164V560H230V544H262V590z" fill="#7a55b8" opacity=".55"/>'
    o+=''.join(f'<path d="M{x} 592V{y}M{x-22} {y+16}H{x+32}L{x+40} {y+4}M{x} {y}L{x+32} {y+16}M{x} {y}L{x-22} {y+16}M{x-14} 592L{x} {y+30}L{x+14} 592M{x+30} {y+16}V{y+40}" stroke="#4a3d9c" stroke-width="5" fill="none"/>' for x,y in((352,474),(406,490)))
    g,a=grad('#eaf4ff','#8fb2f0',.8);g2,b2=grad('#c65a3c','#8a321f');o+=f'<defs>{g}{g2}</defs>'
  else: a=b2='#fff'
  o+='<g transform="translate(642 606) scale(.78) translate(-646 -606)">'
  o+=f'<path d="M430 520V424Q446 392 470 416Q494 440 520 402Q548 366 578 396Q606 422 640 366V520z" fill="{a}" stroke="{ln}" stroke-width="5" stroke-linejoin="round"/><g stroke="{P.s("#7f9fe0")}" stroke-width="3">'+''.join(f'<path d="M{x} {y}V518"/>' for x,y in((452,416),(474,422),(496,424),(518,410),(540,388),(562,394),(584,404),(606,406),(626,392)))+''.join(f'<path d="M432 {y}H638"/>' for y in(442,466,492))+'</g>'
  if P.c: o+=''.join(f'<rect x="{x}" y="{y}" width="19" height="21" fill="#ffe08a"/>' for x,y in((454,444),(520,468),(564,420),(608,444),(476,494),(586,468),(542,494)))+'<path d="M430 424Q446 392 470 416Q494 440 520 402Q548 366 578 396Q606 422 640 366" fill="none" stroke="#fff" stroke-width="4" transform="translate(0 7)" opacity=".8"/>'
  o+=f'<rect x="424" y="518" width="222" height="88" fill="{b2}" stroke="{ln}" stroke-width="5"/>'+''.join(f'<rect x="{438+i*26}" y="{y}" width="12" height="14" fill="{P.s("#ffd98a" if (i*3+y)%4==0 else "#5a1d12")}"/>' for i in range(8) for y in(531,557))+'</g>'
  o+=birds(((60,446,1.1),(104,430,.8),(300,440,.9)),P,'#ffffff')
  if P.c: o+='<path d="M0 588H660V660H0z" fill="#2f3b98"/><path d="M180 590h112l-20 14h-72zM200 612h72l-12 10h-48z" fill="#ffd9a0" opacity=".35"/>'+waves(602,'#8f9cf0',P)+waves(620,'#5a68c8',P,3)
  C=['#ff5f6d','#ffd23f','#2fc6a8','#ff8a3d','#5fb8ff'];rr=[2,3,1,4,2,3,1];o+='<g transform="translate(26 512)">'
  for i,h in enumerate(rr):
    for j in range(h):
      o+=f'<rect x="{66+i*31}" y="{44-j*19}" width="29" height="17" {P.f(C[(i+j*2+n)%5],3,ln=ln,bw=("#000" if (i+j)%2 else "#fff"))}/>'+(f'<path d="M{74+i*31} {47-j*19}v11M{81+i*31} {47-j*19}v11M{88+i*31} {47-j*19}v11" stroke="#000" stroke-width="1.6" opacity=".25"/>' if P.c else '')
  o+=f'<rect x="20" y="2" width="40" height="60" {P.f("#fff",4,ln=ln)}/><rect x="14" y="-8" width="52" height="12" {P.f("#fff",4,ln=ln)}/><path d="M25 14H55M25 28H55M25 42H55" stroke="{P.s("#3f72ad")}" stroke-width="6"/><path d="M36 -8V-26H46V-8" fill="{P.s("#ff5f6d")}" stroke="{ln}" stroke-width="4"/><path d="M0 62H314L290 104H26z" {P.f("#211f52",4,ln=ln,bw="#000")}/><path d="M12 74H307" stroke="{P.w("#ff5f6d")}" stroke-width="5"/></g>'
  return o,'#2f3b98'
V=[v0,v1,v2,v3,v4,v5,v6]
# небо (верх, середина, низ), год (верх, низ), тень, лента (цвет, тень, текст), правая граница, центр лучей
SK=[('#9a6330','#dba55f','#fbe9c4'),('#1f7f7c','#86cbb4','#fdeac2'),('#2585b3','#93d3dc','#fdecc4'),('#22134f','#a8327e','#ffb45e'),('#1660b8','#6db8f0','#f2fafd'),('#1786cf','#92d6f2','#f6fce4'),('#2f318f','#a452bd','#ffc6a6')]
YC=[('#c8402a','#8a1d14'),('#f0603c','#b52a1c'),('#f5483a','#c41c1e'),('#fff08a','#ffb21f'),('#f5483a','#c0171c'),('#ff6a45','#d02a20'),('#ffffff','#ffd9ec')]
SH=['#4a250b','#124842','#103c56','#1b0a35','#0c2d61','#123f6c','#1d1a57']
RC=[('#7a2a1c','#4f170e','#fff1d6'),('#17554d','#0c3732','#fff3dc'),('#17455c','#0c2b3c','#fff6e2'),('#ff3f8e','#b01c5c','#ffffff'),('#0f3f86','#08275a','#ffffff'),('#14548a','#0a365e','#ffffff'),('#ff5f7d','#b8305a','#ffffff')]
GR=['Привет из Берлина!','Привет с Рейна!','Привет из Берлина!','Привет из Западного Берлина!','Привет из Кёльна!','Привет из Баварии!','Привет из Гамбурга!']
RB=[638,638,540,536,518,638,638]
SUN=[(200,560),(250,540),(300,560),(300,560),(260,570),(300,560),(236,566)]
def T(x,y,w,h,s,st): return f'<div class="t" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{st}"><span>{s}</span></div>'
def fz(t,*a): return next(v for k,v in a if len(t)<=k)
# ширина строки шрифтом Oswald — чтобы лента точно подходила к названию
from PIL import ImageFont
_OF=ImageFont.truetype(subprocess.check_output(['fc-match','-f','%{file}','Oswald']).decode(),200);_OF.set_variation_by_axes([600])
def pw(t): return _OF.getlength(t)/200
_OB=ImageFont.truetype(subprocess.check_output(['fc-match','-f','%{file}','Oswald']).decode(),200);_OB.set_variation_by_axes([700])
def nm(A,z,w): # короткое имя — всегда в одну строку
  return min(z,(w-14-1.5*len(A))/(_OB.getlength(A.upper())/200)) if len(A)<=17 else z
def split2(t):
  w=t.split(' ');return min(((' '.join(w[:i]),' '.join(w[i:])) for i in range(1,len(w))),key=lambda q:max(pw(q[0]),pw(q[1]))) if len(w)>1 else (t,)
MINT=[9e9]
def ribbon(TT,cx,mx,k,P,y0):
  """Лента с названием, верх на y0: одна строка не мельче 46, иначе две."""
  L=(TT,);z=min(62,(mx-76)/pw(TT))
  if z<46 and ' ' in TT: L=split2(TT);z=min(47,(mx-76)/max(map(pw,L)))
  MINT[0]=min(MINT[0],z);n=len(L)
  w=max(pw(l) for l in L)*z+36;h=(z*1.2+16) if n==1 else z*2.1+16;x0=cx-w/2;x1=cx+w/2;y1=y0+h;c,d,t=RC[k] if P.c else('#fff','#000','#000')
  G='' if P.c else ' stroke="#000" stroke-width="4" stroke-linejoin="round"'
  o=''.join(f'<path d="M{a:.1f} {y0+10:.1f}H{a+s*26:.1f}L{a+s*16:.1f} {(y0+y1)/2+10:.1f}L{a+s*26:.1f} {y1+10:.1f}H{a:.1f}z" fill="{d if P.c else "#fff"}"{G}/>' for a,s in((x0+6,-1),(x1-6,1)))
  o+=f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{w:.1f}" height="{h:.1f}" rx="3" fill="{c}"{G}/>'
  return o+''.join(f'<text x="{cx}" y="{y0+8+z*(1.0 if n==1 else .94+i*1.05):.1f}" text-anchor="middle" font-family="Oswald" font-weight="600" font-size="{z:.1f}" fill="{t}">{html.escape(l)}</text>' for i,l in enumerate(L))
def dback(s,col):
  k=era(s['year']);P=Pal(col);A,Y,TT=s['artist'],s['year'],'«'+s['title']+'»';art,gr=V[k](P,s['card']);R=RB[k];cx=(22+R)/2;w=R-22
  o=''
  if col:
    a,b,c=SK[k];sx,sy=SUN[k];ID=f'{s["card"]}'
    o+=f'<defs><linearGradient id="sk{k}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset=".48" stop-color="{b}"/><stop offset=".84" stop-color="{c}"/></linearGradient><linearGradient id="ry{k}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".02"/><stop offset="1" stop-color="#fff" stop-opacity=".34"/></linearGradient><linearGradient id="yr{k}" x1="0" y1="0" x2="0" y2="1"><stop offset=".25" stop-color="{YC[k][0]}"/><stop offset=".85" stop-color="{YC[k][1]}"/></linearGradient></defs><rect width="660" height="660" fill="url(#sk{k})"/>'
    N=15
    o+=''.join(f'<path d="M{sx} {sy}L{sx+900*math.cos(-math.pi+i*math.pi/N):.0f} {sy+900*math.sin(-math.pi+i*math.pi/N):.0f}L{sx+900*math.cos(-math.pi+(i+.5)*math.pi/N):.0f} {sy+900*math.sin(-math.pi+(i+.5)*math.pi/N):.0f}z" fill="#fff" opacity="{.1 if k!=3 else .07}"/>' for i in range(N))
    if k==3: o+=''.join(star(x,y,z).replace('/>',' opacity=".9"/>') for x,y,z in((36,150,2.6),(120,132,2),(300,30,2),(528,142,2.6),(516,190,2),(34,300,2),(642,64,2.4),(640,240,2.4)))
    else: o+=band(-40,440,190,P,.5)+band(330,470 if k!=5 else 424,170,P,.42)+(band(470,120,160,P,.3) if R>600 else '')+band(20,128,120,P,.28)
  o+=art
  # середина ленты и наибольшая ширина — чтобы не закрывать замки и башни
  rx,mx=[(330,590),(270,510),(cx,w-8),(cx,w-8),(cx,w-8),(270,480),(330,590)][k]
  if k in(1,5) and pw(TT)*62<360: rx=290
  o+=ribbon(TT,rx,mx,k,P,318)
  cl=f'<clipPath id="cl{col}"><rect x="{16 if col else 9}" y="{16 if col else 9}" width="{628 if col else 642}" height="{628 if col else 642}" rx="{14 if col else 4}"/></clipPath><g clip-path="url(#cl{col})">'
  o=cl+o+'</g>'
  if col: o+=f'<rect x="16" y="16" width="628" height="628" rx="14" fill="none" stroke="{SH[k]}" stroke-width="3"/><rect x="8" y="8" width="644" height="644" rx="20" fill="none" stroke="{RC[k][0]}" stroke-width="1.6" opacity=".55"/>'
  else: o+='<rect x="6" y="6" width="648" height="648" fill="none" stroke="#000" stroke-width="6"/>'
  # год: тень, светлая обводка, заливка; чуть вверх, как на старых открытках
  f={2:238,3:238,4:230}.get(k,246);yb=286;yt=lambda ex,dx=0,dy=0:f'<text x="{cx+dx}" y="{yb+dy}" text-anchor="middle" font-family="scr" font-size="{f}" {ex}>{Y}</text>'
  o+=f'<g transform="rotate(-3 {cx} 250)">'
  if col:
    e='#fffaf0' if k!=3 else '#2a1148'
    if k==6: e='#2b2776'
    o+=yt(f'fill="{SH[k]}" stroke="{SH[k]}" stroke-width="17" stroke-linejoin="round" opacity=".85"',6,8)+yt(f'fill="{e}" stroke="{e}" stroke-width="17" stroke-linejoin="round"')
  o+='</g>' if not col else ''
  if col: o+=yt(f'class="yf" fill="url(#yr{k})"')+'</g>'
  else: o=o[:-len('</g>')]+yt('class="yf"')+'</g>'
  h=T(26,24,w-8,92,A,f'font-weight:700;text-transform:uppercase;font-size:{nm(A,fz(A,(10,66),(14,62),(17,57 if R>530 else 51),(21,47 if R>600 else 43),(27,42),(99,38)),w-8):.1f}px;line-height:1.04;letter-spacing:1.5px;color:{"#fffaf0" if col else KK};{f"text-shadow:3px 4px 0 {SH[k]}" if col else ""}')
  h+=T(250,611,380,30,f'<b style="font:600 21px/30px Oswald;margin-right:12px">№ {s["card"]}</b>{GR[k]}',f'font-family:scr;font-size:{23 if k!=3 else 20}px;line-height:30px;white-space:nowrap;justify-content:flex-end;color:{"#fffaf0" if col else KK}')
  return f'<div class="c" style="background:{"#fffaf0" if col else "#fff"}"><div class="p"><svg viewBox="0 0 660 660">{o}</svg>{h}</div></div>'
def dfront(s,col):
  P=Pal(col);k='#5a4632' if col else KK;bg='#f3e6c8' if col else '#fff';ink='#20409a' if col else KK;rd='#d8483a' if col else KK
  o=f'<rect width="660" height="660" fill="{bg}"/>'
  if col: o+='<path d="M0 540C120 520 200 570 330 548S560 520 660 548V660H0z" fill="#eedcb5" opacity=".8"/>'
  o+=f'<rect x="484" y="118" width="148" height="174" fill="#fffaf0"/>' if col else ''
  o+=''.join(f'<circle cx="{488+i*13.9:.1f}" cy="{y}" r="4.4" fill="{bg if col else KK}"/>' for i in range(11) for y in(118,292))+''.join(f'<circle cx="{x}" cy="{124+i*13.6:.1f}" r="4.4" fill="{bg if col else KK}"/>' for i in range(13) for x in(484,632))
  o+=f'<rect x="496" y="130" width="124" height="150" {P.f("#d8483a",4)}/>'+(''.join(f'<path d="M558 262L{558+190*math.cos(-math.pi+i*math.pi/9):.0f} {262+190*math.sin(-math.pi+i*math.pi/9):.0f}L{558+190*math.cos(-math.pi+(i+.5)*math.pi/9):.0f} {262+190*math.sin(-math.pi+(i+.5)*math.pi/9):.0f}z" fill="#fff" opacity=".14" clip-path="url(#stc)"/>' for i in range(9)) if col else '')+f'<clipPath id="stc"><rect x="498" y="132" width="120" height="146"/></clipPath><g transform="translate(452 122) scale(.25)">{tower(412,P)}</g>'+trabi(499,248,.35,P)+note(512,150,.62,P.s('#ffe9c4'))
  o+=f'<g fill="none" stroke="{"#2b3a55" if col else KK}" stroke-width="4" opacity="{.8 if col else 1}"><circle cx="512" cy="318" r="{34}"/><circle cx="512" cy="318" r="23"/><path d="M546 304q12-8 24 0t24 0 24 0 20 0M548 319q12-8 24 0t24 0 24 0 18 0M546 334q12-8 24 0t24 0 24 0 20 0"/></g>'
  o+=f'<g stroke="{k}" stroke-width="2.4">'+''.join(f'<path d="M478 {y}H632"/>' for y in(414,460,506))+'<path d="M30 556H630"/></g>'
  o+=''.join(f'<path d="M{x} {y}h26l-12 14h-26z" fill="{[rd,"#2f7fa3" if col else "none"][i%2]}"/>' for i,x in enumerate(range(0,690,44)) for y in(0,646))
  cs=CAS.replace('width:8.4mm;height:5.2mm','width:58px;height:36px;margin-right:14px')
  h=T(0,26,660,48,f'',f'')+f'<div class="t" style="left:0;top:22px;width:660px;height:48px;color:{k};font-weight:700;font-size:36px;letter-spacing:4px">{cs}<span>HITSTAR RUS</span></div>'
  h+=T(0,70,660,34,'ПОЧТОВАЯ КАРТОЧКА · POSTKARTE',f'font-family:PT Serif;font-size:23px;letter-spacing:3px;color:{k}')
  h+=f'<div style="position:absolute;box-sizing:border-box;left:30px;top:112px;width:430px;height:430px;background:#fff;border:3px solid {k};padding:27px">{qr(s["code"],37).replace("37mm","370px")}</div>'
  for y,t,z in((376,'Кому: нам',38),(422,'Откуда: ГДР',33),(468,'с приветом',37)): h+=T(478,y,160,40,t,f'font-family:hand;font-size:{z}px;color:{ink};justify-content:flex-start;white-space:nowrap')
  h+=f'<div class="t" style="left:32px;top:574px;width:132px;height:54px;transform:rotate(-4deg);background:{"#2f7fa3" if col else "#fff"};border:3px solid {"#1d5a78" if col else KK};color:{"#fff" if col else KK};display:block;line-height:1"><div style="font-weight:700;font-size:25px;letter-spacing:4px;margin-top:4px">АВИА</div><div style="font-weight:500;font-size:14px;letter-spacing:1.6px;margin-top:3px">MIT LUFTPOST</div></div>'
  h+=T(180,556,450,84,'Deutsch',f'font-family:scr;font-size:72px;line-height:1.15;color:{rd}')
  return f'<div class="c" style="background:{bg}"><div class="p"><svg viewBox="0 0 660 660">{o}</svg>{h}</div></div>'
CHKD="""()=>{const o=[];document.querySelectorAll('.p .t>span,.p .yf').forEach(e=>{const r=document.createRange();r.selectNodeContents(e);const a=r.getBoundingClientRect(),t=e.closest('.t')||e,b=t.getBoundingClientRect(),c=e.closest('.c').getBoundingClientRect(),k=c.width/660;if(e.textContent&&(a.width>b.width+2*k||(!e.classList.contains('yf')&&a.height>b.height+30*k)||a.left<c.left+18*k||a.right>c.right-18*k))o.push(e.textContent+' '+(a.width/k|0)+'x'+(a.height/k|0)+' в '+(b.width/k|0)+'x'+(b.height/k|0))});return [...new Set(o)]}"""
DP='@page{size:210mm 297mm;margin:0}section{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always;background:#fff}section:last-child{page-break-after:auto}section>i{position:absolute;background:#555}.lb{position:absolute;left:20mm;top:5.5mm;font:400 2.6mm Oswald;color:#666;letter-spacing:.3mm}.neon .c{border-radius:0}'
def sheet8(cards,front_,col,n,tot):
  cells=bg=m=''
  if col:
    rows=(len(cards)+2)//3
    bg=f'<div style="position:absolute;left:{GX-BL}mm;top:{GY-BL}mm;width:{3*CARD+2*BL}mm;height:{rows*CARD+2*BL}mm;background:{"#f3e6c8" if front_ else "#fffaf0"}"></div>'
  for i,s in enumerate(cards):
    r,c=divmod(i,3); c=c if front_ else 2-c   # оборот зеркально: переворот по длинному краю
    cells+=f'<div style="position:absolute;left:{GX+c*CARD}mm;top:{GY+r*CARD}mm">{(dfront if front_ else dback)(s,col)}</div>'
  for i in range(4):
    x=GX+i*CARD
    for t in (GY-BL-5,GY+4*CARD+BL+1): m+=f'<i style="left:{x-.1}mm;top:{t}mm;width:.2mm;height:4mm"></i>'
  for i in range(5):
    y=GY+i*CARD
    for l in (.5,207): m+=f'<i style="top:{y-.1}mm;left:{l}mm;height:.2mm;width:2.5mm"></i>'
  return f'<section class="{"neon" if col else "bw"}">{bg}{cells}{m}<div class="lb">HITSTAR RUS · Deutsch · {"цветные" if col else "чёрно-белые"} · лист {n} из {tot} · {"Лицо" if front_ else "Оборот"}</div></section>'
async def main8():
  P=[S8[i:i+12] for i in range(0,len(S8),12)]
  html=''.join(sheet8(c,f,col,i+1,len(P)) for col in (0,1) for i,c in enumerate(P) for f in (True,False))
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=await b.new_page(viewport={'width':900,'height':1200})
    await pg.set_content(f'<!doctype html><html lang="ru"><meta charset="utf-8"><title>Hitstar RUS — Deutsch</title><style>{DF+CSS+DCSS+DP}</style><body>{html}</body></html>',timeout=120000)
    await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(1500);print('не влезло:',await pg.evaluate(CHKD),'самое мелкое название, мм:',round(MINT[0]/10,1))
    await pg.pdf(path=ROOT+'/print/hitstar-rus-koloda-8.pdf',width='210mm',height='297mm',print_background=True,prefer_css_page_size=True);await b.close()
if __name__=='__main__': asyncio.run(main8())
