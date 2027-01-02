# Вариант Е в вечерней гамме: Е1 — сиреневая ночь, Е2 — изумрудный вечер
import mock3
from mock3 import *
PAL={'G':dict(p=('#c98ad8','#9a5bb8','#ffe3f2','#ffd35c','#dd9426','#4a1a66','#3a1252'),sky=('#2a0f4e','#f08ab0','#7d3a9c'),tint='#7a2fa0',yr='#8a2a8e',tx='#8a2a8e',cl='#ffd9ec'),
     'H':dict(p=('#f2dcc0','#cfae8c','#fffaf0','#ffcb52','#d68c22','#0d4a48','#0b3a3c'),sky=('#073a3e','#ffc98a','#2f8f7e'),tint='#0f7a6c',yr='#0d6a5e',tx='#b04a2a',cl='#ffe9cf')}
def make(k):
  q=PAL[k];p=q['p'];sk=q['sky'];c,d,l,g,gs,fr,ink=p
  def sky_(): return LG(sk[0],sk[1],sk[2])
  def bg(sc): # пейзаж фильма, перекрашенный в общую гамму
    a,s=sky_();return f'<defs>{a}</defs>'+SC[sc]()+f'<rect width="660" height="660" fill="{q["tint"]}" style="mix-blend-mode:color"/><rect width="660" height="660" fill="{s}" opacity=".5"/>'+stars(21,40,330,'#fff6cf')
  def back(y,t,a,f,sc,n,_):
    o=f'<defs>{SHD}{S3}</defs>'+bg(sc)+f'<circle cx="330" cy="440" r="210" fill="#ffe7b0" opacity=".2"/><g transform="translate(18 336) scale(1.04)">{small(p)}</g>'+lay(hill(6,634,12),ink)
    o+=yr(y,330,160,168,q['yr'],'#fffaf0')+f'<g filter="url(#s2)"><rect x="40" y="188" width="580" height="140" rx="22" fill="#fffaf0" stroke="{g}" stroke-width="6"/></g>'+block(t,330,193,540,92,66,'#2b1d3a')+T(f,330,316,min(31,520/tw(f)),q['tx'])
    z=min(31,580/tw(a));w=tw(a)*z+50;o+=f'<g filter="url(#s2)"><rect x="{330-w/2:.0f}" y="604" width="{w:.0f}" height="46" rx="23" fill="{ink}" stroke="{g}" stroke-width="3"/></g>'+T(a,330,627+z*.34,z,'#fff3d6')+T(f'№{n}',640,32,20,'#fffaf0','end')
    return svg(o)
  def front(code):
    a,s=sky_();o=f'<defs>{SHD}{S3}{a}</defs><rect width="660" height="660" fill="{s}"/>'+stars(8,60,330,'#fff6cf')+cloud(-20,250,1.1,q['cl'],.9)+cloud(520,240,1.1,q['cl'],.9)+f'<g transform="translate(0 4)">{big(p)}</g>'
    o+=f'<g filter="url(#s2)"><rect x="140" y="252" width="380" height="380" rx="20" fill="#fffaf0" stroke="{g}" stroke-width="9"/></g>'+T('ДИСНЕЙ',330,84,78,'#fff3d6',ex=f'stroke="{fr}" stroke-width="15" stroke-linejoin="round" style="paint-order:stroke"')
    return svg(o,f'<div style="position:absolute;left:158px;top:270px;width:344px;height:344px">{qr(code,37).replace("37mm","344px")}</div>')
  def lab():
    a,s=sky_();o=f'<defs>{SHD}{S3}{a}</defs><rect width="1016" height="448" fill="{s}"/><g transform="scale(1.54 1)">{stars(8,50,260,"#fff6cf")}</g>'+cloud(20,110,1.3,q['cl'],.9)+cloud(820,90,1.3,q['cl'],.9)
    o+=f'<g filter="url(#sh)"><rect x="0" y="352" width="1016" height="110" fill="{c}"/>{keys(0,336,1016,32,34)}</g>'
    for s_ in('translate(0 0)','translate(1016 0) scale(-1 1)'): o+=f'<g transform="{s_}"><g filter="url(#sh)">{body(212,176,64,350,(d,ink,c,g,gs,fr,ink))}{dome(212,178,64,(d,ink,c,g,gs,fr,ink),1)}</g><g filter="url(#sh)">{body(128,196,92,460,p)}{dome(128,200,92,p)}</g><g filter="url(#sh)">{body(40,262,78,460,p)}{horn(40,266,68,g,gs,ink)}<rect x="-6" y="256" width="92" height="16" rx="8" fill="{l}"/></g></g>'
    return o+T('ДИСНЕЙ',508,120,104,'#fff3d6',ex=f'stroke="{fr}" stroke-width="18" stroke-linejoin="round" style="paint-order:stroke"')
  return (front,back,('sea','savanna','snow'),('','',''),lab)
mock2.V.clear()
for k in PAL: mock2.V[k]=make(k)
if __name__=='__main__': asyncio.run(mock2.main())
