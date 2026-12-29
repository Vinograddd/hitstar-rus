import re,sys,os,json,asyncio,subprocess,time
import frames as Q
from frames import *
from PIL import Image
FPS=30
# сцена: кадры
N={2:60,3:60,4:45,5:75,6:60,7:60,8:60,9:45,10:60,11:70}
START={};n=50
for k in N: START[k]=n;n+=N[k]
TOTAL=n
W=['w/%s.png'%x for x in ('lobby','in','end','lock')]
REEL=re.search(r'<svg class="reel" id="reelL".*?</svg>',open('/home/claude/hitstar-rus/index.html').read(),re.S).group(0)
SC={k:shr(v,520) for k,v in dict(idle='p_idle.png',play='p_play.png',rev='p_reveal.png',menu='p_menu.png',lobby='w/lobby.png',inn='w/in.png',end='w/end.png',lock='w/lock.png',took='/tmp/h5.png',win='/tmp/h6.png').items()}
for a in range(40): SC[f'a{a}']=shr(f'w/a{a:02d}.png',520)
q2=segno.make('https://vinograddd.github.io/hitstar-rus/',error='m');bf=io.BytesIO();q2.save(bf,kind='svg',scale=4,border=0,dark='#111');QS='data:image/svg+xml;base64,'+base64.b64encode(bf.getvalue()).decode()
def im(k,id='',st=''): return f'<img id="{id}" src="{SC[k]}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:top;{st}">'
def ph(id,w,x,y,inner,z=4):
  h=w*844/390;b=w*.035;iw=w-2*b
  return f'<div id="{id}" class="o" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;z-index:{z};background:#121214;border-radius:{w*.13}px;box-shadow:0 0 0 1.5px #8b8b92,0 14px 26px rgba(0,0,0,.5)"><div style="position:absolute;left:{b}px;top:{b}px;width:{iw}px;height:{h-2*b}px;border-radius:{w*.1}px;overflow:hidden;background:#222120">{inner}</div></div>'
def hubs(w):  # крутящиеся катушки поверх снимка
  k=(w*.93)/390;off=0
  r=lambda id,x:f'<div id="{id}" style="position:absolute;left:{(x-19)*k}px;top:{(200-19)*k}px;width:{38*k}px;height:{38*k}px">'+re.sub(r'<svg class="reel" id="reelL" aria-hidden="true" width="38" height="38"','<svg width="100%" height="100%" style="display:block"',REEL)+'</div>'
  return r('h1',133)+r('h2',257)
o=lambda id,h,st='':f'<div id="{id}" class="o" style="{st}">{h}</div>'
full='inset:0;'
def bg(a,b,ray,id='rays'): return f'<div style="position:absolute;inset:0;background:radial-gradient(circle at 50% 45%,{a},{b} 85%)"></div><div id="{id}" style="position:absolute;left:-370px;top:-230px;width:1100px;height:1100px;border-radius:50%;background:repeating-conic-gradient({ray} 0 8deg,transparent 8deg 20deg)"></div>'
bR=lambda i='rays':bg('#c93a42','#6e141b','rgba(255,255,255,.07)',i)
bY=lambda i='rays':bg('#ffd84f','#ff9f14','rgba(255,255,255,.2)',i)
bV=lambda i='rays':bg('#3a1840','#07040b','rgba(255,211,77,.10)',i)
CNV='<canvas id="cv" width="720" height="1280" style="position:absolute;inset:0;width:360px;height:640px;z-index:{z};pointer-events:none"></canvas>'
def tb(id='tabs'):
  l=lambda t,i:f'<span id="{i}" style="position:relative;z-index:2;flex:1;display:flex;align-items:center;justify-content:center;font:700 19px \'PT Sans Narrow\'">{t}</span>'
  return f'<div id="{id}" class="o" style="left:28px;right:28px;top:20px;height:44px;box-sizing:border-box;padding:4px;display:flex;border-radius:10px;background:#1f1d1a;box-shadow:0 6px 16px rgba(0,0,0,.4);z-index:20"><i id="knob" style="position:absolute;left:4px;top:4px;width:146px;height:36px;border-radius:7px;background:linear-gradient(#ffe066,#ffae1a);box-shadow:0 2px 5px rgba(0,0,0,.5)"></i>{l("С картами","tA")}{l("На телефонах","tB")}</div>'
