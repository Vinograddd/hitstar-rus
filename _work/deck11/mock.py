import random,math,html,base64,asyncio,qrcode
from playwright.async_api import async_playwright
ROOT='/home/claude/hitstar-rus'
b64=lambda f:base64.b64encode(open(f'{ROOT}/_tools/fonts/{f}.woff2','rb').read()).decode()
FF=''.join(f'@font-face{{font-family:{n};src:url(data:font/woff2;base64,{b64(f+s)}) format("woff2");unicode-range:{r}}}' for n,f in(('ps','press-start-2p'),('pf','handjet')) for s,r in(('-cyrillic','U+0400-052F,U+2116'),('-latin','U+0000-00FF,U+2013-201E')))
def R(x,y,w,h,c,o=1): return f'<rect x="{x}" y="{y}" width="{w+.4}" height="{h+.4}" fill="{c}"'+(f' opacity="{o}"' if o!=1 else '')+'/>'
def px(m,pal,x,y,s):
  return ''.join(R(x+i*s,y+j*s,s,s,pal[c]) for j,r in enumerate(m.strip('\n').split('\n')) for i,c in enumerate(r) if c in pal)
def T(t,x,y,z,c,f='ps',a='middle',ex=''): return f'<text x="{x}" y="{y}" font-family="{f}" font-size="{z}" fill="{c}" text-anchor="{a}" {ex}>{html.escape(t)}</text>'
def qr(x,y,w,c='#141312'):
  q=qrcode.QRCode(border=0,error_correction=qrcode.constants.ERROR_CORRECT_M);q.add_data('https://vinograddd.github.io/hitstar-rus/?c=12345678');q.make();m=q.get_matrix();k=w/len(m)
  return ''.join(R(round(x+c_*k,2),round(y+r*k,2),k,k,c) for r,L in enumerate(m) for c_,v in enumerate(L) if v)
def wrap(t,n):
  L=[''];
  for w in t.split():
    if len(L[-1])+len(w)+1<=n or not L[-1]: L[-1]=(L[-1]+' '+w).strip()
    else: L.append(w)
  return L
# свои пиксельные фигурки (никаких известных персонажей)
HEART='''
.aa.aa.
abaaaaa
aaaaaaa
aaaaaaa
.aaaaa.
..aaa..
...a...'''
COIN='''
.aaaa.
aabbaa
abaaba
abaaba
abaaba
aabbaa
.aaaa.'''
KNIGHT='''
....cc......
...cccc.....
..cggggc....
..cgkgkc...s
..cggggc...s
...cccc....s
.rcccccc..ss
rrcccccccss.
rrcccccc.b..
.rcccccc....
..cc..cc....
..cc..cc....
.ddd..ddd...'''
BLOB='''
...v......v...
...vv....vv...
..vvvvvvvvvv..
.vvvvvvvvvvvv.
.vvwwvvvvwwvv.
vvvwkvvvvkwvvv
vvvvvvvvvvvvvv
vvvvkkkkkkvvvv
vvvvvkwwkvvvvv
.vvvvvvvvvvvv.
..vv.vvvv.vv..'''
SHIP='''
.......w.......
......www......
......wbw......
.....wwbww.....
.....wwwww.....
..r..wwwww..r..
..w.wwwwwww.w..
..wwwwrrrwwww..
.wwwwwrrrwwwww.
.ww.wwwwwww.ww.
.....yy.yy.....
......y.y......'''
CAR='''
.....cccccc.......
....cwwcwwwc......
...cwwwcwwwwc.....
.ccccccccccccccc..
ccccccccccccccccy.
ccckkccccccckkccc.
.ckkkkcccccckkkk..
..kkkk......kkkk..
...kk........kk...'''
def stars(seed,n,h,c='#fff'):
  r=random.Random(seed);return ''.join(R(r.randrange(0,66)*10,r.randrange(0,h)*10,10,10,c,r.choice([.35,.6,1])) for _ in range(n))
def sky(cs,h=66):
  n=len(cs);return ''.join(R(0,round(i*h/n)*10,660,(round((i+1)*h/n)-round(i*h/n))*10,c) for i,c in enumerate(cs))
def hills(seed,base,amp,c,step=1):
  r=random.Random(seed);p=r.random()*6;return ''.join(R(x*10,(base-int(amp*(.5+.5*math.sin(x/7+p))*(.7+.3*math.sin(x/3.1))))*10,10,660,c) for x in range(66))
