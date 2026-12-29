import asyncio,re,io,base64,segno,json
from playwright.async_api import async_playwright
from PIL import Image
H=open('/home/claude/hitstar-rus/js/party-host.js').read()
sv=re.findall(r'<svg width="2(?:62|70)".*?</svg>',H);CARDS,PH=sv[0],sv[1]
b64=lambda p,t='png':f'data:image/{t};base64,'+base64.b64encode(open(p,'rb').read()).decode()
def shr(p,w=560):
  m=Image.open(p).convert('RGB');m=m.resize((w,int(m.height*w/m.width)),Image.LANCZOS);b=io.BytesIO();m.save(b,'JPEG',quality=88);return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
S={k:shr(v) for k,v in dict(idle='p_idle.png',play='p_play.png',rev='p_reveal.png',menu='p_menu.png',lobby='/tmp/h2.png',ingame='/tmp/g1.png',wheel='/tmp/g31.png',ok='/tmp/g52.png',win='/tmp/h6.png',win2='/tmp/g6.png').items()}
# экран «Карта твоя!» снят на низком телефоне: дополняем до пропорций
q=segno.make('https://vinograddd.github.io/hitstar-rus/?c=79252783',error='m');bf=io.BytesIO();q.save(bf,kind='svg',scale=4,border=0,dark='#111');QR='data:image/svg+xml;base64,'+base64.b64encode(bf.getvalue()).decode()
def phone(k,w,x,y,rot=0,z=1,inner=None):
  h=w*844/390;b=w*.035
  body=inner or f'<img src="{S[k]}" style="width:100%;height:100%;object-fit:cover;object-position:top;display:block">'
  return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;z-index:{z};transform:rotate({rot}deg);background:#121214;border-radius:{w*.13}px;padding:{b}px;box-sizing:border-box;box-shadow:0 0 0 1.5px #8b8b92,0 14px 26px rgba(0,0,0,.5)"><div style="width:100%;height:100%;border-radius:{w*.1}px;overflow:hidden;background:#222120;position:relative">{body}</div><i style="position:absolute;left:36%;top:{b*1.6}px;width:28%;height:{w*.055}px;border-radius:9px;background:#121214;opacity:{1 if w<100 else 0}"></i></div>'
def tabs(on):
  t=lambda a,l:f'<span style="flex:1;display:flex;align-items:center;justify-content:center;border-radius:7px;font:700 19px \'PT Sans Narrow\';{"background:linear-gradient(#ffe066,#ffae1a);color:#3a2300;box-shadow:0 2px 5px rgba(0,0,0,.5)" if a else "color:#8f887a"}">{l}</span>'
  return f'<div style="position:absolute;left:28px;right:28px;top:20px;height:44px;box-sizing:border-box;padding:4px;display:flex;gap:4px;border-radius:10px;background:#1f1d1a;box-shadow:0 6px 16px rgba(0,0,0,.4);z-index:20">{t(on==0 or on==2,"С картами")}{t(on==1 or on==2,"На телефонах")}</div>'
def cap(a,b,top=530,n=None):
  num=f'<b style="flex:none;display:flex;align-items:center;justify-content:center;width:42px;height:42px;border-radius:50%;background:#ffd34d;color:#111;font:700 27px Oswald">{n}</b>' if n else ''
  return f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center;z-index:30"><div style="display:inline-flex;align-items:center;gap:12px;background:#14110e;border:2px solid #ffd34d;border-radius:16px;padding:8px 18px 9px {10 if n else 18}px;box-shadow:0 8px 22px rgba(0,0,0,.5)">{num}<div style="text-align:left"><div style="font:700 32px/1.05 Oswald;color:#ffd34d;letter-spacing:.8px;white-space:nowrap">{a}</div><div style="font:500 17px/1.25 Oswald;color:#fff;letter-spacing:.4px;white-space:nowrap">{b}</div></div></div></div>'
