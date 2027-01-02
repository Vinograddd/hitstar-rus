# Третий круг: Е — «Музыкальный дворец» (свой рисунок): стены с клавишами, башни-трубы с граммофонными раструбами, окна-эквалайзеры, ворота-кассета.
from mock2 import *
import mock2
# стена, тень, светлая, раструб, раструб-тень, рамка текста, чернила
PC=dict(base=('#f08a6a','#d2654f','#ffd9b8','#ffcf57','#d98e1f','#7a2448','#5a1a3c'),sea=('#37b39f','#1f8a80','#c9f5e4','#ffcf57','#d98e1f','#0b4a5e','#0b3f55'),savanna=('#e8853c','#bd5a26','#ffe0ae','#ffe07a','#d98e1f','#6b1f22','#4a1420'),snow=('#8f9be6','#6a74c8','#eef2ff','#ffd66b','#d98e1f','#2a3a8f','#24307a'))
def nt(x,y,k,c,r=0): return f'<g transform="translate({x} {y}) rotate({r}) scale({k})"><path d="M8 40V6L36 0V34" fill="none" stroke="{c}" stroke-width="5"/><path d="M8 11L36 5" stroke="{c}" stroke-width="9"/><ellipse cx="1" cy="41" rx="9" ry="7" fill="{c}"/><ellipse cx="29" cy="35" rx="9" ry="7" fill="{c}"/></g>'
def horn(cx,y,w,g,gs,ink):
  """Граммофонный раструб, смотрит вверх; y — низ горлышка"""
  H=w*.95;r=w*.72;t=y-H;n=7;s=2*r/n
  o=f'<path d="M{cx-w*.13:.1f} {y}C{cx-w*.13:.1f} {y-H*.5:.1f} {cx-r*.62:.1f} {y-H*.62:.1f} {cx-r:.1f} {t:.1f}H{cx+r:.1f}C{cx+r*.62:.1f} {y-H*.62:.1f} {cx+w*.13:.1f} {y-H*.5:.1f} {cx+w*.13:.1f} {y}z" fill="{g}"/><path d="M{cx+w*.02:.1f} {y}C{cx+w*.05:.1f} {y-H*.5:.1f} {cx+r*.3:.1f} {y-H*.6:.1f} {cx+r*.45:.1f} {t:.1f}H{cx+r:.1f}C{cx+r*.62:.1f} {y-H*.62:.1f} {cx+w*.13:.1f} {y-H*.5:.1f} {cx+w*.13:.1f} {y}z" fill="{gs}"/>'
  o+=f'<path d="M{cx-r:.1f} {t:.1f}'+''.join(f'a{s/2:.1f} {s*.42:.1f} 0 0 1 {s:.1f} 0' for _ in range(n))+''.join(f'a{s/2:.1f} {s*.42:.1f} 0 0 1 {-s:.1f} 0' for _ in range(n))+f'z" fill="{g}"/><ellipse cx="{cx}" cy="{t:.1f}" rx="{r*.84:.1f}" ry="{r*.17:.1f}" fill="{ink}"/><ellipse cx="{cx}" cy="{t+3:.1f}" rx="{r*.5:.1f}" ry="{r*.09:.1f}" fill="{gs}"/>'
  return o
def tower(cx,top,w,base,p,seed=1,hr=1,disc=0):
  c,d,l,g,gs,fr,ink=p;x=cx-w/2;o=(horn(cx,top+2,w,g,gs,ink) if hr else '')
  o+=f'<rect x="{x}" y="{top}" width="{w}" height="{base-top}" fill="{c}"/>'+''.join(f'<rect x="{x+w*q}" y="{top}" width="{w*.1}" height="{base-top}" fill="{d}" opacity="{v}"/>' for q,v in((.2,.35),(.5,.45),(.78,.75),(.9,1)))
  o+=f'<rect x="{x-8}" y="{top-4}" width="{w+16}" height="20" rx="10" fill="{l}"/><rect x="{x-5}" y="{top+150}" width="{w+10}" height="14" rx="7" fill="{l}"/>'
  r=random.Random(seed);yy=top+132
  o+=f'<rect x="{cx-w*.3}" y="{top+32}" width="{w*.6}" height="104" rx="{w*.14}" fill="{ink}"/>'
  for i in range(3):
    for j in range(r.randrange(3,8)): o+=f'<rect x="{cx-w*.23+i*w*.165:.1f}" y="{yy-8-j*12}" width="{w*.13:.1f}" height="8" rx="2" fill="{"#ff5f6d" if j>5 else "#ffd23f" if j>3 else "#6ff0b0"}"/>'
  if disc: y=top+214;q=w*.36;o+=f'<circle cx="{cx}" cy="{y}" r="{q:.1f}" fill="#1b1622" stroke="{l}" stroke-width="5"/>'+''.join(f'<circle cx="{cx}" cy="{y}" r="{q*k:.1f}" fill="none" stroke="#4a4258" stroke-width="1.600"/>' for k in(.84,.7,.56))+f'<circle cx="{cx}" cy="{y}" r="{q*.36:.1f}" fill="{g}"/><circle cx="{cx}" cy="{y}" r="3" fill="#1b1622"/>'
  return o