def cloud(x,y,c='#fff'): return R(x+20,y,50,10,c)+R(x+10,y+10,80,10,c)+R(x,y+20,110,20,c)
def day():
  o=sky(['#5fb8f5','#7cc8fa','#9ad8fd'])+R(560,330,60,60,'#ffe27a')+cloud(40,330)+cloud(330,350)+hills(2,48,9,'#63c069')+hills(5,54,7,'#3f9d54')
  o+=''.join(R(x,520,10,140,'#8a5a2c') for x in range(0,660,10))+R(0,510,660,10,'#7ede5a')+R(0,520,660,10,'#4caf3d')
  for x in(130,170,210): o+=px(COIN,{'a':'#ffc531','b':'#fff0a0'},x-6,400,5)
  return o+px(KNIGHT,{'c':'#c9d3e0','g':'#f0c09a','k':'#1b1b28','r':'#e0433c','s':'#f6f8ff','b':'#a86a2c','d':'#5a6478'},60,432,6)+px(BLOB,{'v':'#9a53e0','w':'#fff','k':'#1b1030'},510,444,6)
def dungeon():
  o=R(0,0,660,660,'#1a1626');r=random.Random(3)
  for j in range(0,11):
    for i in range(-1,9): o+=R(i*80+(40 if j%2 else 0)+2,j*60+2,76,56,r.choice(['#2b2440','#312a49','#272039']))
  for x in(90,540): o+=R(x,250,20,60,'#6b4422')+R(x-10,220,40,30,'#ff8a1e')+R(x,200,20,30,'#ffd34d')+f'<circle cx="{x+10}" cy="235" r="120" fill="#ff9a2e" opacity=".13"/>'
  return o+R(0,510,660,150,'#3b3352')+R(0,510,660,10,'#5d527e')+px(KNIGHT,{'c':'#c9d3e0','g':'#f0c09a','k':'#1b1b28','r':'#e0433c','s':'#9fe8ff','b':'#a86a2c','d':'#5a6478'},170,432,6)+px(BLOB,{'v':'#58c46a','w':'#fff','k':'#10301a'},400,444,6)
def space():
  o=sky(['#0a0a24','#0e0d33','#141043'])+stars(5,60,56)+f'<g>{"".join(R(470+x*10,180+y*10,10,10,"#e77a4a" if (x+y)%5 else "#c95b34") for x in range(-7,8) for y in range(-7,8) if x*x+y*y<50)}</g>'+R(380,200,190,10,'#f5c58a')
  return o+px(SHIP,{'w':'#dfe6f5','b':'#3fb7ff','r':'#e8413b','y':'#ffc531'},90,330,10)+R(160,250,10,40,'#7fffd0')+R(160,180,10,40,'#7fffd0')
def city():
  o=sky(['#1b0f4a','#3c1670','#7a2390','#d0438c','#ff8a5c'],52)+R(0,520,660,140,'#1a1626');r=random.Random(8)
  for x in range(0,660,60):
    h=r.randrange(12,30)*10;o+=R(x,520-h,50,h,'#150c35')+''.join(R(x+10+a*20,520-h+20+b*30,10,10,'#ffd34d' if r.random()<.55 else '#3c2a70') for a in range(2) for b in range(int((h-20)/30)))
  return o+R(0,520,660,10,'#ff5fa8')+''.join(R(x,590,60,10,'#ffd34d') for x in range(0,660,120))+px(CAR,{'c':'#e8413b','w':'#9fe8ff','k':'#0c0a14','y':'#fff0a0'},230,484,10)