CP=lambda a,b,n=None,top=530,id='cap':o(id,cap(a,b,top,n),full+'z-index:30;transform-origin:50% '+str(top+38)+'px')
FL='<div id="flash" class="o" style="inset:0;background:#fff;opacity:0;z-index:90"></div>'
HD=lambda w=74:f'<div id="hand" class="o" style="left:0;top:0;width:{w}px;z-index:26;transform-origin:35% 0">'+HAND.format(x=0,y=0,w=w,r=0).replace('position:absolute;','')+f'</div><div id="rip" class="o" style="left:0;top:0;width:10px;height:10px;border-radius:50%;border:4px solid #ffd34d;opacity:0;z-index:25"></div>'
NT=lambda n=7:''.join(f'<span id="n{i}" class="o" style="font:700 {[46,54,40,58,44,50,42][i%7]}px DejaVu Sans;left:0;top:0;opacity:0;z-index:6;text-shadow:0 3px 6px rgba(0,0,0,.35)">{"♪♫"[i%2]}</span>' for i in range(n))
JS='''
const $=i=>document.getElementById(i),cl=t=>Math.max(0,Math.min(1,t)),ez=t=>1-Math.pow(1-cl(t),3),io=t=>{t=cl(t);return t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2},
bk=(t,s=1.9)=>{t=cl(t)-1;return t*t*((s+1)*t+s)+1},L=(a,b,t)=>a+(b-a)*t,S=Math.sin;
const T=(i,x=0,y=0,r=0,s=1,o=1)=>{const e=$(i);e.style.transform=`translate(${x}px,${y}px) rotate(${r}deg) scale(${s})`;e.style.opacity=o};
const pop=(i,f,a,d=9)=>{const p=(f-a)/d;T(i,0,0,0,p<=0?0:Math.max(.01,bk(p)),p<=0?0:1)};
const rays=(f,i='rays')=>$(i).style.transform=`rotate(${f*.9}deg)`;
const show=(i,v)=>$(i).style.opacity=v?1:0;
const flash=(a,c='#fff')=>{$('flash').style.opacity=cl(a);$('flash').style.background=c};
const tab=p=>{$('knob').style.left=L(4,154,p)+'px';$('tA').style.color=p<.5?'#3a2300':'#8f887a';$('tB').style.color=p<.5?'#8f887a':'#3a2300'};
const hand=(x,y,s=1,o=1,r=0)=>{const e=$('hand');e.style.transform=`translate(${x-e.offsetWidth*.42}px,${y}px) rotate(${r}deg) scale(${s})`;e.style.opacity=o};
const rip=(x,y,t)=>{const e=$('rip');if(t<0||t>1){e.style.opacity=0;return}e.style.transform=`translate(${x-9}px,${y-9}px) scale(${L(1.2,8,ez(t))})`;e.style.borderWidth=L(3,.5,t)+'px';e.style.opacity=1-t};
const notes=(f,a,n=7)=>{for(let i=0;i<n;i++){const e=$('n'+i),d=(f-a-i*5)/34,q=d<0?-1:d%1;if(q<0){e.style.opacity=0;continue}const left=i%2;e.style.color=['#ffd34d','#fff'][(i>>1)%2];
 e.style.transform=`translate(${(left?22:292)+14*S(q*7+i)+(i%3)*10}px,${L(430,90,q)}px) rotate(${14*S(q*6+i)}deg)`;e.style.opacity=Math.min(1,q*6)*Math.min(1,(1-q)*3)}};
let seed=7;const R=()=>(seed=(seed*16807)%2147483647)/2147483647;const CF=[...Array(90)].map(()=>({x:R()*720,y:R(),v:6+R()*8,a:R()*6.3,w:R()*.4-.2,c:['#ffd34d','#ff4f7b','#4fd2ff','#7dff6a'][R()*4|0],vx:R()*2-1,u:R()}));
const rain=(f,k=60)=>{const g=$('cv').getContext('2d');g.clearRect(0,0,720,1280);CF.slice(0,k).forEach(p=>{const y=((p.y*2600-1320+f*p.v)%1340);if(y<-30)return;g.save();g.translate(p.x+18*S(f*.08+p.a*3),y);g.rotate(p.a+f*p.w);g.fillStyle=p.c;g.fillRect(-10,-5,20,10*Math.abs(S(f*.13+p.a))+2);g.restore()})};
const burst=(f,cx,cy,keep)=>{const g=$('cv').getContext('2d');if(!keep)g.clearRect(0,0,720,1280);if(f<0||f>50)return;CF.forEach(p=>{const an=p.u*6.283,v=10+p.v*2.6,t=f;const x=cx*2+Math.cos(an)*v*t*.9*(1-t*.008),y=cy*2+S(an)*v*t*.8+.42*t*t;g.save();g.globalAlpha=cl((50-f)/15);g.translate(x,y);g.rotate(p.a+f*p.w*2);g.fillStyle=p.c;g.fillRect(-10,-5,20,10);g.restore()})};
const shake=(f,a,m=6)=>{const d=f-a;document.body.style.transform=d>=0&&d<6?`translate(${(d%2?1:-1)*m*(1-d/6)}px,${(d%3-1)*m*(1-d/6)}px)`:''};
const img=(ids,on)=>ids.forEach(i=>show(i,i===on));
'''
H={};J={}
# 2: два способа
H[2]=f'''<div id="top" class="o" style="{full}clip-path:polygon(0 0,100% 0,100% 47%,0 56%);z-index:2">{bR('r1')}</div><div id="bot" class="o" style="{full}z-index:1">{bY('r2')}</div>
<svg id="ln" class="o" width="360" height="640" style="inset:0;z-index:4"><path d="M-15 361L375 298" stroke="#14110e" stroke-width="7"/></svg>'''+o('cards',re.sub(r'<svg width="\d+" height="\d+"','<svg width="100%"',CARDS),'left:57px;top:28px;width:246px;z-index:5')+o('w1',big('С КАРТАМИ',46,206),full+'z-index:6;transform-origin:50% 228px')+o('phs',re.sub(r'<svg width="\d+" height="\d+"','<svg width="100%"',PH),'left:49px;top:398px;width:262px;z-index:5')+o('w2',big('НА ТЕЛЕФОНАХ',46,560,'#2e1b00','0 2px 0 rgba(255,255,255,.4)'),full+'z-index:6;transform-origin:50% 582px')+o('tape','<span style="display:inline-block;transform:rotate(-9deg);background:#14110e;color:#ffd34d;border:3px solid #ffd34d;border-radius:12px;padding:7px 18px 9px;font:700 27px/1 Oswald;letter-spacing:1px;box-shadow:0 8px 20px rgba(0,0,0,.45)">ИГРАЙ КАК ХОЧЕШЬ</span>','left:0;right:0;top:302px;text-align:center;z-index:12')+FL
J[2]='''rays(f,'r1');rays(-f,'r2');flash(1-f/7);
const out=io((f-51)/9),yb=ez((f-10)/9),low=f<10?1:1-yb;           // сначала весь экран красный, снизу въезжает жёлтый; в конце красный забирает всё
const a=L(56,112,Math.max(low,out)),b=L(47,112,Math.max(low,out));$('top').style.clipPath=`polygon(0 0,100% 0,100% ${b}%,0 ${a}%)`;$('ln').style.transform=`translateY(${(a-56)*6.4}px)`;
const p=ez(f/8),up=-out*420;T('cards',0,L(-260,0,p)+4*S(f*.18)+up,L(-40,0,p)+2*S(f*.13),1);
{const q=(f-4)/8;T('w1',0,up,0,q<=0?0:bk(q),q>0?1:0)}
const q=ez((f-15)/9),dn=out*330;T('phs',0,L(340,0,q)+4*S(f*.18+2)+dn,L(30,0,q)-2*S(f*.13),1);{const z=(f-20)/8;T('w2',0,dn,0,z<=0?0:bk(z),z>0?1:0)}
{const z=(f-30)/5;T('tape',0,0,0,f<30?3:L(2.6,1,ez(z))*(1+.02*S(f*.4))*(1-out),f<30?0:cl(z*2)*(1-out))}shake(f,33);if(f>=33&&f<38)flash(.35*(1-(f-33)/5),'#ffe9a0');'''
# 3: сканируй
VFB=f'''<div id="vfw" style="position:absolute;inset:0;background:#3c1512"><div id="vq" style="position:absolute;left:21%;top:33%;width:58%;aspect-ratio:1;border-radius:8px;background:#fffaf0;display:flex;align-items:center;justify-content:center"><img src="{QR}" style="width:80%"></div>'''+''.join(f'<i class="cr" style="position:absolute;{p};width:26px;height:26px;border:0 solid #ffd34d;border-{a}-width:4px;border-{b}-width:4px"></i>' for p,a,b in(('left:12%;top:29%','top','left'),('right:12%;top:29%','top','right'),('left:12%;top:62%','bottom','left'),('right:12%;top:62%','bottom','right')))+'<i id="las" style="position:absolute;left:14%;right:14%;top:47%;height:3px;background:#ff3c3c;box-shadow:0 0 8px #ff3c3c"></i></div>'
H[3]=bR()+tb()+ph('ph',196,82,84,im('idle')+VFB)+o('qc',f'<img src="{QR}" style="width:78%;height:78%">','left:20px;top:345px;width:138px;height:138px;border-radius:11px;background:#fffaf0;box-shadow:0 10px 22px rgba(0,0,0,.5);display:flex;align-items:center;justify-content:center;z-index:3')+CP('СКАНИРУЙ','карту с QR-кодом',1)+FL
J[3]='''rays(f+60);T('tabs',0,L(-90,0,ez(f/8)));tab(0);pop('cap',f,6);
const e=ez((f-3)/12),m=ez((f-12)/14),g=io((f-44)/13);
T('ph',L(L(330,16,e),0,g),L(L(120,10,e),0,g)+3*S(f*.15)*(1-g),L(L(40,8,e),0,g),L(.92,1,g));
T('qc',L(-230,0,ez((f-8)/11))-g*260,3*S(f*.12)+g*60,L(-60,-12,ez((f-8)/11)),1);
$('vq').style.transform=`translate(${L(-120,0,m)}px,${L(150,0,m)+2*S(f*.4)*(f<30)}px) rotate(${L(-40,0,m)}deg)`;
$('las').style.top=(33+27*Math.abs(S((f-14)*.22)))+'%';show('las',f>14&&f<30);
document.querySelectorAll('.cr').forEach(c=>{c.style.borderColor=f>=30?'#5dff6a':'#ffd34d';c.style.transform=f>=30?`scale(${1+.25*(1-cl((f-30)/6))})`:''});
flash(f>=30?.55*(1-(f-30)/7):0,'#7dff7a');$('vfw').style.opacity=1-cl((f-37)/5);'''
# 4: слушай
H[4]=bR()+tb()+NT()+ph('ph',196,82,84,im('idle','s0')+im('play','s1')+hubs(196))+HD()+CP('СЛУШАЙ ПЕСНЮ','не играет? жми ⇄',2)+FL
J[4]='''rays(f+120);tab(0);pop('cap',f,4);T('ph',0,0,0,1+(f>=9?.012*Math.abs(S((f-9)*Math.PI/15)):0));img(['s0','s1'],f>=9?'s1':'s0');
const sp=f>=9?(f-9)*9:0;$('h1').style.transform=`rotate(${-sp}deg)`;$('h2').style.transform=`rotate(${-sp*1.35}deg)`;
const a=ez(f/8),ou=ez((f-16)/9);hand(L(L(330,180,a),330,ou),L(L(640,392,a),600,ou),f>=8&&f<13?.88:1,1-cl((f-20)/5));rip(180,392,(f-9)/10);notes(f,10);'''
# 5: угадай год
CC=lambda id,y,c,x,t,w=96:o(id,yc(y,c,0,0,0,w),f'left:{x}px;top:{t}px;width:{w}px;height:{w}px;z-index:6')
H[5]=bR()+tb()+NT()+ph('ph',196,82,84,im('play','s1')+im('rev','s2')+hubs(196),3)+CC('c1','1974','#f29b1d',14,418)+CC('c3','2007','#2c7be5',250,418)+f'<div id="glow" class="o" style="left:129px;top:400px;width:102px;height:102px;border-radius:12px;box-shadow:0 0 0 5px #ffd34d,0 0 34px 6px rgba(255,211,77,.95);z-index:6"></div>'+CC('cq','?','#4b4640',129,400,102)+CC('c2','1988','#a8489b',129,400,102)+CNV.format(z=24)+CP('УГАДАЙ ГОД','и положи карту в свой ряд',3)+FL
J[5]='''rays(f+165);tab(0);pop('cap',f,8);const g=io(f/11);T('ph',0,L(0,-53,g),0,L(1,.77,g));$('ph').style.transformOrigin='50% 50%';
const c=ez((f-6)/9);T('c1',L(-150,0,c),2*S(f*.12),L(-50,-2,c));T('c3',L(150,0,c),2*S(f*.12+1),L(50,2,c));
const d=ez((f-19)/10),fl=(f-37)/8,sx=fl<0?1:fl<.5?1-2*fl:0;const y=L(-150,0,d),gap=f<19?6*S(f*.5):0;
$('cq').style.transform=`translate(0,${y}px) rotate(${L(24,0,d)}deg) scale(${Math.max(.001,sx)},1)`;$('cq').style.opacity=f<17||fl>=.5?0:cl((f-17)/3);
const s2=fl<.5?0:fl<1?2*fl-1:1;$('c2').style.transform=`scale(${Math.max(.001,s2)*(1+.12*(1-cl((f-45)/8))*(f>=45))},${1+.12*(1-cl((f-45)/8))*(f>=45)})`;$('c2').style.opacity=fl>=.5?1:0;
$('glow').style.opacity=f>=43?(.75+.25*S(f*.4)):0;const rv=f>=41;img(['s1','s2'],rv?'s2':'s1');['h1','h2'].forEach((h,i)=>{show(h,!rv);$(h).style.transform=`rotate(${-(f+36)*9*(i?1.35:1)}deg)`});
burst(f-43,180,440);if(f>=43)flash(.3*(1-(f-43)/5));else flash(0);notes(f<40?f+36:-1,1);if(f>=40)notes(-1,0);'''
# 6: собери друзей
small=''.join(ph(f'g{i}',88,x,y,im('inn'),2) for i,(x,y) in enumerate(((14,118),(258,118),(10,320),(262,320))))
qk=(186*.93)/390
H[6]=f'<div class="o" style="{full}">{bR("r1")}</div><div id="ye" class="o" style="{full}z-index:1">{bY()}</div>'+tb()+small+ph('ph',186,87,86,im('lobby')+f'<div style="position:absolute;left:{88*qk}px;top:{124*qk}px;width:{214*qk}px;height:{214*qk}px;border-radius:5px;background:#fff;display:flex;align-items:center;justify-content:center"><img src="{QS}" style="width:80%"></div>',5)+CP('СОБЕРИ ДРУЗЕЙ','карты не нужны, только телефоны',1)+FL
J[6]='''rays(f+240,'r1');rays(-f);const w=io(f/11);$('ye').style.clipPath=`circle(${L(0,760,w)}px at 258px 42px)`;tab(io(f/7));T('tabs',0,0,0,1+.05*S(cl(f/8)*3.14));pop('cap',f,12);
const e=bk((f-6)/10,1.3);T('ph',0,L(620,0,ez((f-5)/10)),0,1+.02*Math.max(0,S((f-15)*Math.PI/7.5))*(f>15&&f<50));
[[-260,-60,-10],[260,-60,10],[-260,80,-6],[260,80,6]].forEach((v,i)=>{const p=bk((f-[16,23,30,37][i])/9,1.2);T('g'+i,L(v[0],0,p),L(v[1],0,p)+3*S(f*.14+i),L(v[2]*5,v[2],p))});'''
# 7: крути колесо
H[7]=bY()+tb()+NT()+''.join('') +ph('ph',200,80,82,''.join(im(f'a{a}',f'a{a}') for a in range(40))+im('end','aend')+im('lock','alock'))+HD(80)+CP('КРУТИ КОЛЕСО','каждый угадывает год сам',2)+FL
J[7]='''rays(-f-60);tab(1);pop('cap',f,5);T('ph',0,L(560,0,ez(f/8)),0,1);
const a=ez((f-2)/8),d=io((f-10)/28),k=Math.round(d*39);const ids=[...Array(40)].map((_,i)=>'a'+i).concat('aend','alock');
img(ids,f>=50?'alock':f>=40?'aend':'a'+k);
const K=186/390,X=80+7,Y=82+7,x0=(48+294*.86)*K+X,x1=(48+294*.14)*K+X,yy=(376+268*.45)*K+Y,bx=195*K+X,by=778*K+Y;const m=io((f-39)/7);
const hx=f<10?L(400,x0,a):L(L(x0,x1,d),bx,m),hy=f<10?L(660,yy,a):L(yy,by,m);hand(hx,hy,(f>=9&&f<39)||(f>=49&&f<53)?.9:1,1-cl((f-55)/5));rip(bx,by,(f-49)/9);
notes(f+30,1);if(f>=50)flash(.18*(1-(f-50)/5),'#d8ff9a');else flash(0);'''
# 8: побеждай
H[8]=bY()+CNV.format(z=2)+tb()+ph('ph',196,82,84,im('took','s1')+im('win','s2'))+CP('ПОБЕЖДАЙ','счёт ведёт сам телефон',3)+FL
J[8]='''rays(-f-120);tab(1);pop('cap',f,5);const w=f>=23;img(['s1','s2'],w?'s2':'s1');const fl=(f-18)/10;const sx=fl<=0||fl>=1?1:Math.abs(1-2*fl);
$('ph').style.transform=`scale(${Math.max(.02,sx)*(w?1+.1*(1-cl((f-28)/9)):1)},${w?1+.1*(1-cl((f-28)/9)):1}) rotate(${w?1.5*S(f*.3)*(1-cl((f-28)/25)):0}deg)`;
if(w){rain(f+140,90);burst(f-23,180,260,true)}else $('cv').getContext('2d').clearRect(0,0,720,1280);flash(f>=23?.5*(1-(f-23)/7):0);shake(f,24,5);'''
# 9: переключай
KN=262*.93/390
H[9]=bV()+ph('ph',262,49,92,im('menu')+f'<div id="kbg" style="position:absolute;left:{45*KN}px;top:{75*KN}px;width:{252*KN}px;height:{51*KN}px;border-radius:5px;background:#2b2926"><i id="kn" style="position:absolute;left:3px;top:3px;width:48%;bottom:3px;border-radius:4px;background:linear-gradient(#ffe066,#ffae1a)"></i><b id="kA" style="position:absolute;left:0;width:50%;top:0;bottom:0;display:flex;align-items:center;justify-content:center;font:700 12px \'PT Sans Narrow\'">С картами</b><b id="kB" style="position:absolute;right:0;width:50%;top:0;bottom:0;display:flex;align-items:center;justify-content:center;font:700 12px \'PT Sans Narrow\'">На телефонах</b></div>',3)+Q.DIM.replace('<div style="','<div id="dim" style="')+'<div id="ring" class="o" style="left:81px;top:144px;width:166px;height:39px;box-sizing:border-box;border:4px solid #ffd34d;border-radius:11px;box-shadow:0 0 18px rgba(255,211,77,.8);z-index:8"></div>'+HD(74)+CP('ПЕРЕКЛЮЧАЙ В МЕНЮ','один плеер — два способа',None,520).replace('700 32px','700 30px')+FL
J[9]='''rays(f);flash(1-f/6);T('ph',0,L(500,0,ez(f/9)));$('dim').style.opacity=ez((f-6)/8);{const p=(f-7)/8;T('ring',0,0,0,p<=0?1.6:L(1.6,1+.03*S(f*.5),ez(p)),p<=0?0:1)}pop('cap',f,6);
const a=ez((f-6)/9),k=io((f-17)/6);$('kn').style.left=L(1.5,50.5,k)+'%';$('kA').style.color=k<.5?'#3a2300':'#cfc6b4';$('kB').style.color=k<.5?'#cfc6b4':'#3a2300';
hand(L(390,205,a),L(560,166,a),f>=16&&f<21?.88:1);rip(205,166,(f-17)/10);'''
# 10: куча кассет
P=re.findall(r'ks\(([^()]*)\)',open('frames.py').read().split("F[10]=")[1].split('\n\'\'\'')[0].split('F[11]')[0])
KL=[tuple(float(v) for v in p.split(',')) for p in P]
fall=[k for k in KL[3:]];late=KL[:3]
order=sorted(range(len(fall)),key=lambda i:(-fall[i][2]*.6+fall[i][5]*40 if len(fall[i])>5 else 0))
KH=''
import random as _r
rr=_r.Random(2);D=[]
sq=sorted(fall,key=lambda k:(k[5]))
for i,k in enumerate(sq):
  n,cx,cy,r,w,z=k[:6];hue=k[6] if len(k)>6 else None
  KH+=o(f'k{i}',ks(int(n),w/2,w*540/858/2,0,w,1,int(hue) if hue is not None else None),f'left:{cx-w/2}px;top:{cy-w*540/858/2}px;width:{w}px;height:{w*540/858}px;z-index:{int(z)+1}')
  D.append([round(2+i*2.35),r,rr.uniform(-160,160),rr.uniform(-40,40)])