def keys(x,y,w,n,h=46):
  s=w/n;return f'<g filter="url(#s2)">'+''.join(f'<rect x="{x+i*s+1:.1f}" y="{y}" width="{s-2:.1f}" height="{h}" rx="5" fill="#fffdf6"/>' for i in range(n))+''.join(f'<rect x="{x+(i+1)*s-s*.28:.1f}" y="{y-2}" width="{s*.56:.1f}" height="{h*.6:.1f}" rx="4" fill="#221a2c"/>' for i in range(n-1) if i%7 not in(2,6))+'</g>'
def reels(cx,y,w,h,ink,g):
  o=f'<rect x="{cx-w/2}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{ink}"/>'
  for s in(-1,1): X=cx+s*(w/2-h*.52);o+=f'<circle cx="{X}" cy="{y+h/2}" r="{h*.36:.1f}" fill="#fff8ec"/><circle cx="{X}" cy="{y+h/2}" r="{h*.17:.1f}" fill="{ink}"/>'+''.join(f'<rect x="{X-2.5}" y="{y+h*.18:.1f}" width="5" height="{h*.13:.1f}" fill="{ink}" transform="rotate({a} {X} {y+h/2})"/>' for a in range(0,360,60))
  return o+f'<rect x="{cx-w*.14}" y="{y+h*.3:.1f}" width="{w*.28}" height="{h*.4:.1f}" rx="4" fill="{g}"/>'
def dome(cx,y,w,p,alt=0,top=1):
  """Круглый ребристый купол с нотой-флюгером; y — низ купола"""
  c,d,l,g,gs,fr,ink=p;R_=w*.6;h=w*.72;A,B=(g,gs) if not alt else (fr,ink)
  P=lambda k:f'M{cx} {y-h:.1f}C{cx+k*R_*.75:.1f} {y-h*.98:.1f} {cx+k*R_*1.16:.1f} {y-h*.34:.1f} {cx+k*R_*.86:.1f} {y}H{cx-k*R_*.86:.1f}C{cx-k*R_*1.16:.1f} {y-h*.34:.1f} {cx-k*R_*.75:.1f} {y-h*.98:.1f} {cx} {y-h:.1f}z'
  o=f'<path d="{P(1)}" fill="{B}"/><path d="{P(.7)}" fill="{A}"/><path d="{P(.36)}" fill="{B}"/><path d="{P(.13)}" fill="{l}" opacity=".85"/>'
  if top: o+=f'<path d="M{cx} {y-h+3:.1f}V{y-h-w*.16:.1f}" stroke="{gs}" stroke-width="{max(3,w*.05):.1f}"/>'+nt(cx-w*.12,y-h-w*.5,w/110,l)
  return o+f'<rect x="{cx-w*.6:.1f}" y="{y-3}" width="{w*1.2:.1f}" height="{max(8,w*.13):.1f}" rx="{w*.065:.1f}" fill="{l}"/>'