def rays(c1,c2,ray): return f'<div style="position:absolute;inset:0;background:radial-gradient(circle at 50% 45%,{c1},{c2} 85%)"></div><div style="position:absolute;left:-270px;top:-160px;width:900px;height:900px;border-radius:50%;background:repeating-conic-gradient({ray} 0 8deg,transparent 8deg 20deg)"></div>'
RED=rays('#c93a42','#6e141b','rgba(255,255,255,.07)');YEL=rays('#ffd84f','#ff9f14','rgba(255,255,255,.2)')
VIO=rays('#3a1840','#07040b','rgba(255,211,77,.10)')
def yc(y,c,x,t,rot=0,w=92,z=2,ex=''): return f'<div style="position:absolute;left:{x}px;top:{t}px;width:{w}px;height:{w}px;box-sizing:border-box;border-radius:{w*.1}px;background:{c};border:{w*.03}px solid #fff;box-shadow:0 7px 14px rgba(0,0,0,.5);display:flex;align-items:center;justify-content:center;font:700 {w*.36}px Oswald;color:#fff;transform:rotate({rot}deg);z-index:{z};{ex}">{y}</div>'
def qc(x,t,rot,w,z=3): return f'<div style="position:absolute;left:{x}px;top:{t}px;width:{w}px;height:{w}px;border-radius:{w*.08}px;background:#fffaf0;box-shadow:0 10px 22px rgba(0,0,0,.5);display:flex;align-items:center;justify-content:center;transform:rotate({rot}deg);z-index:{z}"><img src="{QR}" style="width:78%;height:78%"></div>'
HAND='<svg width="{w}" viewBox="-2 -2 66 78" style="position:absolute;left:{x}px;top:{y}px;z-index:25;transform:rotate({r}deg);filter:drop-shadow(0 6px 6px rgba(0,0,0,.5))"><g fill="#fff" stroke="#1a1a1a" stroke-width="2.4" stroke-linejoin="round"><path d="M20 6c0-3.3 2.7-5.5 5.5-5.5S31 2.7 31 6v26h1V27c0-2.6 2.1-4.6 4.7-4.6s4.6 2 4.6 4.6v5h1v-2.5c0-2.5 2.1-4.5 4.6-4.5s4.6 2 4.6 4.5v4h.5c0-2.4 2-4.3 4.3-4.3 2.4 0 4.2 1.9 4.2 4.3V48c0 13-8 24-22 24H34C24 72 18 66 12 57L3 43c-1.7-2.6-1-6 1.6-7.6 2.5-1.6 5.8-1 7.6 1.4L20 47z"/></g></svg>'
hand=lambda x,y,w=74,r=0:HAND.format(x=x,y=y,w=w,r=r)
import random
rnd=random.Random(4)
conf=lambda n=34:''.join(f'<i style="position:absolute;left:{rnd.uniform(0,350):.0f}px;top:{rnd.uniform(0,630):.0f}px;width:9px;height:5px;background:{rnd.choice(["#ffd34d","#ff4f7b","#4fd2ff","#7dff6a"])};transform:rotate({rnd.uniform(0,180):.0f}deg)"></i>' for _ in range(n))
CR='<i style="position:absolute;{p};width:22px;height:22px;border:4px solid #ffd34d;{b}"></i>'
VF=f'<div style="position:absolute;inset:0;background:#4a1d1a"></div><div style="position:absolute;left:21%;top:33%;width:58%;aspect-ratio:1;border-radius:8px;background:#fffaf0;display:flex;align-items:center;justify-content:center"><img src="{QR}" style="width:80%"></div>'+''.join(f'<i style="position:absolute;{p};width:26px;height:26px;border:0 solid #ffd34d;border-{a}-width:4px;border-{b}-width:4px"></i>' for p,a,b in(('left:12%;top:29%','top','left'),('right:12%;top:29%','top','right'),('left:12%;top:62%','bottom','left'),('right:12%;top:62%','bottom','right')))+'<i style="position:absolute;left:14%;right:14%;top:47%;height:3px;background:#ff3c3c;box-shadow:0 0 8px #ff3c3c"></i>'
note=lambda t,x,y,s,c,r=0:f'<span style="position:absolute;left:{x}px;top:{y}px;font:700 {s}px DejaVu Sans;color:{c};transform:rotate({r}deg);z-index:6;text-shadow:0 3px 6px rgba(0,0,0,.35)">{t}</span>'
big=lambda t,s,top,col='#fff',sh='0 3px 0 rgba(0,0,0,.35)':f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center;font:700 {s}px/1 Oswald;color:{col};text-shadow:{sh};z-index:9;letter-spacing:.5px">{t}</div>'
sz=lambda svg,w,x,y,r=0:f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;transform:rotate({r}deg);z-index:5">'+re.sub(r'<svg width="\d+" height="\d+"','<svg width="100%"',svg)+'</div>'
BAD=b64('../intro/badge.png')
F={}
F[1]=f'<img src="{b64("../intro/s0.png")}" style="width:360px;height:640px;object-fit:cover">'
F[2]=(f'<div style="position:absolute;inset:0;clip-path:polygon(0 0,100% 0,100% 47%,0 56%)">{RED}</div><div style="position:absolute;inset:0;clip-path:polygon(0 56%,100% 47%,100% 100%,0 100%)">{YEL}</div>'
 +'<svg width="360" height="640" style="position:absolute;inset:0;z-index:4"><path d="M-5 359L365 300" stroke="#14110e" stroke-width="7"/></svg>'
 +sz(CARDS,246,57,28)+big('С КАРТАМИ',46,206)+sz(PH,262,49,398)+big('НА ТЕЛЕФОНАХ',46,560,'#2e1b00','0 2px 0 rgba(255,255,255,.4)')
 +'<div style="position:absolute;left:0;right:0;top:302px;text-align:center;z-index:12"><span style="display:inline-block;transform:rotate(-9deg);background:#14110e;color:#ffd34d;border:3px solid #ffd34d;border-radius:12px;padding:7px 18px 9px;font:700 27px/1 Oswald;letter-spacing:1px;box-shadow:0 8px 20px rgba(0,0,0,.45)">ИГРАЙ КАК ХОЧЕШЬ</span></div>')
