# PDF колоды 11 «Игротека»: карты 66 мм в виде экрана старой игры. Лицо — QR-код в пиксельной рамке на звёздном небе,
# оборот — год, пиксельная сцена (14 своих сцен, героев настоящих игр нет) и название в окошке.
# Сначала светлые чёрно-белые листы, потом цветные. Сцены готовятся картинками один раз, буквы остаются векторными.
# Шрифты Press Start 2P и Handjet — свободные (OFL), лежат в _tools/fonts.
# Запуск: python3 _tools/cardsgame.py          →  print/hitstar-rus-koloda-11.pdf
#         python3 _tools/cardsgame.py cassette →  assets/cassette/pixel-*.webp (этикетки кассеты-геймпада)
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cards80 import *
import html,random,io,math
from PIL import Image
from fontTools.ttLib import TTFont
from cardsjoke import JCSS,DP,card9
S11=sorted(json.load(open(ROOT+'/data/songs-11.json'))['songs'],key=lambda s:s['card'])
PX=''.join(f'@font-face{{font-family:{n};font-weight:100 900;src:url(data:font/woff2;base64,{base64.b64encode(open(f"{ROOT}/_tools/fonts/{f}-{s}.woff2","rb").read()).decode()}) format("woff2");unicode-range:{r}}}' for n,f in(('ps','press-start-2p'),('pf','handjet')) for s,r in(('cyrillic','U+0400-052F,U+2116'),('latin','U+0000-00FF,U+2013-201E')))
def R(x,y,w,h,c,o=1): return f'<rect x="{x}" y="{y}" width="{w+.4}" height="{h+.4}" fill="{c}"'+(f' opacity="{o}"' if o!=1 else '')+'/>'
def px(m,pal,x,y,s):
  return ''.join(R(x+i*s,y+j*s,s,s,pal[c]) for j,r in enumerate(m.strip('\n').split('\n')) for i,c in enumerate(r) if c in pal)
def T(t,x,y,z,c,f='ps',a='middle',ex=''): return f'<text x="{x}" y="{y}" font-family="{f}" font-size="{z}" fill="{c}" text-anchor="{a}" {ex}>{html.escape(t)}</text>'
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
GAL='''
......w.......w.......
......w.......w...rr..
.....ww......ww...w...
....www.....www...w...
...wwwww...wwwww..ww..
..wwwwww..wwwwww..www.
.wwwwwww.wwwwwww.wwww.
......b.......b...b...
bb....b.......b...b.bb
bbbbbbbbbbbbbbbbbbbbb.
.byybbyybbyybbyybbbb..
..bbbbbbbbbbbbbbbbb...
...ddddddddddddddd....'''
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
def city():
  o=sky(['#1b0f4a','#3c1670','#7a2390','#d0438c','#ff8a5c'],52)+R(0,520,660,140,'#1a1626');r=random.Random(8)
  for x in range(0,660,60):
    h=r.randrange(12,30)*10;o+=R(x,520-h,50,h,'#150c35')+''.join(R(x+10+a*20,520-h+20+b*30,10,10,'#ffd34d' if r.random()<.55 else '#3c2a70') for a in range(2) for b in range(int((h-20)/30)))
  return o+R(0,520,660,10,'#ff5fa8')+''.join(R(x,590,60,10,'#ffd34d') for x in range(0,660,120))+px(CAR,{'c':'#e8413b','w':'#9fe8ff','k':'#0c0a14','y':'#fff0a0'},230,484,10)