def win(x,y,w,h,ink,lit='#ffe48a'): return f'<path d="M{x-w/2-4:.1f} {y+h+4}V{y:.1f}a{w/2+4:.1f} {w/2+5:.1f} 0 0 1 {w+8} 0V{y+h+4}z" fill="{ink}"/><path d="M{x-w/2:.1f} {y+h}V{y:.1f}a{w/2:.1f} {w/2:.1f} 0 0 1 {w} 0V{y+h}z" fill="{lit}"/><path d="M{x} {y-w/2:.1f}V{y+h}M{x-w/2:.1f} {y+h*.45:.1f}H{x+w/2:.1f}" stroke="{ink}" stroke-width="2.5"/>'
def body(cx,y,w,b,p,n=1,win_=1,rows=9):
  c,d,l,g,gs,fr,ink=p;x=cx-w/2;o=f'<rect x="{x:.1f}" y="{y}" width="{w}" height="{b-y}" fill="{c}"/><rect x="{cx+w*.22:.1f}" y="{y}" width="{w*.28:.1f}" height="{b-y}" fill="{d}" opacity=".7"/><rect x="{x:.1f}" y="{y}" width="{w*.12:.1f}" height="{b-y}" fill="{l}" opacity=".45"/>'
  if win_:
    ww=w*.3/(n**.35);hh=ww*1.35;yy=y+ww*.5+w*.2;k=0
    while yy+hh<b-10 and k<rows: o+=''.join(win(cx+(i-(n-1)/2)*w/(n+.3),yy,round(ww,1),round(hh,1),ink) for i in range(n));yy+=hh+ww*1.05;k+=1
  return o
