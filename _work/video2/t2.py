# 2. «Калинка» — балалайка и баян, разгон в танцевальный бит
from syn import *
mx=Mix()
def bayan(m,d):
  n=int(d*SR);f=hz(m);x=saw(f,n,det=-.004)+saw(f,n,det=.004)+.6*pulse(f*2,n,.3)
  x=lp(x,2600)*(1+.18*np.sin(2*np.pi*6*np.arange(n)/SR));return x*adsr(n,.015,.04)*.12
def bal(m,d):  # балалайка: тремоло-щипки
  n=int(d*SR);x=np.zeros(n);k=0
  while k<n: s=pluck(hz(m),.12,.9,.993);s=s[:n-k];x[k:k+len(s)]+=s;k+=int(.055*SR)
  return x*.55
def bass(m,d): n=int(d*SR);f=hz(m);x=lp(saw(f,n)+.7*np.sin(2*np.pi*np.arange(n)/SR*f),700);return x*ex(n,.18)*.55
E7=['E3','G#3','B3','D4','E4'];AM=['E3','A3','C4','E4','A4']
# разгон: балалайка бьёт аккорд E7 всё чаще + хлопки
t=0;i=0
while t<D0-.6:
  st=.32-.2*t/D0;mx.at(t,strum(E7,.3,.008,.5,bright=.9,damp=.994),1,.2);mx.at(t,clap(),.25+.4*t/D0,-.1);t+=st;i+=1
mx.at(0,riser(D0),1)
# запев «Ка-» на последней доле перед ударом
MEL=[('E5',1),('D5',1),('B4',.5),('C5',.5),('D5',1),('B4',.5),('C5',.5),('D5',1),('C5',.5),('B4',.5),('A4',1),('E5',.5),('E5',.5),
     ('D5',.75),('C5',.25),('B4',.5),('C5',.5),('D5',1),('B4',.5),('C5',.5),('D5',1),('C5',.5),('B4',.5),('A4',1.5)]
seq(mx,D0-B,MEL,bayan,1,-.15,legato=.9)
seq(mx,D0-B,MEL,lambda m,d:bal(m,d)*.5,1,.35,legato=.9)
# аккорды по тактам (2/4): E7 E7 E7 Am E7 E7 E7 Am
CH=[E7,E7,E7,AM,E7,E7,E7,AM,AM]
RT=['E2','E2','E2','A2','E2','E2','E2','A2','A2']
t=D0;i=0
while t<STOP-.01:
  bar=i//2;ch=CH[min(bar,8)];r=RT[min(bar,8)]
  mx.at(t,kick(),1); 
  if i%2: mx.at(t,clap(),.9,.1)
  mx.at(t,bass(r,B/2*.9),1);mx.at(t+B/2,bass(r[0]+'3',B/2*.9),1)
  mx.at(t+B/2,strum(ch,.18,.006,.45,bright=1,damp=.99),1,.4)
  mx.at(t+B/2,hat(True),.7,-.3);mx.at(t+B/4,tamb(),1,.5);mx.at(t+3*B/4,tamb(),1,.5)
  if t>STOP-1.1: mx.at(t+B/4,snare(),.5);mx.at(t+3*B/4,snare(),.6)
  t+=B;i+=1
mx.at(STOP-1,riser(1),.8)
# финал: удар и аккорд ля-минор тремоло
mx.at(STOP,boom(),1);mx.at(STOP,strum(AM+['C5','E5','A5'],1.6,.02,1.1,bright=1,damp=.998),1)
mx.at(STOP,bayan('A4',1.4)*ex(int(1.4*SR),.5),1);mx.at(STOP,bayan('C5',1.4)*ex(int(1.4*SR),.5),.8);mx.at(STOP,bayan('E5',1.4)*ex(int(1.4*SR),.5),.8)
mx.save('2-kalinka',verb=.2)