H[10]=bV()+KH+o('t1',big('МНОГО КОЛОД',50,38,'#ffd34d','0 4px 0 #6b3d00,0 0 22px rgba(255,190,60,.5)'),full+'z-index:40;transform-origin:50% 62px')+'<div id="t2" class="o" style="left:0;right:0;top:106px;text-align:center;z-index:41"><span style="display:inline-block;transform:rotate(-3deg);background:#b8323a;color:#fff;border-radius:9px;padding:4px 16px 7px;font:700 25px Oswald;box-shadow:0 6px 14px rgba(0,0,0,.5)">и будут новые!</span></div>'+FL
J[10]='rays(f+45);const D='+json.dumps(D)+''';pop('t1',f,2);let hit=-99;D.forEach((d,i)=>{const p=(f-d[0])/9;let y=p<=0?-760:p<1?L(-760,0,p*p):-13*Math.exp(-(p-1)*3.2)*Math.abs(S((p-1)*7));T('k'+i,d[3]*(1-cl(p)),y,L(d[1]+d[2],d[1],cl(p)),1,p<=0?0:1);if(p>=1)hit=Math.max(hit,d[0]+9)});
const q=f-hit;$('rays').parentNode.style.transform=q<3&&f<46?`translateY(${[2.5,-1.5,.8][q|0]||0}px)`:'';{const z=(f-41)/5;T('t2',0,0,0,z<=0?2.6:L(2.6,1,ez(z))*(1+.02*S(f*.4)),z<=0?0:1)}flash(0);if(f>=44&&f<49)flash(.25*(1-(f-44)/5));'''
# 11: финал
H[11]=bV()+CNV.format(z=1)+o('go',big('ПОЕХАЛИ!',72,58,'#fff','0 0 18px #4fd2ff,0 4px 0 #0d4f8a'),full+'z-index:9;transform-origin:50% 95px')+o('cards',re.sub(r'<svg width="\d+" height="\d+"','<svg width="100%"',CARDS),'left:4px;top:176px;width:172px;z-index:5')+o('phs',re.sub(r'<svg width="\d+" height="\d+"','<svg width="100%"',PH),'left:176px;top:184px;width:180px;z-index:5')+f'<img id="bad" class="o" src="{BAD}" style="left:44px;top:346px;width:272px;border-radius:10px;box-shadow:0 12px 26px rgba(0,0,0,.6),0 0 60px rgba(255,190,70,.35);z-index:9">'+o('w1',big('С КАРТАМИ ИЛИ',30,488,'#ffd34d')+big('НА ТЕЛЕФОНАХ',30,528,'#ffd34d'),full+'z-index:9;transform-origin:50% 520px')+FL
J[11]='''rays(f+105);flash(Math.max(.9*(1-f/6),f>=15?.45*(1-(f-15)/6):0),f<15?'#fff':'#ffdc8c');rain(f+200,80);pop('go',f,0);
const a=bk((f-3)/10,1.2);T('cards',L(-240,0,a),3*S(f*.13),-6+2*S(f*.1));T('phs',L(260,0,a),3*S(f*.13+2),5-2*S(f*.1));
const b=(f-10)/5;T('bad',0,b<1?0:6*S((f-15)*.14),-4,b<=0?2.8:b<1?L(2.8,1,ez(b)):1+.012*S((f-15)*.18),b<=0?0:1);shake(f,15,7);pop('w1',f,22);'''
def page(k): return f'<html><head><meta charset="utf-8"><style>*{{-webkit-font-smoothing:antialiased}}body{{margin:0;width:360px;height:640px;overflow:hidden;position:relative;background:#000}}.o{{position:absolute;will-change:transform}}</style></head><body><div style="position:absolute;inset:0;overflow:hidden">{H[k]}</div><script>{JS}\nwindow.FRM=f=>{{{J[k]}}};R(0)</script></body></html>'
ENC=['-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p']
async def render(ks_,frames_=None):
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');g=await b.new_page(viewport={'width':360,'height':640},device_scale_factor=2);g.on('pageerror',lambda e:print('ERR',e))
    for k in ks_:
      open(f'w/s{k}.html','w').write(page(k));await g.goto(f'file:///home/claude/mock/v2/w/s{k}.html');await g.evaluate('document.fonts.ready');await g.wait_for_timeout(500);t0=time.time()
      if frames_:
        for f in frames_:
          if f<N[k]: await g.evaluate(f'FRM({f})');await g.screenshot(path=f'w/t{k}_{f:02d}.jpg',type='jpeg',quality=85)
        continue
      pr=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-',*ENC,f'w/tmp_{k:02d}.mp4'],stdin=subprocess.PIPE)
      for f in range(N[k]): await g.evaluate(f'FRM({f})');pr.stdin.write(await g.screenshot(type='jpeg',quality=94))
      pr.stdin.close()
      if pr.wait()==0: os.rename(f'w/tmp_{k:02d}.mp4',f'w/seg_{k:02d}.mp4');print(k,N[k],round(time.time()-t0,1),flush=True)
    await b.close()
if __name__=='__main__':
  if sys.argv[1]=='test': asyncio.run(render([int(x) for x in sys.argv[2].split(',')],[int(x) for x in sys.argv[3].split(',')]))
  elif sys.argv[1]=='info': print(START,TOTAL,TOTAL/30)
  else: asyncio.run(render([int(x) for x in sys.argv[1].split(',')]))