def eqz(cx,y,w,h,ink,seed):
  r=random.Random(seed);n=5;o=f'<rect x="{cx-w/2}" y="{y}" width="{w}" height="{h}" rx="6" fill="{ink}"/>';s=(w-10)/n;m=int((h-8)//7)
  return o+''.join(f'<rect x="{cx-w/2+5+i*s+1:.1f}" y="{y+h-9-j*7:.1f}" width="{s-2:.1f}" height="5" rx="1" fill="{"#ff5f6d" if j>m-2 else "#ffd23f" if j>m-4 else "#6ff0b0"}"/>' for i in range(n) for j in range(r.randrange(2,m)))
def small(p):
  """Дворец целиком: поле 600×270, земля y=270"""
  c,d,l,g,gs,fr,ink=p;q=(d,ink,c,g,gs,fr,ink)
  o='<g filter="url(#sh)">'+''.join(body(x,112,46,275,q)+dome(x,114,46,q,1) for x in(176,424))+'</g>'
  o+='<g filter="url(#sh)">'+''.join(body(x,104,62,275,p,1)+dome(x,106,62,p) for x in(118,482))+'</g>'
  o+=f'<g filter="url(#sh)"><rect x="40" y="196" width="520" height="80" fill="{c}"/><rect x="40" y="236" width="520" height="40" fill="{d}" opacity=".5"/>{keys(40,180,200,9,26)}{keys(360,180,200,9,26)}'+''.join(win(x,222,20,26,ink) for x in(88,150,212,388,450,512))+'</g>'
  o+=f'<g filter="url(#sh)">{body(300,104,150,275,p,1,0)}{dome(300,108,150,p,0,0)}{horn(300,8,44,g,gs,ink)}<rect x="219" y="100" width="162" height="18" rx="9" fill="{l}"/>{eqz(300,126,112,40,ink,4)}</g>'
  o+=f'<path d="M252 275V212a48 42 0 0 1 96 0V275z" fill="{l}"/><path d="M260 275V214a40 34 0 0 1 80 0V275z" fill="{ink}"/>'+reels(300,216,66,26,'#fff3d6',g).replace('#fff8ec',ink)
  o+='<g filter="url(#sh)">'+''.join(body(x,150,58,275,p,1)+horn(x,154,54,g,gs,ink)+f'<rect x="{x-35}" y="146" width="70" height="14" rx="7" fill="{l}"/>' for x in(34,566))+'</g>'
  return o
def backF(y,t,a,f,g,n,c):
  p=PC[g];cc,d,l,gd,gs,fr,ink=p;o=f'<defs>{SHD}{S3}</defs>'+SC[g]()
  o+=f'<g transform="translate(18 336) scale(1.04)">{small(p)}</g>'
  o+=lay(hill(6,634,12),ink)
  o+=yr(y,330,160,168,c,'#fffaf0')
  o+=f'<g filter="url(#s2)"><rect x="40" y="188" width="580" height="140" rx="22" fill="#fffaf0" stroke="{gd}" stroke-width="6"/></g>'+block(t,330,193,540,92,66,'#2b1d3a')+T(f,330,316,min(31,520/tw(f)),c)
  z=min(31,580/tw(a));w=tw(a)*z+50;o+=f'<g filter="url(#s2)"><rect x="{330-w/2:.0f}" y="604" width="{w:.0f}" height="46" rx="23" fill="{ink}" stroke="{gd}" stroke-width="3"/></g>'+T(a,330,627+z*.34,z,'#fff3d6')+T(f'№{n}',640,32,20,'#fffaf0','end')
  return svg(o)
def big(p,W_=660):
  """Дворец во всю карту, середина закрыта табличкой с QR-кодом"""
  c,d,l,g,gs,fr,ink=p;q=(d,ink,c,g,gs,fr,ink);m=W_/2
  o='<g filter="url(#sh)">'+''.join(body(x,196,58,680,q)+dome(x,198,58,q,1) for x in(m-116,m+116))+'</g>'
  o+=f'<g filter="url(#sh)">{body(m,190,150,680,p,1,0)}{dome(m,206,150,p,0,0)}</g>'
  o+='<g filter="url(#sh)">'+''.join(body(x,238,84,680,p,1)+dome(x,242,84,p) for x in(m-198,m+198))+'</g>'
  o+=f'<g filter="url(#sh)"><rect x="0" y="470" width="{W_}" height="200" fill="{c}"/><rect x="0" y="560" width="{W_}" height="100" fill="{d}" opacity=".5"/>{keys(0,446,W_,20,38)}</g>'
  return o+'<g filter="url(#sh)">'+''.join(body(x,330,82,680,p,1)+horn(x,334,74,g,gs,ink)+f'<rect x="{x-49}" y="324" width="98" height="18" rx="9" fill="{l}"/>' for x in(44,W_-44))+'</g>'
def sky_(): a,s=LG('#168f9a','#ffe2b0','#8fd8c0');return a,s
def frontF(code):
  p=PC['base'];c,d,l,g,gs,fr,ink=p;a,s=sky_();o=f'<defs>{SHD}{S3}{a}</defs><rect width="660" height="660" fill="{s}"/>'+cloud(-20,250,1.1,'#fff',.9)+cloud(520,240,1.1,'#fff',.9)
  o+=f'<g transform="translate(0 4)">{big(p)}</g>'
  o+=f'<g filter="url(#s2)"><rect x="140" y="252" width="380" height="380" rx="20" fill="#fffaf0" stroke="{g}" stroke-width="9"/></g>'
  o+=T('ДИСНЕЙ',330,84,78,'#fff3d6',ex=f'stroke="{fr}" stroke-width="15" stroke-linejoin="round" style="paint-order:stroke"')
  return svg(o,f'<div style="position:absolute;left:158px;top:270px;width:344px;height:344px">{qr(code,37).replace("37mm","344px")}</div>')
def labF():
  p=PC['base'];c,d,l,g,gs,fr,ink=p;a,s=sky_();o=f'<defs>{SHD}{S3}{a}</defs><rect width="1016" height="448" fill="{s}"/>'+cloud(20,110,1.3,'#fff',.9)+cloud(820,90,1.3,'#fff',.9)
  for s_ in('translate(0 0)','translate(1016 0) scale(-1 1)'):
    o+=f'<g transform="{s_}"><g filter="url(#sh)">{body(212,176,64,460,(d,ink,c,g,gs,fr,ink))}{dome(212,178,64,(d,ink,c,g,gs,fr,ink),1)}</g><g filter="url(#sh)">{body(128,196,92,460,p)}{dome(128,200,92,p)}</g><g filter="url(#sh)"><rect x="0" y="352" width="512" height="110" fill="{c}"/>{keys(0,336,508,16,34)}</g><g filter="url(#sh)">{body(40,262,78,460,p)}{horn(40,266,68,g,gs,ink)}<rect x="-6" y="256" width="92" height="16" rx="8" fill="{l}"/></g></g>'
  return o+T('ДИСНЕЙ',508,120,104,'#fff3d6',ex=f'stroke="{fr}" stroke-width="18" stroke-linejoin="round" style="paint-order:stroke"')
mock2.V.clear();mock2.V['F']=(frontF,backF,('sea','savanna','snow'),('#c8321f','#a32418','#1f4f9c'),labF)
if __name__=='__main__': asyncio.run(mock2.main())