def valley():
  o=sky(['#2c4a6e','#4a7593','#86a9b0','#c9cfae'],50)+hills(9,40,16,'#4f6d76')+hills(4,48,12,'#33505a')+hills(7,56,6,'#1f3a3c')
  for x,h in((40,15),(90,20),(560,22),(610,16),(510,13)): o+=''.join(R(x-k*10,540-h*10+k*20,20*k+10,20,'#122626') for k in range(1,h//2))+R(x,500,10,60,'#122626')
  return o+R(290,330,80,120,'#101c22')+R(270,310,20,140,'#101c22')+R(370,290,20,160,'#101c22')+''.join(R(x,300,10,20,'#101c22') for x in(290,320,350))+R(320,380,20,30,'#ffcf5c')
SC=[day,dungeon,space,city,valley]
def box(x,y,w,h): return R(x,y,w,h,'#0b0b1c')+f'<path d="M{x+14} {y+14}h{w-28}v{h-28}h-{w-28}z" fill="none" stroke="#fff" stroke-width="7"/>'
from PIL import ImageFont
from fontTools.ttLib import TTFont
import io,os
def _w():
  W={}
  for s in('cyrillic','latin'):
    f=TTFont(f'{ROOT}/_tools/fonts/handjet-{s}.woff2');c=f.getBestCmap();h=f['hmtx'];u=f['head'].unitsPerEm
    for k,g in c.items(): W.setdefault(k,h[g][0]/u)
  return W
WD=_w();tw=lambda s:sum(WD.get(ord(c),.6) for c in s)
def wrapw(t,w,z):
  L=['']
  for q in t.split():
    n=(L[-1]+' '+q).strip()
    if tw(n)*z<=w or not L[-1]: L[-1]=n
    else: L.append(q)
  return L
def fitps(t,w,a,b,n=2):
  for z in range(a,b,-1):
    L=wrapw(t,w,z)
    if len(L)<=n and max(map(tw,L))*z<=w: return z,L
  return b,wrapw(t,w,b)[:n]
def name(g,t,cx,cy,w,c1,c2,a=92):
  z,L=fitps(g,w,a,30);z2,M=fitps(t,w,48,26,1)
  while len(L)>1 and z*len(L)*.8+z2*1.15>a*1.55: z-=1
  lh=z*.8;H=len(L)*lh+z2*1.15;y=cy-H/2+z*.76
  return ''.join(T(l,cx,round(y+i*lh,1),z,c1,'pf') for i,l in enumerate(L))+T(M[0],cx,round(cy+H/2-z2*.22,1),z2,c2,'pf')
def year(y,cx,cy,z,c,s): return ''.join(T(str(y),cx+d,cy+e,z,s) for d,e in((8,8),(0,8),(8,0)))+T(str(y),cx,cy,z,c)
# 1. Экран игры: пиксельная сцена, год как счёт, название в окошке
def b1(y,g,t,k): return f'<g transform="translate(0 -78)">{SC[k]()}</g>'+R(0,470,660,190,'#0b0b1c')+R(0,0,660,68,'#0b0b1c')+''.join(px(HEART,{'a':'#e8413b','b':'#ffb0a8'},28+i*44,18,5) for i in range(3))+T('HI-SCORE',640,46,22,'#ffd34d','ps','end')+year(y,330,232,128,'#fff','#0b0b1c')+box(8,468,644,186)+name(g,t,330,561,580,'#fff','#ffd34d')
def f1(): return space()+T('ИГРОТЕКА',334,112,64,'#0b0b1c')+T('ИГРОТЕКА',330,106,64,'#ffd34d')+R(146,160,368,368,'#0b0b1c')+R(156,170,348,348,'#f6efdf')+qr(178,192,304)+T('PRESS START',330,604,34,'#fff')
# 2. Картридж
def cart(c,d,l,inner):
  o=R(0,0,660,660,'#23222b')+f'<path d="M50 30h560v560h-40v50h-480v-50h-40z" fill="{c}"/><path d="M50 30h560v16H50z" fill="{l}"/><path d="M594 46h16v544h-16z" fill="{d}"/><path d="M90 590h480v50H90z" fill="{d}"/>'+''.join(R(x,604,22,36,'#e6b94a') for x in range(112,550,34))
  return o+''.join(R(x,62,12,44,d) for x in(*range(74,190,24),*range(482,590,24)))+R(210,62,240,44,d)+inner
def b2(y,g,t,k):
  C=[('#e9c436','#b58f1c','#fbe27a'),('#9a9aa6','#6c6c78','#c4c4ce'),('#d8453f','#96231f','#f27a72'),('#3b6fd0','#234a98','#7aa4f0'),('#3a3a46','#22222c','#62626f')][k]
  return cart(*C,T('ИГРОТЕКА',330,94,22,C[2])+f'<clipPath id="c{k}"><rect x="90" y="124" width="480" height="446" rx="14"/></clipPath><g clip-path="url(#c{k})"><g transform="translate(90 32) scale(.728)">{SC[k]()}</g></g>'+year(y,330,262,98,'#fff','#0b0b1c')+R(90,412,480,158,'#f6efdf')+name(g,t,330,491,456,'#17161e','#b8323a',76))
def f2(): return cart('#9a9aa6','#6c6c78','#c4c4ce',T('ИГРОТЕКА',330,94,22,'#c4c4ce')+R(90,124,480,446,'#b8323a')+R(90,124,480,70,'#17161e')+T('ИГРОТЕКА',330,176,42,'#ffd34d')+R(160,212,340,340,'#f6efdf')+qr(180,232,300))
# 3. Аркадный автомат: неон
def neon(t,x,y,z,c,f='pf'): return ''.join(f'<text x="{x}" y="{y}" font-family="{f}" font-size="{z}" text-anchor="middle" fill="none" stroke="{c}" stroke-width="{w}" opacity="{o}" stroke-linejoin="round">{t}</text>' for w,o in((26,.10),(15,.18),(7,.5)))+T(t,x,y,z,'#fff',f)
def grid(c): return ''.join(f'<path d="M330 400L{x} 660" stroke="{c}" stroke-width="3" opacity=".55"/>' for x in range(-900,1600,110))+''.join(f'<path d="M0 {y}H660" stroke="{c}" stroke-width="3" opacity=".55"/>' for y in(402,412,428,452,488,540,610))
def b3(y,g,t,k):
  a,b=[('#ff3fa4','#2ee6ff'),('#8dff4f','#ffd34d'),('#2ee6ff','#b06bff'),('#ff7a2e','#ff3fa4'),('#b06bff','#8dff4f')][k]
  return R(0,0,660,660,'#0b0718')+grid(a)+R(0,400,660,4,a)+f'<rect x="18" y="18" width="624" height="624" rx="34" fill="none" stroke="{a}" stroke-width="16" opacity=".25"/><rect x="18" y="18" width="624" height="624" rx="34" fill="none" stroke="{a}" stroke-width="5"/>'+px([HEART,COIN,BLOB,SHIP,KNIGHT][k],{q:b for q in 'abvwrycgsd'},330-[21,18,42,45,36][k],60,6)+neon(str(y),330,350,270,b)+R(44,430,572,180,'#0b0718',.93)+name(g,t,330,520,556,'#fff',b,90)
def f3(): return R(0,0,660,660,'#0b0718')+grid('#ff3fa4')+f'<rect x="18" y="18" width="624" height="624" rx="34" fill="none" stroke="#2ee6ff" stroke-width="16" opacity=".25"/><rect x="18" y="18" width="624" height="624" rx="34" fill="none" stroke="#2ee6ff" stroke-width="5"/>'+neon('Игротека',330,122,126,'#ff3fa4')+R(156,164,348,348,'#f6efdf')+qr(178,186,304)+neon('insert coin',330,596,72,'#2ee6ff')
def reels(cx,cy,w=150,c='#17171a'):
  o=f'<rect x="{cx-w/2}" y="{cy-25}" width="{w}" height="50" rx="25" fill="{c}"/><circle cx="{cx-46}" cy="{cy}" r="36" fill="#7a3f24" clip-path="inset(0 round 25px)"/>'
  o=f'<clipPath id="w{cx}{cy}"><rect x="{cx-w/2+3}" y="{cy-22}" width="{w-6}" height="44" rx="22"/></clipPath><rect x="{cx-w/2}" y="{cy-25}" width="{w}" height="50" rx="25" fill="{c}"/><g clip-path="url(#w{cx}{cy})"><rect x="{cx-w/2}" y="{cy-25}" width="{w}" height="50" fill="#26252c"/><circle cx="{cx-46}" cy="{cy}" r="42" fill="#7a3f24"/></g>'
  for d in(-46,46): o+=f'<circle cx="{cx+d}" cy="{cy}" r="16" fill="#efe9dc"/><circle cx="{cx+d}" cy="{cy}" r="9" fill="#17171a"/>'+''.join(f'<path d="M-2 -10h4v5h-4z" fill="#efe9dc" transform="translate({cx+d} {cy}) rotate({a})"/>' for a in range(0,360,60))
  return o
def cass(body,dk,label,i,front=True):
  o=f'<svg viewBox="0 0 286 180" width="600" style="display:block;filter:drop-shadow(0 12px 18px rgba(0,0,0,.6))"><clipPath id="lb{i}"><rect x="14" y="12" width="258" height="116" rx="5"/></clipPath><rect width="286" height="180" rx="10" fill="{body}"/><rect x="1.500" y="1.500" width="283" height="177" rx="9" fill="none" stroke="#fff" stroke-opacity=".25"/><path d="M58 180L68 138H218L228 180z" fill="{dk}"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="4" fill="#d5d2ca"/><path d="M{x-3} {y-1.500}l6 3" stroke="#555" stroke-width="1.200"/>' for x,y in((9,9),(277,9),(9,171),(277,171),(143,150)))+''.join(f'<circle cx="{x}" cy="166" r="4.500" fill="#111"/>' for x in(88,112,174,198))
  return o+f'<g clip-path="url(#lb{i})">{label}</g>'+(reels(143,86) if front else '')+'</svg>'
def scl(s,i,dy=0): return f'<g transform="translate(14 {12-dy}) scale(.391)">{s}</g>'
def lab1(y=None,g='',t=''):
  if y is None: return scl(day(),1,92)+R(14,12,258,38,'#0b0b1c')+T('ИГРОТЕКА',144.5,42.5,25,'#b8323a')+T('ИГРОТЕКА',143,41,25,'#ffd34d')
  return scl(city(),1,86)+T(str(y),145,54,34,'#0b0b1c')+T(str(y),143,52,34,'#fff')+f'<g transform="translate(14 74) scale(.4)">{R(0,0,645,135,"#0b0b1c")}<path d="M10 10h625v115h-625z" fill="none" stroke="#fff" stroke-width="6"/>{name(g,t,322,68,590,"#fff","#ffd34d",72)}</g>'
def lab2(): return R(14,12,258,116,'#f6efdf')+R(14,12,258,36,'#b8323a')+T('ИГРОТЕКА',143,41,23,'#fff')+''.join(R(14,y,258,4,c) for y,c in((114,'#e9c436'),(118,'#d8453f'),(122,'#3b6fd0')))+f'<g fill="#17161e"><path d="M28 78h10v-10h10v10h10v10h-10v10h-10v-10h-10z"/><circle cx="236" cy="90" r="8" fill="#b8323a"/><circle cx="256" cy="80" r="8" fill="#b8323a"/></g>'
def lab3(): return R(14,12,258,116,'#0b0718')+f'<g transform="translate(14 -52) scale(.391)">{grid("#ff3fa4")}{R(0,400,660,5,"#ff3fa4")}</g><g transform="translate(14 12) scale(.391)">{neon("Игротека",330,86,118,"#2ee6ff")}</g>'
G=[(1991,'Sonic the Hedgehog','Green Hill Zone',0),(1999,'Heroes of Might and Magic III','Main Menu Theme',1),(2002,'GTA: Vice City','Vice City Theme',3),(2011,'Skyrim','Dragonborn',4)]
svg=lambda s:f'<svg viewBox="0 0 660 660" width="440" height="440" shape-rendering="crispEdges" style="border-radius:22px;box-shadow:0 10px 22px rgba(0,0,0,.55);flex:none">{s}</svg>'
if __name__=='__main__':
  row=lambda n,ttl,f,b,c:f'<h2>{n}. {ttl}</h2><div class="r">{svg(f())}{"".join(svg(b(*g)) for g in G[:3])}{c}</div>'
  H=f'<meta charset=utf-8><style>{FF}body{{margin:0;padding:34px 40px;width:2560px;background:#3a3630;color:#fff;font-family:"PT Sans Narrow",sans-serif}}h2{{font-size:46px;margin:34px 0 20px}}.r{{display:flex;gap:40px;margin-bottom:34px;align-items:center}}</style>'
  H+=row(1,'Экран игры',f1,b1,cass('#4b4f9c','#36397a',lab1(),'1a'))+'<div class="r" style="margin-top:-10px">'+''.join(svg(b1(*g)) for g in((2007,'S.T.A.L.K.E.R.','Dirge for the Planet',4),(1995,'Worms','Wormsong',2),(1998,'Петька и Василий Иванович спасают галактику','Главная тема',0),(2011,'Skyrim','Dragonborn',4)))+cass('#4b4f9c','#36397a',lab1(2004,'GTA: San Andreas','San Andreas Theme'),'1b',False)+'</div>'+row(2,'Картридж',f2,b2,cass('#9a9aa6','#7c7c88',lab2(),'2a'))+row(3,'Зал игровых автоматов',f3,b3,cass('#1c1236','#120a26',lab3(),'3a'))
  async def main():
    async with async_playwright() as p:
      b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');g=await b.new_page(viewport=dict(width=2640,height=900));await g.set_content(H);await g.wait_for_timeout(700);await g.screenshot(path='/home/claude/out/igroteka-maket.png',full_page=True);await b.close()
  asyncio.run(main())