F[3]=RED+tabs(0)+phone('',178,128,92,7,4,VF)+qc(26,345,-12,132,6)+yc('?','#2c7be5',24,238,-20,84,3)+cap('СКАНИРУЙ','карту с QR-кодом',n=1)
F[4]=RED+tabs(0)+phone('play',196,82,84,0)+note('♪',34,300,54,'#ffd34d',-12)+note('♫',294,250,58,'#fff',10)+note('♪',300,150,40,'#ffd34d',8)+note('♫',36,170,44,'#fff',-8)+cap('СЛУШАЙ ПЕСНЮ','не играет? жми ⇄',n=2)
F[5]=RED+tabs(0)+phone('rev',150,105,80,0)+yc('1974','#f29b1d',14,418,-2,96)+yc('1988','#a8489b',130,398,0,102,5,'box-shadow:0 0 0 4px #ffd34d,0 0 26px rgba(255,211,77,.9)')+yc('2007','#2c7be5',250,418,2,96)+cap('УГАДАЙ ГОД','и положи карту в свой ряд',n=3)
F[6]=YEL+tabs(1)+phone('ingame',88,14,118,-10,2)+phone('ingame',88,258,118,10,2)+phone('ingame',88,10,320,-6,2)+phone('ingame',88,262,320,6,2)+phone('lobby',186,87,86,0,5)+cap('СОБЕРИ ДРУЗЕЙ','карты не нужны, только телефоны',n=1)
F[7]=YEL+tabs(1)+phone('wheel',200,80,82,0,4)+hand(186,352,78,-8)+note('♪',26,170,48,'#b8323a',-12)+note('♫',298,200,52,'#b8323a',10)+cap('КРУТИ КОЛЕСО','каждый угадывает год сам',n=2)
F[8]=YEL+conf(30)+tabs(1)+phone('win',196,82,84,0,4)+cap('ПОБЕЖДАЙ','счёт ведёт сам телефон',n=3)
DIM='<div style="position:absolute;left:0;top:191px;width:360px;height:449px;background:linear-gradient(rgba(8,4,12,.35),rgba(8,4,12,.9) 45%);z-index:7"></div>'
F[9]=VIO+phone('menu',262,49,92,0,3)+DIM+'<div style="position:absolute;left:77px;top:144px;width:172px;height:38px;border:4px solid #ffd34d;border-radius:12px;box-shadow:0 0 18px rgba(255,211,77,.8);z-index:8"></div>'+hand(196,170,74,-6)+cap('ПЕРЕКЛЮЧАЙ В МЕНЮ','один плеер — два способа',top=520).replace('700 32px','700 30px')
KS={n:shr(f'k{n}.png',520) for n in range(1,8)}
def ks(n,cx,cy,r,w=168,z=2,hue=None,bl=0):
  h=w*540/858;f=(f'hue-rotate({hue}deg) saturate(1.5) ' if hue is not None else '')+(f'blur({bl}px)' if bl else '')
  return f'<div style="position:absolute;left:{cx-w/2}px;top:{cy-h/2}px;width:{w}px;height:{h}px;transform:rotate({r}deg);z-index:{z};border-radius:{w*.035}px;box-shadow:0 8px 16px rgba(0,0,0,.6)"><img src="{KS[n]}" style="width:100%;height:100%;display:block;border-radius:{w*.035}px;filter:{f or "none"}"></div>'
