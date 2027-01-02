# Второй круг макетов: картридж ×3 с неоновой кассетой, «Экран игры» с кассетой-геймпадом
from mock import *
import mock
_n=[0]
def uid(p='u'): _n[0]+=1;return f'{p}{_n[0]}'
def LG(stops,x2=0,y2=1):
  i=uid('g');return i,f'<linearGradient id="{i}" x1="0" y1="0" x2="{x2}" y2="{y2}">'+''.join(f'<stop offset="{o}" stop-color="{c}"'+(f' stop-opacity="{a[0]}"' if a else '')+'/>' for o,c,*a in stops)+'</linearGradient>'
def RR(x,y,w,h,r,c,ex=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" {ex}/>'
def space2():
  o=sky(['#0a0a24','#0e0d33','#1a1250','#2a1766'])+stars(5,70,56)+''.join(R(560+x*10,400+y*10,10,10,"#e77a4a" if (x+2*y)%5 else "#c95b34") for x in range(-7,8) for y in range(-7,8) if x*x+y*y<50)+R(450,410,220,10,'#f5c58a')
  return o+px(SHIP,{'w':'#dfe6f5','b':'#3fb7ff','r':'#e8413b','y':'#ffc531'},70,370,10)+''.join(R(x,430,30,10,'#7fffd0') for x in(250,310,370))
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
def sea():
  o=sky(['#1d3f78','#3b78b0','#7fb9d6','#ffd9a0'],46)+R(90,330,70,70,'#fff0c0')+R(100,320,50,90,'#fff0c0')+R(80,340,90,50,'#fff0c0')+cloud(440,340,'#dff0f8')
  o+=R(0,460,660,200,'#14547e')+px(GAL,{'w':'#fff6e0','r':'#e0433c','b':'#7a4522','y':'#ffc94d','d':'#4e2a12'},270,352,9)
  return o+''.join(R(x+((y//10)%3)*30,y,50,10,c) for y,c in((470,'#2f86b0'),(490,'#1f6c98'),(510,'#2f86b0'),(530,'#1f6c98')) for x in range(-20,660,110))
SC2=[mock.day,mock.dungeon,space2,mock.city,mock.valley,sea]
def scene(k,x,y,w,h,r=0,bottom=534):
  i=uid('s');z=w/660
  return f'<clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/></clipPath><g clip-path="url(#{i})" shape-rendering="crispEdges"><g transform="translate({x} {y+h-bottom*z:.1f}) scale({z:.4f})">{SC2[k]()}</g></g>'
def name2(g,t,x,y,w,h,c1,c2,mx=104):
  """Название во всю ширину поля: одна или две строки — что выходит крупнее."""
  best=None
  for n in(1,2):
    for z in range(mx,24,-1):
      L=wrapw(g,w,z)
      if len(L)<=n and max(map(tw,L))*z<=w and len(L)*z*.78+max(36,z*.5)*1.02<=h:
        if not best or z>best[0]*1.12: best=(z,L)
        break
  z,L=best;z2=min(58,max(40,int(z*.56)))
  while tw(t)*z2>w: z2-=1
  H=len(L)*z*.78+z2*.98;y0=y+(h-H)/2
  return ''.join(T(l,x+w/2,round(y0+z*.68+i*z*.78,1),z,c1,'pf') for i,l in enumerate(L))+T(t,x+w/2,round(y0+len(L)*z*.78+z2*.72,1),z2,c2,'pf')
def num(n,x,y,c,z=17,a='end'): return T(f'№{n}',x,y,z,c,'ps',a)
PL=[('#f2cf4f','#d9ae25','#9a7413'),('#b9bac6','#9596a4','#5f606e'),('#8d6ae0','#6a45c4','#3f2486'),('#4a86ea','#2f63c6','#1a3c86'),('#58596a','#3c3d4b','#1f2029'),('#ec5a50','#cb3a33','#842019')]
def plast(k): return LG([(0,PL[k][0]),(.18,PL[k][1]),(.85,PL[k][1]),(1,PL[k][2])])
def chk(c,o): return ''.join(R(x*30,y*30,30,30,c,o) for x in range(22) for y in range(22) if (x+y)%2)
# ---- А. Классика: крупный картридж, наклейка почти во всю карту
def shellA(k,inner,no=None):
  i,d=plast(k);a,b,c=PL[k];o=f'<defs>{d}</defs>'+R(0,0,660,660,'#191821')+chk('#fff',.025)
  o+=f'<path d="M84 592H576V650H84z" fill="{c}"/>'+''.join(RR(x,606,24,44,3,'#f0c65a')+R(x,606,24,8,'#fff0b8') for x in range(104,540,38))
  o+=f'<path d="M34 12H626Q644 12 644 30V586Q644 602 628 602H32Q16 602 16 586V30Q16 12 34 12z" fill="url(#{i})"/><path d="M19 586V30Q19 15 34 15H626Q641 15 641 30" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="5"/><path d="M641 34V586Q641 599 628 599H32" fill="none" stroke="#000" stroke-opacity=".28" stroke-width="6"/>'
  for x in(*range(44,178,24),*range(492,626,24)): o+=RR(x,32,11,48,5,c)+RR(x+9,34,4,44,2,a)
  o+=RR(196,30,268,52,10,c)+f'<path d="M206 84H454" stroke="{a}" stroke-width="3"/>'+T('ИГРОТЕКА',331,68,28,a)
  return o+RR(38,94,584,492,16,c)+inner
def shine(x,y,w,h): i=uid('s');return f'<clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12"/></clipPath><g clip-path="url(#{i})"><path d="M{x+w*.62} {y}h{w*.16}l-{h*.7} {h}h-{w*.16}z" fill="#fff" opacity=".10"/><path d="M{x+w*.84} {y}h{w*.05}l-{h*.7} {h}h-{w*.05}z" fill="#fff" opacity=".10"/></g>'
def bA(y,g,t,k,n): return shellA(k,scene(k,44,100,572,300,12)+R(44,386,572,20,PL[k][1])+R(44,406,572,160,'#fbf4e2')+RR(44,550,572,30,12,'#fbf4e2')+year(y,330,240,124,'#fff','#0b0b1c')+num(n,646,640,'#8d8ca0')+name2(g,t,66,408,528,166,'#17161e','#b02a33')+shine(44,100,572,300),n)
def fA(): return shellA(1,RR(44,100,572,480,12,'#b02a33')+f'<g shape-rendering="crispEdges">{"".join(R(44+x*26,100+y*26,26,26,"#c43a41") for x in range(22) for y in range(19) if (x+y)%2 and 1)}</g>'+RR(150,126,360,360,10,'#fffaf0')+qr(172,148,316)+T('PRESS START',333,553,38,'#5c0f16')+T('PRESS START',330,550,38,'#ffd34d'))
# ---- Б. Картридж вставлен в приставку, название на табло
def con(k,inner,disp):
  i,d=plast(k);a,b,c=PL[k];j,e=LG([(0,'#f4f1ea'),(.5,'#d9d5cb'),(1,'#a8a398')])
  o=f'<defs>{d}{e}</defs>'+R(0,0,660,660,'#2a2f55')+chk('#fff',.035)
  o+=f'<path d="M70 10H590Q606 10 606 26V440H54V26Q54 10 70 10z" fill="url(#{i})"/><path d="M57 440V26Q57 13 70 13H590Q603 13 603 26" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="5"/>'
  for x in(*range(78,190,22),*range(482,590,22)): o+=RR(x,24,10,30,5,c)
  o+=T('ИГРОТЕКА',330,51,25,c)+RR(74,64,512,400,12,c)+inner
  o+=f'<rect y="424" width="660" height="240" fill="url(#{j})"/><rect y="424" width="660" height="5" fill="#fff"/><path d="M36 424H624L606 440H54z" fill="#1a1922"/>'
  return o+RR(18,452,624,164,16,'#8f8a7f')+RR(22,456,616,156,13,'#0c0f16')+disp
def bB(y,g,t,k,n):
  return con(k,scene(k,80,70,500,370,10,560)+year(y,330,206,118,'#fff','#0b0b1c')+shine(80,70,500,370),name2(g,t,46,459,568,150,'#fff','#ffd34d')+RR(26,630,74,15,7,'#d8453f')+RR(112,630,74,15,7,'#9b968b')+f'<circle cx="612" cy="637" r="8" fill="#ff3b30"/>'+num(n,588,645,'#6d695f'))
def fB(): return con(5,RR(80,70,500,370,10,'#17161e')+RR(160,78,340,340,8,'#fffaf0')+qr(176,94,308),T('ИГРОТЕКА',334,560,62,'#7a1d1d')+T('ИГРОТЕКА',330,556,62,'#ffd34d')+RR(26,630,74,15,7,'#d8453f')+RR(112,630,74,15,7,'#9b968b')+f'<circle cx="612" cy="637" r="8" fill="#ff3b30"/>')
# ---- В. Прозрачный неоновый картридж
NE=[('#35e6ff','#ffe14d'),('#ff9a2e','#ffe14d'),('#b184ff','#35e6ff'),('#ff3fa4','#35e6ff'),('#6dff8a','#ffe14d'),('#35b6ff','#ffb04d')]
def glowp(d,c,w=5): return ''.join(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{s}" opacity="{o}" stroke-linejoin="round"/>' for s,o in((w*5,.12),(w*2.6,.25),(w,1)))+f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w*.3}" opacity=".8"/>'
def shellC(c,inner):
  i,d=LG([(0,c,.30),(.3,c,.12),(1,c,.24)]);P='M40 16H620Q640 16 640 36V594H582V644H78V594H20V36Q20 16 40 16z'
  o=f'<defs>{d}</defs>'+R(0,0,660,660,'#0a0716')+f'<path d="{P}" fill="url(#{i})"/>'
  o+=f'<g stroke="{c}" stroke-opacity=".5" stroke-width="3" fill="none">'+''.join(f'<path d="M{x} 612V598L{x+(-14 if x<330 else 14)} 588"/>' for x in range(112,560,38))+'</g>'+''.join(RR(x,612,24,26,3,'#f0c65a') for x in range(100,545,38))
  for x in(*range(48,170,24),*range(498,620,24)): o+=RR(x,34,9,40,4,c,'opacity=".6"')
  return o+glowp(P,c,5)+inner
def bC(y,g,t,k,n):
  a,b=NE[k];i,d=LG([(0,'#0a0716',0),(1,'#0a0716',.96)])
  return shellC(a,neon('Игротека',330,72,50,a)+num(n,650,645,a)+scene(k,40,92,580,330,14)+f'<defs>{d}</defs><rect x="40" y="330" width="580" height="93" fill="url(#{i})"/>'+RR(40,420,580,160,14,'#0a0716')+neon(str(y),330,228,122,a,'ps')+name2(g,t,52,408,556,172,'#fff',b)+f'<rect x="40" y="92" width="580" height="488" rx="14" fill="none" stroke="{a}" stroke-width="4"/>')
def fC(): return shellC('#ff3fa4',RR(40,92,580,488,14,'#0a0716')+f'<svg x="40" y="300" width="580" height="280" viewBox="0 380 660 280" preserveAspectRatio="none">{grid("#ff3fa4")}{R(0,400,660,4,"#ff3fa4")}</svg>'+RR(158,104,344,344,10,'#fffaf0')+qr(176,122,308)+neon('ИГРОТЕКА',330,540,58,'#35e6ff','ps')+f'<rect x="40" y="92" width="580" height="488" rx="14" fill="none" stroke="#ff3fa4" stroke-width="4"/>'+neon('press start',330,72,50,'#ff3fa4'))
# ---- Г. Экран игры
def win(x,y,w,h): return f'<g shape-rendering="crispEdges">'+R(x+12,y,w-24,h,'#0b0b1c')+R(x,y+12,w,h-24,'#0b0b1c')+R(x+18,y+8,w-36,7,'#fff')+R(x+18,y+h-15,w-36,7,'#fff')+R(x+8,y+18,7,h-36,'#fff')+R(x+w-15,y+18,7,h-36,'#fff')+''.join(R(a,b,7,7,'#fff') for a in(x+13,x+w-20) for b in(y+13,y+h-20))+'</g>'
def bD(y,g,t,k,n):
  return scene(k,0,0,660,660,0,730)+R(0,520,660,140,'#0b0b1c')+f'<g shape-rendering="crispEdges">{"".join(px(HEART,{"a":"#e8413b","b":"#ffb0a8"},24+i*42,22,5) for i in range(3))}</g>'+num(n,640,48,'#0b0b1c',24)+num(n,637,45,'#fff',24)+year(y,330,222,146,'#fff','#0b0b1c')+win(10,452,640,198)+name2(g,t,40,474,580,152,'#fff','#ffd34d')
mock.day0=mock.day
def fD(): return f'<g shape-rendering="crispEdges">{sky(["#0a0a24","#0e0d33","#1a1250","#2a1766"])}{stars(7,90,66)}</g>'+T('ИГРОТЕКА',335,97,74,'#0b0b1c')+T('ИГРОТЕКА',330,92,74,'#ffd34d')+win(132,116,396,396)+R(156,140,348,348,'#fffaf0')+qr(176,160,308)+T('PRESS START',334,604,44,'#0b0b1c')+T('PRESS START',330,600,44,'#fff')
# ---- Кассеты
def cas2(stops,dk,rim,label,front=True,glow=None,scr='#d5d2ca'):
  i,d=LG(stops);j=uid('l')
  o=f'<svg viewBox="-8 -8 302 196" width="600" style="display:block;flex:none;filter:drop-shadow(0 12px 18px rgba(0,0,0,.6))"><defs>{d}</defs><clipPath id="{j}"><rect x="14" y="12" width="258" height="116" rx="6"/></clipPath>'
  if glow: o+=''.join(f'<rect x="1" y="1" width="284" height="178" rx="11" fill="none" stroke="{glow}" stroke-width="{w}" opacity="{a}"/>' for w,a in((12,.12),(7,.25)))
  o+=f'<rect width="286" height="180" rx="11" fill="url(#{i})"/><rect x="1.200" y="1.200" width="283.600" height="177.600" rx="10" fill="none" stroke="{rim}" stroke-width="2"/><path d="M58 180L68 138H218L228 180z" fill="{dk}"/><path d="M58 180L68 138H218L228 180" fill="none" stroke="{rim}" stroke-opacity=".6" stroke-width="1.200"/>'
  o+=''.join(f'<circle cx="{x}" cy="{y}" r="4" fill="{scr}"/><path d="M{x-2.5} {y-1.2}l5 2.400" stroke="#444" stroke-width="1.200"/>' for x,y in((8,8),(278,8),(8,172),(278,172),(143,150)))+''.join(f'<circle cx="{x}" cy="166" r="4.500" fill="#08070d"/>' for x in(88,112,174,198))
  return o+f'<g clip-path="url(#{j})">{label}</g><rect x="14" y="12" width="258" height="116" rx="6" fill="none" stroke="{glow or "#00000055"}" stroke-width="1.400"/>'+(reels(143,91)+(f'<rect x="68" y="66" width="150" height="50" rx="25" fill="none" stroke="{glow}" stroke-width="2"/>' if glow else '') if front else '')+'</svg>'
def sc(s,x=14,y=12,z=.391): return f'<g transform="translate({x} {y}) scale({z})">{s}</g>'
def ttl(c,y=124,z=70): return sc(neon('ИГРОТЕКА',330,y,z,c,'ps'))
def NL1():
  i,d=LG([(0,'#ffe14d'),(.55,'#ff7a5c'),(1,'#ff3fa4')])
  sun=f'<defs>{d}</defs><circle cx="330" cy="222" r="128" fill="url(#{i})"/>'+''.join(R(190,y,280,h,'#1a0b3d') for y,h in((196,7),(216,9),(238,11),(262,14),(290,18)))
  return R(14,12,258,116,'#1a0b3d')+sc(sun+R(0,246,660,80,'#10062a')+f'<g transform="translate(0 -154)">{grid("#ff3fa4")}{R(0,400,660,5,"#ff3fa4")}</g>'+f'<g shape-rendering="crispEdges">{px(SHIP,{"w":"#dfe6f5","b":"#3fb7ff","r":"#e8413b","y":"#ffc531"},24,130,6)}{"".join(px(HEART,{"a":"#ff3fa4","b":"#ffc0e0"},564,y,8) for y in(136,))}</g>')+ttl('#35e6ff',98,68)
def _city():
  a=mock.CAR;mock.CAR='';o=mock.city();mock.CAR=a;return o
SC2.append(_city)
def NL2(): return scene(6,14,12,258,116,0,540)+R(14,12,258,116,'#0a0420',.18)+sc(R(0,0,660,112,'#0a0420',.72))+ttl('#ff3fa4',90,70)
def NL3():
  bulbs=''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="{c}"/><circle cx="{x}" cy="{y}" r="12" fill="{c}" opacity=".22"/>' for i,(x,y) in enumerate([(x,y) for y in(16,281) for x in range(18,660,26)]+[(x,y) for x in(18,642) for y in range(42,270,26)]) for c in(['#ffe14d','#ff3fa4'][i%2],))
  pad=glowp('M72 158h26v26h26v26h-26v26h-26v-26h-26v-26h26z','#35e6ff',5);bt=''.join(f'<circle cx="{x}" cy="{y}" r="18" fill="{c}" opacity=".3"/><circle cx="{x}" cy="{y}" r="18" fill="none" stroke="{c}" stroke-width="6"/>' for x,y,c in((560,222,'#ff3fa4'),(596,168,'#ffe14d')))
  return R(14,12,258,116,'#0d0930')+sc(bulbs+pad+bt)+ttl('#35e6ff',104,66)
def NL4():
  return R(14,12,258,116,'#fbf4e2')+R(14,12,258,42,'#b02a33')+R(14,52,258,3,'#7e1820')+''.join(R(14,y,258,4.4,c) for y,c in((115,'#e9c436'),(119.4,'#d8453f'),(123.8,'#2f63c6')))+T('ИГРОТЕКА',144.5,44.5,27,'#6d1119')+T('ИГРОТЕКА',143,43,27,'#ffd34d')+'<g><path d="M36 69h12v12h12v12h-12v12h-12v-12h-12v-12h12z" fill="#000" opacity=".25" transform="translate(1.500 2)"/><path d="M36 69h12v12h12v12h-12v12h-12v-12h-12v-12h12z" fill="#23222b"/><path d="M36 69h12M24 81h12M48 81h12" stroke="#6a6878" stroke-width="1.600"/><circle cx="42" cy="87" r="4" fill="#15141b"/></g>'+''.join(f'<circle cx="{x+1}" cy="{y+1.8}" r="9" fill="#000" opacity=".25"/><circle cx="{x}" cy="{y}" r="9" fill="#c9303a"/><path d="M{x-5.5} {y-3}a6.500 6.500 0 0 1 8 -3.400" stroke="#ff9a9a" stroke-width="2" fill="none" stroke-linecap="round"/>' for x,y in((234,96),(256,80)))
def ans(k,y,g,t,c1,c2,neo=None,paper=None):
  z=lambda s:sc(s,14,12,.391);h=116/.391
  o=scene(k,14,12,258,116,0,500)
  return o+z(R(0,140,660,160,paper or '#0a0716',1 if paper else .9)+(neon(str(y),330,118,100,neo,'ps') if neo else year(y,330,118,100,'#fff','#0b0b1c'))+name2(g,t,20,146,620,142,c1,c2))
NS=lambda a,b,c:[(0,a),(.5,b),(1,c)]
K1=dict(stops=NS('#4a2a8c','#2c1660','#1a0b3d'),dk='#150830',rim='#9a6cff',glow='#ff3fa4',scr='#b9a4e8')
K2=dict(stops=NS('#26244a','#12102a','#0a0818'),dk='#07060f',rim='#5a4fb0',glow='#35e6ff',scr='#9aa4d8')
K3=dict(stops=NS('#1b3f8c','#112766','#0a163f'),dk='#081033',rim='#4f8cff',glow='#ffe14d',scr='#a9c2f0')
K4=dict(stops=NS('#d6d5de','#a9a8b5','#80808e'),dk='#6c6c7a',rim='#efeef4',scr='#e8e7ee')
E1=[(1991,'Sonic the Hedgehog','Green Hill Zone',0,12),(1999,'Heroes of Might and Magic III','Main Menu Theme',1,38),(2002,'GTA: Vice City','Vice City Theme',3,51)]
E2=[(2007,'S.T.A.L.K.E.R.','Dirge for the Planet',4,64),(2000,'Корсары: Проклятье дальних морей','Главная тема',5,43),(2002,'Космические рейнджеры','Главная тема',2,52)]
E3=[(1996,'Quake','Quake Theme',1,31),(1998,'Петька и Василий Иванович спасают галактику','Главная тема',0,35),(2002,'GTA: Vice City','Vice City Theme',3,51)]
E4=[(2011,'The Elder Scrolls V: Skyrim','Dragonborn',4,75),(1995,'Worms','Wormsong',0,27),(2000,'Корсары: Проклятье дальних морей','Главная тема',5,43)]
sv=lambda s:f'<svg viewBox="0 0 660 660" width="440" height="440" style="border-radius:22px;box-shadow:0 10px 22px rgba(0,0,0,.55);flex:none">{s}</svg>'
if __name__=='__main__':
  row=lambda n,f,b,E,c:f'<h2>{n}</h2><div class="r">{sv(f())}{"".join(sv(b(*g)) for g in E)}{c}</div>'
  H=f'<meta charset=utf-8><style>{FF}body{{margin:0;padding:24px 40px;width:2560px;background:#3a3630;color:#fff;font-family:"PT Sans Narrow",sans-serif}}h2{{font-size:46px;margin:26px 0 18px}}.r{{display:flex;gap:40px;margin-bottom:34px;align-items:center}}</style>'
  H+=row('А. Крупный картридж + кассета «Неоновый закат»',fA,bA,E1,cas2(label=NL1(),**K1))+row('Б. Картридж в приставке + кассета «Ночной город»',fB,bB,E2,cas2(label=NL2(),**K2))+row('В. Неоновый картридж + кассета «Игровой автомат»',fC,bC,E3,cas2(label=NL3(),**K3))+row('Г. Экран игры + кассета «Геймпад»',fD,bD,E4,cas2(label=NL4(),**K4))
  H+='<h2>Кассеты с ответом, в том же порядке: А, Б, В, Г</h2><div class="r">'+cas2(label=ans(0,1991,'Sonic the Hedgehog','Green Hill Zone','#fff','#ffe14d','#35e6ff'),front=False,**K1)+cas2(label=ans(3,2002,'GTA: Vice City','Vice City Theme','#fff','#35e6ff','#ff3fa4'),front=False,**K2)+cas2(label=ans(2,2002,'Космические рейнджеры','Главная тема','#fff','#ffe14d','#35e6ff'),front=False,**K3)+cas2(label=ans(5,2000,'Корсары: Проклятье дальних морей','Главная тема','#17161e','#b02a33',None,'#fbf4e2'),front=False,**K4)+'</div>'
  async def main():
    async with async_playwright() as p:
      b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');g=await b.new_page(viewport=dict(width=2640,height=900));await g.set_content(H);await g.wait_for_timeout(700);await g.screenshot(path='/home/claude/out/igroteka-maket-2.png',full_page=True);await b.close()
  asyncio.run(main())
