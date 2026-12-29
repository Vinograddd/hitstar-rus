import numpy as np,wave,subprocess
SR=44100;TOT=350/30;D0=50/30;STOP=(350-60+13)/30;B=.5
rng=np.random.default_rng(3)
class Mix:
  def __init__(s): n=int(SR*(TOT+2));s.L=np.zeros(n);s.R=np.zeros(n)
  def at(s,t,x,g=1.0,pan=0.0):
    i=int(round(t*SR));
    if i<0: x=x[-i:];i=0
    j=min(len(s.L),i+len(x));x=x[:j-i]*g
    s.L[i:j]+=x*np.sqrt((1-pan)/2)*1.41;s.R[i:j]+=x*np.sqrt((1+pan)/2)*1.41
  def save(s,fn,verb=.25,drive=2.0):
    for ch in (s.L,s.R):
      ir=rng.standard_normal(int(1.4*SR))*np.exp(-np.arange(int(1.4*SR))/(.32*SR));ir[:int(.015*SR)]=0;ir/=np.sqrt((ir**2).sum())*5
      n=len(ch)+len(ir);ch+=np.fft.irfft(np.fft.rfft(ch,n)*np.fft.rfft(ir,n))[:len(ch)]*verb
    M=int(SR*TOT);L=s.L[:M];R=s.R[:M];f=int(.25*SR);L[-f:]*=np.linspace(1,0,f);R[-f:]*=np.linspace(1,0,f)
    pk=max(abs(L).max(),abs(R).max());L=np.tanh(drive*L/pk)/np.tanh(drive);R=np.tanh(drive*R/pk)/np.tanh(drive)
    w=wave.open(fn+'.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR)
    w.writeframes((np.stack([L,R],1)*.9*32767).astype('<i2').tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',fn+'.wav','-b:a','192k',fn+'.mp3'],check=True)
NT={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def mid(n):
  if isinstance(n,(int,float)): return n
  k=NT[n[0]];o=n[1:]
  if o[0]=='#': k+=1;o=o[1:]
  elif o[0]=='b': k-=1;o=o[1:]
  return 12*(int(o)+1)+k
def hz(n): return 440*2**((mid(n)-69)/12)
def ex(n,d): return np.exp(-np.arange(n)/(d*SR))
def adsr(n,a=.005,r=.04):
  e=np.ones(n);na=min(n,int(a*SR));nr=min(n,int(r*SR))
  if na: e[:na]=np.linspace(0,1,na)
  if nr: e[-nr:]*=np.linspace(1,0,nr)
  return e
def lp(x,fc):
  n=len(x);X=np.fft.rfft(x,2*n);f=np.fft.rfftfreq(2*n,1/SR);return np.fft.irfft(X/(1+(1j*f/fc))**2)[:n]
def hp(x,fc):
  n=len(x);X=np.fft.rfft(x,2*n);f=np.fft.rfftfreq(2*n,1/SR);h=(1j*f/fc)/(1+1j*f/fc);return np.fft.irfft(X*h*h)[:n]
def phase(f,n,vib=0,vr=5.5,det=0):
  t=np.arange(n)/SR;ff=f*(1+det)*(1+vib*np.sin(2*np.pi*vr*t)*np.minimum(1,t*3));return np.cumsum(ff)/SR
def saw(f,n,**k): return 2*(phase(f,n,**k)%1)-1
def pulse(f,n,duty=.5,**k): return np.where(phase(f,n,**k)%1<duty,1.0,-1.0)
def tri(f,n): p=phase(f,n)%1;return 4*np.abs(p-.5)-1
# --- ударные
def kick(g=1):
  n=int(.35*SR);t=np.arange(n)/SR;f=45+130*np.exp(-t*38);x=np.sin(2*np.pi*np.cumsum(f)/SR)*ex(n,.13)
  x[:200]+=rng.standard_normal(200)*np.linspace(.6,0,200);return x*g
def snare():
  n=int(.25*SR);t=np.arange(n)/SR;x=hp(rng.standard_normal(n),1500)*ex(n,.07)*.8+np.sin(2*np.pi*190*t)*ex(n,.04)*.7;return x*.55
def clap():
  n=int(.22*SR);x=np.zeros(n)
  for o in (0,.01,.02): k=int(o*SR);x[k:]+=rng.standard_normal(n-k)*ex(n-k,.01)
  x+=rng.standard_normal(n)*ex(n,.06)*.4;return hp(x,900)*.6
def hat(o=False): n=int((.2 if o else .05)*SR);return hp(rng.standard_normal(n),7000)*ex(n,.07 if o else .012)*.35
def tamb(): n=int(.09*SR);x=hp(rng.standard_normal(n),6000)*ex(n,.025);x*=1+.5*np.sin(np.arange(n)/SR*2*np.pi*60);return x*.22
def boom(g=1):
  n=int(1.9*SR);t=np.arange(n)/SR;f=36+95*np.exp(-t*11);x=np.sin(2*np.pi*np.cumsum(f)/SR)*ex(n,.55)
  x+=lp(rng.standard_normal(n),2500)*ex(n,.09)*.5;x+=hp(rng.standard_normal(n),3000)*ex(n,.03)*.3;return x*1.2*g
def riser(d):
  n=int(d*SR);x=hp(rng.standard_normal(n),600)*np.linspace(0,1,n)**2.5;return x*.35
# --- щипковые (Карплус–Стронг, блоками по периоду)
def pluck(f,d,bright=.5,damp=.996):
  n=int(d*SR);P=max(2,int(SR/f));y=np.zeros(n+P)
  y[:P]=lp(rng.uniform(-1,1,P*4),f*(2+10*bright))[:P] if P>8 else rng.uniform(-1,1,P)
  k=P
  while k<n+P:
    e=min(k+P,n+P);seg=y[k-P:e-P];prev=np.r_[y[k-P-1] if k-P-1>=0 else 0,seg[:-1]]
    y[k:e]=damp*.5*(seg+prev);k=e
  return y[P:]*adsr(n,.001,.02)
def strum(ns,d,dt=.012,g=1,**k):
  n=int(d*SR+dt*len(ns)*SR);x=np.zeros(n)
  for i,m in enumerate(ns): s=pluck(hz(m),d,**k);o=int(i*dt*SR);x[o:o+len(s)]+=s
  return x*g
def seq(mx,t0,mel,fn,g=1,pan=0,step=B,legato=.92):
  t=t0
  for nn,dur in mel:
    if nn is not None: mx.at(t,fn(nn,dur*step*legato),g,pan)
    t+=dur*step
  return t
