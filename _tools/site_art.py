# Картинки для сайта из настоящих карт: assets/cards/1..9.webp (превью колод) и assets/img/table.webp (стол на компьютере).
# Запуск: python3 _tools/site_art.py
import sys,os,subprocess,time;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cardskino import *
from cardstele import b1
from cardspop import Gfr,Gbk,DG
from cardsbazar import Afr,Abk,YF
from cardsde import dfront,dback,DF,DCSS
import cardsworld as CW
import cardsgame as CG
import cardsdisney as CD
from cardsjoke import jfront,jback,JF,JCSS,paint,jobs9,bcss
from PIL import Image
L=lambda f:{s['card']:s for s in json.load(open(f'{ROOT}/data/{f}.json'))['songs']}
D1,D2,D4,D5,D6,D7,D8,D9,D10,D11,D12=L('songs'),L('songs-2'),L('songs-4'),L('songs-5'),L('songs-6'),L('songs-7'),L('songs-8'),L('songs-9'),L('songs-10'),L('songs-11'),L('songs-12')
fnd=lambda D,a,t:next(s for s in D.values() if s['artist']==a and s['title']==t)
s1=fnd(D1,'Песняры','Вологда');s1b=fnd(D1,'Кино','Группа крови');s1c=fnd(D1,'Леонид Утёсов','Марш весёлых ребят') if any(s['title']=='Марш весёлых ребят' for s in D1.values()) else D1[5]
X={1:(face,poster,s1,s1b),2:(f3,lambda s,c:b3(s,c) if s.get('film') else b1(s,c),D2[5],D2[53]),4:(lambda s,c:front(2,s) if c else FF(s,True),lambda s,c:back(2,s) if c else A1(s),D4[27],D4[46]),5:(FR,BK,D5[29],D5[23]),6:(Gfr,Gbk,fnd(D6,'Комбинация','Бухгалтер'),fnd(D6,'Дима Билан','Невозможное возможно')),7:(Afr,Abk,fnd(D7,'Ялла','Учкудук'),fnd(D7,'Mr. Credo','Чудная долина')),8:(dfront,dback,fnd(D8,'Dschinghis Khan','Moskau'),fnd(D8,'Falco','Rock Me Amadeus')),9:(jfront,jback,fnd(D9,'Борис Сичкин','Я одессит, я из Одессы, здрасьте!'),fnd(D9,'Верка Сердючка','Dancing Lasha Tumbai')),10:(CW.wfront,CW.wback,fnd(D10,'Édith Piaf','La vie en rose'),fnd(D10,'Bee Gees',"Stayin' Alive")),11:(CG.gfront,CG.gback,D11[20],D11[1]),12:(CD.difront,CD.diback,fnd(D12,'Король Лев · Nathan Lane & Ernie Sabella','Hakuna Matata'),fnd(D12,'Холодное сердце · Idina Menzel','Let It Go'))}
BKK=lambda n,s,c:(BK(s,c,1) if n==5 else X[n][1](s,c))
CSSA=JF+DF+DCSS+YF+DG+FCSS+RD+CSS+JCSS+'.k{position:absolute;filter:drop-shadow(0 1.6mm 1.8mm rgba(0,0,0,.55))}'
async def go():
  global CSSA
  await paint(jobs9());CSSA+=bcss();await CW.paint(CW.jobs10());CSSA+=CW.wcss();await CG.paint();CSSA+=CG.PX+CG.gcss();await CD.paint();CSSA+=CD.YEF+CD.dicss()
  srv=subprocess.Popen(['python3','-m','http.server','8831'],cwd=ROOT,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    # кассеты с сайта
    pg=await b.new_page(viewport={'width':430,'height':932},device_scale_factor=2.4)
    await pg.goto('http://localhost:8831/?nointro=1');await pg.wait_for_timeout(1500)
    for l in ('classic','kino','neon','rock','pop','bazar','post','joke','world'):
      await pg.evaluate("k=>{const d=document.getElementById('deck');d.classList.remove('kino','tv','neon','rock','pop','bazar','post','joke','world');if(k!='classic')d.classList.add(k);document.querySelector('.bay-glass').style.display='none';document.getElementById('msg').style.display='none'}",l)
      await pg.wait_for_timeout(250);await pg.locator('#cassette .front').screenshot(path=f'/tmp/cs_{l}.png')
    im=lambda l:'data:image/png;base64,'+base64.b64encode(open(f'/tmp/cs_{l}.png','rb').read()).decode()
    pg=await b.new_page(viewport={'width':620,'height':330},device_scale_factor=1)
    async def ready(): 
      await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(500);await pg.evaluate(FIT);await pg.evaluate(FIT2)
    os.makedirs(ROOT+'/assets/cards',exist_ok=True)
    only=[int(a) for a in sys.argv[1:]]   # номера колод: только их превью, без стола
    for n,(f,k,a,c) in X.items():
      if only and n not in only: continue
      h=''.join(f'<div class="k" style="left:{x}px;top:{y}px;transform:rotate({r}deg)">{q}</div>' for x,y,r,q in((14,50,-8,BKK(n,c,0)),(184,34,0,f(a,1)),(354,50,8,BKK(n,a,1))))
      await pg.set_content(f'<meta charset=utf-8><style>{CSSA}body{{background:transparent}}</style>{h}');await ready()
      await pg.screenshot(path='/tmp/o.png',omit_background=True);Image.open('/tmp/o.png').save(f'{ROOT}/assets/cards/{n}.webp',quality=82,method=6)
    if only: await b.close();srv.kill();return
    # стол
    W,H=1920,1200
    await pg.set_viewport_size({'width':W,'height':H})
    wood=''.join(f'<svg width="{W}" height="204" style="position:absolute;left:0;top:{i*200}px"><filter id="w{i}" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".0016 .075" numOctaves="5" seed="{i*7+3}"/><feColorMatrix values="0 0 0 0 {.30+.03*(i%3):.2f}  0 0 0 0 {.175+.02*(i%2):.3f}  0 0 0 0 .09  1.9 0 0 0 -.45"/></filter><rect width="{W}" height="200" fill="{("#5d3a20","#533319","#65401f")[i%3]}"/><rect width="{W}" height="200" filter="url(#w{i})" opacity=".85"/><rect y="198" width="{W}" height="3" fill="#1d0f06"/><rect y="0" width="{W}" height="2" fill="#8a5a33" opacity=".5"/></svg>' for i in range(6))
    P=[] # x,y,угол,масштаб,что
    c=lambda x,y,r,s,q:P.append((x,y,r,s,q))
    k=lambda l:f'<img src="{im(l)}" style="width:330px;display:block;border-radius:9px">'
    c(40,60,-11,.92,BKK(1,s1,1));c(270,20,7,.92,f3(D2[53],1));c(20,350,-3,.9,k('kino'));c(330,300,14,.92,BKK(4,D4[27],1))
    c(110,590,9,.92,BKK(2,D2[5],1));c(350,560,-7,.92,face(s1,1));c(30,850,-14,.92,BKK(5,D5[29],1));c(280,860,5,.9,k('rock'))
    c(1420,40,8,.9,k('neon'));c(1690,250,-8,.92,b1(D2[62],1));c(1430,300,-12,.92,front(2,D4[27]));c(1640,20,16,.0001,'')
    c(1450,580,6,.92,BKK(1,s1b,1));c(1680,520,13,.92,FR(D5[29],1));c(1400,850,-6,.9,k('classic'));c(1690,830,-10,.92,BKK(1,D1[8],1))
    h=''.join(f'<div class="k" style="left:{x}px;top:{y}px;transform:rotate({r}deg) scale({s})">{q}</div>' for x,y,r,s,q in P)
    shade=f'<div style="position:absolute;inset:0;background:radial-gradient(ellipse 60% 75% at 50% 45%,rgba(0,0,0,.5),rgba(0,0,0,.06) 62%,rgba(0,0,0,.42)),linear-gradient(rgba(20,10,4,.1),rgba(20,10,4,.1))"></div>'
    await pg.set_content(f'<meta charset=utf-8><style>{CSSA}body{{background:#4a2c16;overflow:hidden}}</style>{wood}{h}{shade}');await ready()
    await pg.screenshot(path='/tmp/table.png');Image.open('/tmp/table.png').convert('RGB').save(ROOT+'/assets/img/table.webp',quality=74,method=6)
    await b.close()
  srv.kill()
if __name__=='__main__': asyncio.run(go())