F[10]=(VIO+big('МНОГО КОЛОД',50,38,'#ffd34d','0 4px 0 #6b3d00,0 0 22px rgba(255,190,60,.5)')+'<div style="position:absolute;left:0;right:0;top:106px;text-align:center;z-index:30"><span style="display:inline-block;transform:rotate(-3deg);background:#b8323a;color:#fff;border-radius:9px;padding:4px 16px 7px;font:700 25px Oswald;box-shadow:0 6px 14px rgba(0,0,0,.5)">и будут новые!</span></div>'
 # падают сверху
 +ks(1,66,196,-28,104,1,150,1)+ks(1,300,186,24,110,1,60,1)+ks(1,186,214,9,128,2)
 # задний ряд кучи
 +ks(1,54,318,16,150,2,200)+ks(1,180,300,-12,150,2,100)+ks(1,312,316,-20,150,2,280)+ks(2,96,392,-14,160,3)+ks(1,322,414,24,150,3,40)+ks(5,234,372,10,164,4)
 +ks(1,20,470,30,150,3,240)+ks(4,292,474,-10,168,6)+ks(6,120,478,8,176,7)
 +ks(1,350,560,-30,150,5,120)+ks(1,14,566,-18,150,5,330)+ks(1,190,560,-6,158,6)+ks(3,64,612,10,168,8)+ks(7,250,586,-7,182,9)+ks(1,160,640,14,160,8,75)+ks(1,340,640,8,150,8,190))
F[11]=VIO+conf(26)+big('ПОЕХАЛИ!',72,58,'#fff','0 0 18px #4fd2ff,0 4px 0 #0d4f8a')+sz(CARDS,172,4,176,-6)+sz(PH,180,176,184,5)+f'<img src="{BAD}" style="position:absolute;left:44px;top:356px;width:272px;transform:rotate(-4deg);border-radius:10px;box-shadow:0 12px 26px rgba(0,0,0,.6);z-index:9">'+big('С КАРТАМИ ИЛИ',27,488,'#ffd34d')+big('НА ТЕЛЕФОНАХ',27,524,'#ffd34d')+big('hitstar-rus',1,900)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');g=await b.new_page(viewport={'width':360,'height':640},device_scale_factor=2)
    for k,h in F.items():
      await g.set_content(f'<body style="margin:0;width:360px;height:640px;overflow:hidden;position:relative;background:#000">{h}</body>');await g.wait_for_timeout(250);await g.screenshot(path=f'f{k}.png')
    await b.close()
if __name__=='__main__':
  asyncio.run(m())