def valley():
  o=sky(['#2c4a6e','#4a7593','#86a9b0','#c9cfae'],50)+hills(9,40,16,'#4f6d76')+hills(4,48,12,'#33505a')+hills(7,56,6,'#1f3a3c')
  for x,h in((40,15),(90,20),(560,22),(610,16),(510,13)): o+=''.join(R(x-k*10,540-h*10+k*20,20*k+10,20,'#122626') for k in range(1,h//2))+R(x,500,10,60,'#122626')
  return o+R(290,330,80,120,'#101c22')+R(270,310,20,140,'#101c22')+R(370,290,20,160,'#101c22')+''.join(R(x,300,10,20,'#101c22') for x in(290,320,350))+R(320,380,20,30,'#ffcf5c')
def space():
  o=sky(['#0a0a24','#0e0d33','#1a1250','#2a1766'])+stars(5,70,56)+''.join(R(560+x*10,400+y*10,10,10,"#e77a4a" if (x+2*y)%5 else "#c95b34") for x in range(-7,8) for y in range(-7,8) if x*x+y*y<50)+R(450,410,220,10,'#f5c58a')
  return o+px(SHIP,{'w':'#dfe6f5','b':'#3fb7ff','r':'#e8413b','y':'#ffc531'},70,370,10)+''.join(R(x,430,30,10,'#7fffd0') for x in(250,310,370))
def sea():
  o=sky(['#1d3f78','#3b78b0','#7fb9d6','#ffd9a0'],46)+R(90,330,70,70,'#fff0c0')+R(100,320,50,90,'#fff0c0')+R(80,340,90,50,'#fff0c0')+cloud(440,340,'#dff0f8')
  o+=R(0,460,660,200,'#14547e')+px(GAL,{'w':'#fff6e0','r':'#e0433c','b':'#7a4522','y':'#ffc94d','d':'#4e2a12'},270,352,9)
  return o+''.join(R(x+((y//10)%3)*30,y,50,10,c) for y,c in((470,'#2f86b0'),(490,'#1f6c98'),(510,'#2f86b0'),(530,'#1f6c98')) for x in range(-20,660,110))
TANK='''
..........gggggg..............
.........gggggggg.............
.........gggggggkkkkkkkkkkkk..
.........ggggggggg............
..gggggggggggggggggggggggg....
.gggggggggggggggggggggggggg...
.dddddddddddddddddddddddddd...
.dkkdkkdkkdkkdkkdkkdkkdkkdd...
..dddddddddddddddddddddddd....'''
REAR='''
......cccccccccc......
.....cwwwwwwwwwwc.....
....cwwwwwwwwwwwwc....
...cccccccccccccccc...
..cccccccccccccccccc..
..crrccccccccccccrrc..
..crrcckkkkkkkkccrrc..
..cccccccccccccccccc..
..kkkk..........kkkk..
..kkkk..........kkkk..'''
FITE='''
.....hhh......
....hhhhh.....
....hggkg.....
....rrrrrr....
.....gggg.....
...wwwwwww....
..wwwwwwwwgggg
..wwwwwwww....
..g.kkkkkk....
..g.wwwwww....
....wwwwwww...
...wwww.wwww..
..wwww...www..
..ggg.....ggg.'''
def flip(s): return '\n'.join(r[::-1] for r in s.strip('\n').split('\n'))
def race():
  o=sky(['#2a1a5e','#7a2f8f','#e0567c','#ff9a5c','#ffd27a'],46)+R(290,330,80,70,'#fff0b0')+R(280,340,100,50,'#fff0b0')+hills(3,46,10,'#4a2560')+hills(8,46,5,'#2e1745')+R(0,460,660,200,'#2f7d4a')
  for k in range(20):
    y=460+k*10;w=30+k*26;o+=R(0,y,660,10,'#2f7d4a' if (k//2)%2 else '#379057')+R(round((330-w)/10)*10,y,round(2*w/10)*10,10,'#3a3944')+R(round((330-w)/10)*10,y,10+k//5*10,10,'#fff' if (k//2)%2 else '#e0433c')+R(round((330+w)/10)*10-(k//5)*10,y,10+k//5*10,10,'#fff' if (k//2)%2 else '#e0433c')+(R(325-k//4*5,y,10+k//4*10,10,'#ffe27a') if (k//2)%2 else '')
  return o+px(REAR,{'c':'#e8413b','w':'#9fe8ff','r':'#ffd34d','k':'#15131c'},264,440,6)
def house():
  o=sky(['#1c2452','#34407a','#6a5a96','#c98a8f'],50)+stars(11,26,34)+R(540,320,60,60,'#fff3c4')+R(560,310,50,50,'#34407a',0)+hills(6,50,5,'#2a3a52')+R(0,500,660,160,'#3f8a4c')+R(0,500,660,10,'#62b368')
  for k in range(10): o+=R(200-k*10+0,400-90+k*9,180+k*20,10,'#a5432f')
  o+=R(130,400,320,110,'#f0dcb0')+R(130,400,320,10,'#c9a86c')+R(250,430,60,80,'#6b4023')+R(296,468,8,8,'#ffd34d')
  for x in(160,350): o+=R(x,425,60,50,'#fff')+R(x+6,431,48,38,'#ffd86a')+R(x+27,431,6,38,'#fff')
  o+=R(390,330,30,50,'#8a3626')+R(540,420,20,90,'#5a3a20')+''.join(R(x,y,w,20,'#2f6b3c') for x,y,w in((510,400,90),(500,380,100),(520,360,70),(530,345,50)))
  return o+''.join(R(x,478,12,32,'#fff')+R(x-4,486,26,6,'#fff') for x in range(0,120,26))+''.join(R(x,478,12,32,'#fff')+R(x-4,486,26,6,'#fff') for x in range(590,660,26))
def arena():
  o=sky(['#5a1f3c','#a3362f','#e2703a','#ffb45c'],50)+R(270,320,120,120,'#ffe08a')+R(260,340,140,80,'#ffe08a')+hills(12,48,9,'#7a2a3c')
  for x in(20,580): o+=R(x,290,60,220,'#3a1626')+R(x-10,290,80,16,'#5a2336')+R(x-10,490,80,20,'#5a2336')+''.join(R(x+12+a*16,306,6,184,'#4a1c30') for a in range(3))
  o+=R(0,510,660,150,'#3b1b2c')+R(0,510,660,10,'#8a4a4a')
  p={'h':'#1b1420','g':'#f0c09a','k':'#15131c','w':'#fff','r':'#e0433c'}
  return o+px(FITE,p,170,412,7)+px(flip(FITE),dict(p,w='#3f6fd0',r='#ffd34d',h='#7a4a22'),392,412,7)
def war():
  o=sky(['#3c4046','#5f605c','#93876f','#c9a878'],50)+hills(5,49,8,'#54503f')
  for x,h in((30,130),(90,90),(540,150),(600,100)): o+=R(x,510-h,50,h,'#2f2d2a')+''.join(R(x+10+a*20,510-h+20+b*30,10,14,'#93876f') for a in range(2) for b in range(h//40))+R(x+30,510-h,20,20,'#736b58')
  o+=R(0,510,660,150,'#4a4232')+R(0,510,660,10,'#6b5f45')
  for x,y,s in((470,330,1),(440,300,.7)): o+=''.join(R(x+a*10*s,y+b*10*s,10*s,10*s,'#ffd34d' if a*a+b*b<6 else '#ff7a2e' if a*a+b*b<14 else '#8a3a22') for a in range(-5,6) for b in range(-5,6) if a*a+b*b<22+(a*b)%5)
  return o+px(TANK,{'g':'#8fa34a','d':'#55632c','k':'#1b1e12'},130,438,8)
def domes():
  o=sky(['#1a1446','#3a2370','#7a3a8c','#e07a7a'],50)+stars(21,36,36)
  def dome(x,w,h,c1,c2,b='#d8402f'):
    q=R(x,510-h,w,h,b)+R(x,510-h,w,8,'#fff')+''.join(R(x+8+i*16,510-h+22,8,26,'#4a1620') for i in range(w//16))
    for k,ww in enumerate((1.0,1.25,1.35,1.3,1.1,.8,.5,.25)):
      W=round(w*ww/10)*10;y=510-h-(k+1)*10
      q+=''.join(R(x+w/2-W/2+i*10,y,10,10,c1 if ((i+k)//2)%2 else c2) for i in range(W//10))
    return q+R(x+w/2-4,510-h-112,8,32,'#ffd34d')+R(x+w/2-12,510-h-100,24,8,'#ffd34d')
  o+=dome(60,70,90,'#3fb7a0','#ffd34d')+dome(530,70,90,'#3f7fe0','#fff')+dome(160,80,120,'#3f7fe0','#fff')+dome(420,80,120,'#3fb36a','#ffd34d')+dome(280,100,150,'#ffc531','#e8413b')
  return o+R(0,510,660,150,'#3b2a3c')+R(0,510,660,10,'#8a5a6a')
def tunnel():
  o=R(0,0,660,660,'#15161c')
  for k,(r,c) in enumerate(((330,'#23252e'),(290,'#1b1d25'),(250,'#272a34'),(205,'#1b1d25'),(160,'#2a2d38'),(115,'#101118'))):
    o+=''.join(R(330-round((r*r-y*y)**.5/10)*10,420+y,2*round((r*r-y*y)**.5/10)*10,10,c) for y in range(-int(r//10)*10,int(r*.4//10)*10,10))
  for x in(110,520): o+=R(x,330,30,10,'#ffd86a')+R(x-20,340,70,30,'#ffd86a',.22)
  o+=R(0,510,660,150,'#1a1a20')
  for k in range(6): y=470+k*12;w=70+k*52;o+=R(330-w,y,2*w,6,'#4a3526')
  for k in range(9): o+=R(round((290-k*19)/5)*5,462+k*8,8+k*2,9,'#9aa0ae')+R(round((362+k*17)/5)*5,462+k*8,8+k*2,9,'#9aa0ae')
  o+=R(270,360,120,110,'#2f5a8c')+R(260,370,140,90,'#2f5a8c')+R(282,376,96,36,'#9fe8ff')+R(326,376,8,36,'#2f5a8c')+R(260,436,140,10,'#e0433c')
  return o+R(276,420,24,14,'#fff6c8')+R(360,420,24,14,'#fff6c8')+R(262,412,52,30,'#fff6c8',.3)+R(346,412,52,30,'#fff6c8',.3)
def ruins():
  o=sky(['#3f8fc8','#7fc0dc','#f2dca0','#ffc46a'],50)+R(90,320,70,70,'#fff3c4')
  for cx,top,c,d in((470,310,'#d8a04a','#b27a30'),(300,370,'#c98f3c','#a46d28')):
    for k in range((510-top)//10): o+=R(cx-10-k*10,top+k*10,10+k*10,10,c)+R(cx,top+k*10,10+k*10,10,d)
  o+=R(0,500,660,160,'#e2b25c')+R(0,500,660,10,'#f2cf86')
  for x,h in((40,110),(110,70),(180,120)): o+=R(x,500-h,40,h,'#c9a46a')+R(x-6,500-h,52,12,'#e2c48c')+R(x-6,490,52,14,'#e2c48c')+R(x+10,512-h,6,h-26,'#a8844e')+R(x+24,512-h,6,h-26,'#a8844e')
  return o+px(KNIGHT,{'c':'#b07a3a','g':'#f0c09a','k':'#1b1b28','r':'#3f7f5a','s':'#e8e8f0','b':'#6b4422','d':'#4a3422'},400,424,6)
def jungle():
  o=sky(['#12404a','#1f6a5c','#4aa06a','#b8d88a'],50)+hills(14,48,14,'#1f5a48')+hills(15,52,8,'#17453a')
  def palm(x,h,s=1):
    q=''.join(R(x+(k//3)*4,510-k*10,18,10,'#7a5228' if k%2 else '#94683a') for k in range(h//10));X=x+(h//30)*4;Y=510-h
    for dx,dy in((-1,0),(1,0),(-1,-1),(1,-1)):
      q+=''.join(R(X+dx*(k*11),Y+dy*22-10+int((k-2)**2*(1.6 if not dy else 1.1)),14,16,'#2f9a4a' if k%2 else '#3fb85a') for k in range(0,8))
    return q
  o+=palm(70,170)+palm(540,190)+palm(440,120)+R(0,510,660,150,'#5a3a22')+R(0,510,660,14,'#4fb85a')+''.join(R(x,500,10,10,'#4fb85a') for x in range(0,660,30))
  return o+px(COIN,{'a':'#ffc531','b':'#fff0a0'},300,380,6)+px(COIN,{'a':'#ffc531','b':'#fff0a0'},350,380,6)+px(BLOB,{'v':'#e0703a','w':'#fff','k':'#2a1008'},290,444,6)
SC=dict(day=day,dungeon=dungeon,space=space,city=city,valley=valley,sea=sea,race=race,house=house,arena=arena,war=war,domes=domes,tunnel=tunnel,ruins=ruins,jungle=jungle)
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
MZ=[99,99]
def name2(g,t,x,y,w,h,c1,c2,mx=104):
  """Название во всю ширину поля: одна или две строки — что выходит крупнее."""
  best=None
  for n in(1,2):
    for z in range(mx,24,-1):
      L=wrapw(g,w,z)
      if len(L)<=n and max(map(tw,L))*z<=w and len(L)*z*.78+max(36,z*.5)*1.02<=h:
        if not best or z>best[0]*1.12: best=(z,L)
        break
  z,L=best;z2=min(58,max(44,int(z*.56)))
  while tw(t)*z2>w: z2-=1
  MZ[0]=min(MZ[0],z);MZ[1]=min(MZ[1],z2)
  H=len(L)*z*.78+z2*.98;y0=y+(h-H)/2
  return ''.join(T(l,x+w/2,round(y0+z*.68+i*z*.78,1),z,c1,'pf') for i,l in enumerate(L))+T(t,x+w/2,round(y0+len(L)*z*.78+z2*.72,1),z2,c2,'pf')
def year(y,cx,cy,z,c,s): return ''.join(T(str(y),cx+d,cy+e,z,s) for d,e in((8,8),(0,8),(8,0)))+T(str(y),cx,cy,z,c)
def win(x,y,w,h,a='#0b0b1c',b='#fff'): return R(x+12,y,w-24,h,a)+R(x,y+12,w,h-24,a)+R(x+18,y+8,w-36,7,b)+R(x+18,y+h-15,w-36,7,b)+R(x+8,y+18,7,h-36,b)+R(x+w-15,y+18,7,h-36,b)+''.join(R(a_,c_,7,7,b) for a_ in(x+13,x+w-20) for c_ in(y+13,y+h-20))
K='#0b0b1c'
def bgback(k): return f'<g transform="translate(0 -70)">{SC[k]()}</g>'+R(0,522,660,138,K)+''.join(px(HEART,{"a":"#e8413b","b":"#ffb0a8"},24+i*42,22,5) for i in range(3))+win(10,452,640,198)
def bgfront(): return sky(['#0a0a24','#0e0d33','#1a1250','#2a1766'])+stars(7,90,66)+win(132,116,396,396)+R(156,140,348,348,'#fffaf0')
B11={}
async def paint():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=await b.new_page(viewport={'width':660,'height':660},device_scale_factor=4/3)
    for n,svg in [(k,bgback(k)) for k in SC]+[('front',bgfront())]:
      await pg.set_content(f'<style>body{{margin:0}}</style><svg width="660" height="660" viewBox="0 0 660 660" shape-rendering="crispEdges">{svg}</svg>')
      im=Image.open(io.BytesIO(await pg.screenshot())).convert('RGB');o=io.BytesIO();im.quantize(128).save(o,'PNG',optimize=True);B11['px'+n]='data:image/png;base64,'+base64.b64encode(o.getvalue()).decode()
      # для чёрно-белой печати: та же сцена светло-серым, окошко белое
      if n!='front':
        g=im.convert('L').point(lambda v:int(150+v*.41));q=Image.new('L',g.size,255);q.paste(g.crop((0,0,880,round(470*4/3))),(0,0));o=io.BytesIO();q.quantize(24).save(o,'PNG',optimize=True);B11['pg'+n]='data:image/png;base64,'+base64.b64encode(o.getvalue()).decode()
    await b.close()
def gcss(): return ''.join(f'.B{n}{{background-image:url({u})}}' for n,u in B11.items())
def gback(s,col=1):
  k=s['scene'];n=f'№{s["card"]}';y=str(s['year'])
  if col: return card9('px'+k,T(n,640,48,24,K,'ps','end')+T(n,637,45,24,'#fff','ps','end')+year(y,330,222,146,'#fff',K)+name2(s['artist'],s['title'],40,474,580,152,'#fff','#ffd34d'),'',K)
  st='stroke="#fff" stroke-width="18" stroke-linejoin="miter" style="paint-order:stroke"'
  return card9('pg'+k,T(n,637,45,24,'#000','ps','end','stroke="#fff" stroke-width="8" style="paint-order:stroke"')+T(y,330,222,146,'#000','ps','middle',st)+f'<g shape-rendering="crispEdges">{win(10,452,640,198,"#fff","#000")}</g>'+name2(s['artist'],s['title'],40,474,580,152,'#000','#000'),'','#fff')
def gfront(s,col=1):
  q=f'<div style="position:absolute;left:174px;top:158px;width:312px;height:312px">{qr(s["code"],37).replace("37mm","312px")}</div>'
  if col: return card9('pxfront',T('ИГРОТЕКА',335,97,74,K)+T('ИГРОТЕКА',330,92,74,'#ffd34d')+T('PRESS START',334,604,44,K)+T('PRESS START',330,600,44,'#fff'),q,K)
  return card9('none',T('ИГРОТЕКА',330,92,74,'#000')+f'<g shape-rendering="crispEdges">{win(132,116,396,396,"#fff","#000")}</g>'+T('PRESS START',330,600,44,'#000'),q,'#fff')
def sheet11(cards,front_,col,n,tot):
  cells=bg=m=''
  for i,s in enumerate(cards):
    r,c=divmod(i,3); c=c if front_ else 2-c   # оборот зеркально: переворот по длинному краю
    if col: bg+=f'<div style="position:absolute;left:{GX+c*CARD-BL}mm;top:{GY+r*CARD-BL}mm;width:{CARD+2*BL}mm;height:{CARD+2*BL}mm;background:{K}"></div>'
    cells+=f'<div style="position:absolute;left:{GX+c*CARD}mm;top:{GY+r*CARD}mm">{(gfront if front_ else gback)(s,col)}</div>'
  for i in range(4):
    x=GX+i*CARD
    for t in (GY-BL-5,GY+4*CARD+BL+1): m+=f'<i style="left:{x-.1}mm;top:{t}mm;width:.2mm;height:4mm"></i>'
  for i in range(5):
    y=GY+i*CARD
    for l in (.5,207): m+=f'<i style="top:{y-.1}mm;left:{l}mm;height:.2mm;width:2.5mm"></i>'
  return f'<section class="{"neon" if col else "bw"}">{bg}{cells}{m}<div class="lb">HITSTAR RUS · Игротека · {"цветные" if col else "чёрно-белые"} · лист {n} из {tot} · {"Лицо" if front_ else "Оборот"}</div></section>'
async def main11():
  P=[S11[i:i+12] for i in range(0,len(S11),12)];await paint()
  h=''.join(sheet11(c,f,col,i+1,len(P)) for col in (0,1) for i,c in enumerate(P) for f in (True,False))
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=await b.new_page(viewport={'width':900,'height':1200})
    await pg.set_content(f'<!doctype html><html lang="ru"><meta charset="utf-8"><title>Hitstar RUS — Игротека</title><style>{PX+CSS+JCSS+DP+gcss()}</style><body>{h}</body></html>',timeout=180000)
    await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(2500);print('самые мелкие, мм: игра',MZ[0]/10,'мелодия',MZ[1]/10)
    await pg.pdf(path=ROOT+'/print/hitstar-rus-koloda-11.pdf',width='210mm',height='297mm',print_background=True,prefer_css_page_size=True);await b.close()
# ---------- этикетки кассеты-геймпада: лицо 254×112, оборот 254×124 (в четыре раза крупнее); на обороте сцена десятилетия
DEC={6:'day',7:'dungeon',8:'city',9:'valley',10:'space'}
def label11(e=None):
  if e is None:
    H=448;o=R(0,0,1016,H,'#fbf4e2')+R(0,0,1016,140,'#b02a33')+R(0,140,1016,10,'#7e1820')+R(0,392,1016,19,'#e9c436')+R(0,411,1016,19,'#d8453f')+R(0,430,1016,18,'#2f63c6')
    o+=T('ИГРОТЕКА',514,121,100,'#6d1119')+T('ИГРОТЕКА',508,115,100,'#ffd34d')
    d='M62 218h34v36h34v34h-34v36h-34v-36h-34v-34h34z'
    o+=f'<g shape-rendering="auto"><path d="{d}" transform="translate(6 8)" opacity=".22"/><path d="{d}" fill="#23222b"/><path d="M62 221h34M28 257h34M96 257h34" stroke="#6a6878" stroke-width="6"/><circle cx="79" cy="271" r="12" fill="#15141b"/>'
    for x,y in((916,322),(968,246)): o+=f'<circle cx="{x+5}" cy="{y+7}" r="30" opacity=".22"/><circle cx="{x}" cy="{y}" r="30" fill="#c9303a"/><path d="M{x-18} {y-8}a20 20 0 0 1 24 -11" stroke="#ff9a9a" stroke-width="8" fill="none" stroke-linecap="round"/>'
    return o+'</g>',H
  # год закрывает середину, поэтому фигурки стоят по краям
  global px
  keep=px;px=lambda *a:''
  try: s=sky(['#0a0a24','#0e0d33','#1a1250','#2a1766'])+stars(5,110,52) if DEC[e]=='space' else SC[DEC[e]]()
  finally: px=keep
  kn={'c':'#c9d3e0','g':'#f0c09a','k':'#1b1b28','r':'#e0433c','s':'#f6f8ff','b':'#a86a2c','d':'#5a6478'};a=b=''
  if e==6: a=px(KNIGHT,kn,24,74,11);b=px(BLOB,{'v':'#9a53e0','w':'#fff','k':'#1b1030'},852,98,11)
  if e==7: a=px(KNIGHT,dict(kn,s='#9fe8ff'),24,66,11);b=px(BLOB,{'v':'#58c46a','w':'#fff','k':'#10301a'},852,90,11)
  if e==8: b=px(CAR,{'c':'#e8413b','w':'#9fe8ff','k':'#0c0a14','y':'#fff0a0'},846,146,9);a=R(0,40,166,182,'#150c35')+''.join(R(20+c*46,62+r*40,20,20,'#ffd34d' if (c*3+r*5)%4 else '#3c2a70') for c in range(3) for r in range(4))
  if e==10: a=px(SHIP,{'w':'#dfe6f5','b':'#3fb7ff','r':'#e8413b','y':'#ffc531'},16,54,10);b=''.join(R(932+x*10,110+y*10,10,10,'#e77a4a' if (x+2*y)%5 else '#c95b34') for x in range(-5,6) for y in range(-5,6) if x*x+y*y<28)+R(862,106,140,10,'#f5c58a')
  return f'<g transform="translate(0 {dict([(10,-330),(9,-440)]).get(e,-572)}) scale(1.5394)">{s}</g>'+a+b+R(0,236,1016,260,'#fbf4e2')+R(0,236,1016,10,'#17161e'),496
async def cassette():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=await b.new_page(viewport={'width':1016,'height':496})
    for n,e in [('front',None)]+[(f'b{e}',e) for e in DEC]:
      s,H=label11(e);await pg.set_content(f'<meta charset=utf-8><style>{PX}body{{margin:0}}</style><svg width="1016" height="{H}" viewBox="0 0 1016 {H}" shape-rendering="crispEdges">{s}</svg>');await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(200)
      Image.open(io.BytesIO(await pg.screenshot(clip=dict(x=0,y=0,width=1016,height=H)))).convert('RGB').save(f'{ROOT}/assets/cassette/pixel-{n}.webp',quality=90,method=6)
    await b.close()
if __name__=='__main__': asyncio.run(cassette() if sys.argv[1:]==['cassette'] else main11())
