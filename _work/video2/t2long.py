# «Калинка» для нового видео: 21,5 с = разгон + припев (16 долей) + проигрыш (4) + припев (16) + финал
import syn
syn.TOT=645/30;syn.STOP=50/30+18.0
from syn import *
TOT=syn.TOT;STOP=syn.STOP
src=open('/home/claude/mock/music/t2.py').read()
exec(src[src.index('def bayan'):src.index('# разгон')])
mx=Mix()
t=0
while t<D0-.6: st=.32-.2*t/D0;mx.at(t,strum(E7,.3,.008,.5,bright=.9,damp=.994),1,.2);mx.at(t,clap(),.25+.4*t/D0,-.1);t+=st
mx.at(0,riser(D0),1)
A=[('E5',1),('D5',1),('B4',.5),('C5',.5),('D5',1),('B4',.5),('C5',.5),('D5',1),('C5',.5),('B4',.5),('A4',1),('E5',.5),('E5',.5),
   ('D5',.75),('C5',.25),('B4',.5),('C5',.5),('D5',1),('B4',.5),('C5',.5),('D5',1),('C5',.5),('B4',.5),('A4',2)]
up=lambda m:mid(m)+12
T2=D0+20*B   # второй припев
seq(mx,D0-B,A,bayan,1,-.15,legato=.9);seq(mx,D0-B,A,lambda m,d:bal(m,d)*.5,1,.35,legato=.9)
seq(mx,T2-B,A,bayan,1,-.15,legato=.9);seq(mx,T2-B,A,lambda m,d:bal(up(m),d)*.5,1,.35,legato=.9);seq(mx,T2-B,A,lambda m,d:bayan(up(m),d)*.35,1,.1,legato=.9)
# проигрыш: бегущая балалайка вверх, хлопки «эй»
RUN=['A4','C5','E5','A5','G#5','E5','B4','E5','A4','B4','C5','D5']
for k,m in enumerate(RUN): mx.at(D0+16*B+k*B/4 if k<12 else 0,bal(m,B/4*.95)*.75,1,(-.3 if k%2 else .3))
CH=[E7,E7,E7,AM,E7,E7,E7,AM,AM,E7]+[E7,E7,E7,AM,E7,E7,E7,AM];RT=['A2' if c is AM else 'E2' for c in CH]
t=D0;i=0
while t<STOP-.01:
  bar=i//2;ch=CH[bar];r=RT[bar];br=16<=i<20
  mx.at(t,kick(),1)
  if i%2: mx.at(t,clap(),.9,.1)
  if br: mx.at(t+B/2,clap(),.8,-.2);mx.at(t,strum(ch,.4,.008,.7,bright=1,damp=.995),1,.1)
  mx.at(t,bass(r,B/2*.9),1);mx.at(t+B/2,bass(r[0]+'3',B/2*.9),1)
  mx.at(t+B/2,strum(ch,.18,.006,.45,bright=1,damp=.99),1,.4)
  mx.at(t+B/2,hat(True),.7,-.3);mx.at(t+B/4,tamb(),1,.5);mx.at(t+3*B/4,tamb(),1,.5)
  if i>=20: mx.at(t+B/4,hat(),.8,.3);mx.at(t+3*B/4,hat(),.8,-.3)
  if t>STOP-1.1 or i==19: mx.at(t+B/4,snare(),.5);mx.at(t+3*B/4,snare(),.6)
  t+=B;i+=1
mx.at(T2-1,riser(1),.6);mx.at(STOP-1,riser(1),.8)
mx.at(STOP,boom(),1);mx.at(STOP,strum(AM+['C5','E5','A5'],1.6,.02,1.1,bright=1,damp=.998),1)
for n_,g_ in (('A4',1),('C5',.8),('E5',.8)): mx.at(STOP,bayan(n_,1.4)*ex(int(1.4*SR),.5),g_)
# звуки действий
F=lambda sc,f:({2:50,3:110,4:170,5:215,6:290,7:350,8:410,9:470,10:515,11:575}[sc]+f)/30
def woosh(d=.28): n=int(d*SR);x=hp(lp(rng.standard_normal(n),4500),500);return x*np.sin(np.pi*np.arange(n)/n)**2*.55
def tick(f=1900,g=.5): n=int(.05*SR);t=np.arange(n)/SR;return (rng.standard_normal(n)*ex(n,.0025)*.7+np.sin(2*np.pi*f*t)*ex(n,.007)*.5)*g
def beep(f,d=.13): n=int(d*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*f*t)*adsr(n,.004,.04)*.45
def thud(): n=int(.16*SR);t=np.arange(n)/SR;return (np.sin(2*np.pi*np.cumsum(110+90*np.exp(-t*60))/SR)*ex(n,.04)+hp(rng.standard_normal(n),1800)*ex(n,.012)*.5)*.55
for a in (F(2,0),F(2,10),F(2,51),F(6,0),F(8,16),F(9,0),F(10,0),F(11,3)): mx.at(a,woosh(),1)
mx.at(F(2,31),thud(),1.2);mx.at(F(3,30),beep(1320));mx.at(F(3,30)+.1,beep(1760));mx.at(F(4,9),tick(900,1.1));mx.at(F(5,28),thud(),1)
for j,f in enumerate((1047,1319,1568)): mx.at(F(5,42)+j*.06,beep(f,.2),.8)
for f in (24,31,38,45): mx.at(F(6,f),thud(),.9)
import math
io=lambda t:4*t**3 if t<.5 else 1-(-2*t+2)**3/2
last=-1
for f in range(0,29*4):
  k=int(io(f/4/28 if f/4<28 else 1)*18)
  if k!=last: mx.at(F(7,10+f/4),tick(2100,.9),1,.15);last=k
mx.at(F(7,49),tick(900,1.2));mx.at(F(7,50),beep(1568,.16),.8)
for j,f in enumerate((784,1047,1319,1568)): mx.at(F(8,23)+j*.07,beep(f,.24),.8)
mx.at(F(9,17),tick(900,1.2))
for i in range(17): mx.at(F(10,round(2+i*2.35)+9),thud(),.75,rng.uniform(-.5,.5))
mx.at(F(10,44),thud(),1.3)
mx.save('/home/claude/mock/v2/w/muz',verb=.2)
