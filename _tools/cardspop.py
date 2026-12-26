# PDF колоды 6 «Русская попса»: карты 66 мм, стиль «Глянцевый журнал». Сначала чёрно-белые листы, потом цветные.
# Запуск: python3 _tools/cardspop.py  →  print/hitstar-rus-koloda-6.pdf   (шрифт Dela Gothic One, OFL, лежит в _tools/fonts)
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cardsrock import *
S6=sorted(json.load(open(ROOT+'/data/songs-6.json'))['songs'],key=lambda s:s['card'])
DG=''.join(f'@font-face{{font-family:"dela";unicode-range:{u};src:url(data:font/woff2;base64,{base64.b64encode(open(f"{ROOT}/_tools/fonts/dela-{n}.woff2","rb").read()).decode()}) format("woff2")}}' for n,u in(('cyrillic','U+0400-045F,U+0490-0491,U+2116'),('latin','U+0000-00FF,U+2000-206F')))
def heart(x,y,r,c,rot=0,st=''): return f'<path transform="translate({x} {y}) rotate({rot}) scale({r})" d="M0 .95C-1.5 -.1 -1.05 -1 -.5 -1C-.2 -1 0 -.75 0 -.55C0 -.75 .2 -1 .5 -1C1.05 -1 1.5 -.1 0 .95z" fill="{c}" {st}/>'
def st5(x,y,r,c,rot=-90,st=''): return '<path d="M'+'L'.join(f'{x+(r if i%2==0 else r*.45)*math.cos(math.radians(rot+i*36)):.2f} {y+(r if i%2==0 else r*.45)*math.sin(math.radians(rot+i*36)):.2f}' for i in range(10))+f'z" fill="{c}" stroke-linejoin="round" {st}/>'
def boom(x,y,r,c,n=14,q=.78,st=''): return '<path d="M'+'L'.join(f'{x+(r if i%2 else r*q)*math.cos(i*math.pi/n):.2f} {y+(r if i%2 else r*q)*math.sin(i*math.pi/n):.2f}' for i in range(2*n))+f'z" fill="{c}" {st}/>'
def halft(c,x0,y0,x1,y1,s=2.4,r=.62,f=lambda x,y:1):
  o='';j=0;y=y0
  while y<y1:
    x=x0+(s/2 if j%2 else 0)
    while x<x1:
      q=r*f(x,y)
      if q>.08:o+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{q:.2f}" fill="{c}"/>'
      x+=s
    y+=s*.86;j+=1
  return o
# палитры «номеров журнала»: фон, лучи, полоса, тень, волосы, кофта
PAL=[('#ffe23d','#ffcf1f','#ff2f86','#19c8e8','#7a2be0','#19c8e8'),('#4fdcf2','#2fc9e6','#ff2f86','#ffe23d','#ff8a1f','#ffe23d'),('#ff8fc4','#ff76b4','#5a24c9','#ffe23d','#ffd21f','#19c8e8'),('#b6ee4a','#a0e02c','#5a24c9','#ff8fc4','#e5194f','#ff2f86'),('#ffab4a','#ff9a2a','#d81260','#fff27a','#1f49c9','#ffe23d')]
def T(x,y,z,t,c,f='dela',rot=0,st='',anc='middle',ls=0): return f'<text x="{x}" y="{y}" font-family="{f}" font-size="{z}" fill="{c}" text-anchor="{anc}" letter-spacing="{ls}" transform="rotate({rot} {x} {y})" {st}>{t}</text>'
def barcode(x,y,w,h,seed=3):
  r=random.Random(seed);o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff"/>';p=x+.7
  while p<x+w-1:
    q=r.choice((.22,.22,.4,.6));o+=f'<rect x="{p:.2f}" y="{y+.6}" width="{q}" height="{h-1.2}" fill="#000"/>';p+=q+r.choice((.25,.3,.5))
  return o
def girl(x,y,k,v,hair,top,skin,L,lip,gl,col):
  # певица в стиле поп-арт: волосы, очки-звёзды, микрофон
  W=f'stroke="{L}" stroke-width=".55" stroke-linejoin="round" stroke-linecap="round"'
  H=['M-8.6 7C-12.6 3 -11.8 -3 -10.2 -5.6C-10.6 -11.4 -5 -15 0 -14.6C5.4 -15 10.6 -11 10.2 -5.6C12 -2.6 12.4 3.4 8.6 7z',
     'M-7.6 3.4C-9.8 -1 -9.6 -9 -6.4 -11.6C-4 -14 4 -14 6.4 -11.6C9.6 -9 9.8 -1 7.6 3.4z',
     'M-7 2C-14 5 -15.4 -1.4 -11.6 -4.4C-12.6 -8.6 -9 -10 -7.2 -8.6C-6 -12.6 -2.6 -13.4 0 -13.2C2.6 -13.4 6 -12.6 7.2 -8.6C9 -10 12.6 -8.6 11.6 -4.4C15.4 -1.4 14 5 7 2z'][v]
  o=f'<g transform="translate({x} {y}) scale({k})"><path d="{H}" fill="{hair}" {W}/>'
  o+=f'<path d="M-2.1 3V8.4H2.1V3z" fill="{skin}" {W}/><path d="M-11 16C-11 10 -7 8.6 -3 7.8Q0 10.2 3 7.8C7 8.6 11 10 11 16z" fill="{top}" {W}/>'
  o+=f'<path d="M-5.4 -5C-5.6 2 -3 5 0 5S5.6 2 5.4 -5C5 -9.4 -5 -9.4 -5.4 -5z" fill="{skin}" {W}/>'
  o+=['<path d="M-6 -3.4C-6.6 -8.8 -2 -10.6 1.6 -9.6C-.6 -8.6 -4.4 -7.4 -6 -3.4zM6 -3.4C6.4 -7 4 -9.6 .6 -9.6C2 -8.4 4.6 -7 6 -3.4z" fill="{h}" {w}/>','<path d="M-6.4 -3.8V-8.4C-4 -11.4 4 -11.4 6.4 -8.4V-3.8L5 -5.2H-5z" fill="{h}" {w}/>','<path d="M-6 -3.6C-6 -8.4 -3 -10.2 0 -9.2C3 -10.2 6 -8.4 6 -3.6C4.6 -7 2 -7.4 0 -7.6C-2 -7.4 -4.6 -7 -6 -3.6z" fill="{h}" {w}/>'][v].format(h=hair,w=W)
  o+=st5(-2.7,-2.4,3.1,gl,-96,W)+st5(2.7,-2.4,3.1,gl,-84,W)+f'<path d="M-3.5 -3.2L-2.4 -2.4M1.9 -3.2L3 -2.4" stroke="#fff" stroke-width=".5" stroke-linecap="round"/>'
  o+=f'<path d="M-1.9 1.9Q0 1 1.9 1.9Q1.4 4.1 0 4.1T-1.9 1.9z" fill="{lip}" {W}/>'
  o+=f'<g transform="translate(4.4 6.2) rotate(34)"><path d="M-1.2 1.6L-.7 9H.7L1.2 1.6z" fill="{L}"/><circle r="2.3" fill="{"#e6ecf2" if col else "#fff"}" {W}/><path d="M-2 -.6H2M-2 .7H2M-.7 -2V2M.7 -2V2" stroke="{L}" stroke-width=".28"/></g><path d="M5.6 15.6C5 13 2.4 13.2 1 11.6C.2 10.4 1.6 9.6 2.6 10.4C4 9.4 6 11 7 12.4z" fill="{skin}" {W}/>'
  return o+'</g>'
def bolt(x,y,k,c,L,r=0): return f'<path transform="translate({x} {y}) rotate({r}) scale({k})" d="M1 -4L-2.4 .6H-.2L-1.2 4L2.6 -1H.4z" fill="{c}" stroke="{L}" stroke-width=".5" stroke-linejoin="round"/>'
def Gbk(s,col):
  bg,ra,p,sh,hr,tp=PAL[s['card']%5] if col else ('#fff','#fff',K,'#fff','#000','#fff');L='#1c0f2e' if col else K
  A,y,TT=s['artist'],s['year'],'«'+s['title']+'»'
  sv=(f'<rect x="-3" y="-3" width="72" height="72" fill="{bg}"/>'+fan(33,58,70,ra,bg,22,-math.pi*1.1,math.pi*.1)+halft('#fff',-2,34,68,68,2.4,.8,lambda x,yy:max(0,(abs(x-33)-9)/24)*max(0,(yy-34)/30)) if col else halft(K,-1,50,68,68,2.2,.72,lambda x,yy:max(0,(abs(x-33)-12)/20)*max(0,(yy-48)/16)))
  sv+=f'<path d="M-3 -3H69V12.6L-3 14.4z" fill="{L}"/><path d="M-3 -3H69V11.6L-3 13.4z" fill="{p}"/>'
  sv+=boom(33,63.6,15.6,'#fff',18,.84,f'stroke="{L}" stroke-width=".6"')
  sv+=girl(33,58.6,.68,s['card']%3,hr,tp,'#ffd9bd' if col else '#fff',L,'#e5194f' if col else K,('#ff2f86' if p!='#ff2f86' else '#1c0f2e') if col else K,col)
  sv+=st5(12.4,57.8,3,sh if col else '#fff',-100,f'stroke="{L}" stroke-width=".55"')+bolt(53.6,56.4,.86,sh if col else '#fff',L,12)+st5(6.6,62.6,1.7,p if col else K,-80,f'stroke="{L}" stroke-width=".4"' if col else '')
  zt=fs(TT,[(16,5.3),(20,4.9),(25,4.3),(99,4.1)])
  yr=f'<div class="a yy" style="top:14.2mm;height:22.4mm;color:{"#fff" if col else K};font-family:bungee;'+(f'-webkit-text-stroke:.0mm {L};text-shadow:'+','.join(f'{a*.55}mm {b*.55}mm 0 {L}' for a in(-1,0,1) for b in(-1,0,1) if a or b)+f',1.1mm 1.1mm 0 {p},1.35mm 1.35mm 0 {L};' if col else '')+f'"><span>{y}</span></div>'
  tt=f'<div class="a" style="top:37.2mm;height:11mm;display:flex;align-items:center;justify-content:center"><div class="ti" style="position:static;transform:rotate(-1.6deg);background:{"#fff" if col else "#fff"};border:.5mm solid {L};{"box-shadow:.8mm .8mm 0 "+L+";"}padding:.9mm 2.4mm 1.1mm;max-width:'+('57' if len(TT)<=25 else '52')+'mm;'+('white-space:nowrap;' if len(TT)<=25 else '')+f'text-align:center;font-weight:700;line-height:1.08;color:{L};font-size:{zt}mm;display:inline-block;height:auto;width:auto">{TT}</div></div>'
  return card(sv,f'<div class="a ar" style="top:.6mm;padding:0 5mm;color:#fff;font-size:{fs(A,[(13,6.4),(17,5.4),(26,4.6),(99,4)])}mm">{A}</div>'+yr+tt+f'<div class="nn" style="background:{L};color:#fff">№ {s["card"]}</div>',bg,L)
def Gfr(s,col):
  y,ra,p,c,L=('#ffe23d','#ffcf1f','#ff2f86','#19c8e8','#1c0f2e') if col else ('#fff','#fff',K,'#fff',K)
  sv=(f'<rect x="-3" y="-3" width="72" height="72" fill="{y}"/>'+fan(33,34,70,ra,y,30,-math.pi,math.pi) if col else halft(K,-1,16,68,56,2.2,.8,lambda x,yy:max(0,(abs(x-33)-17)/17)))
  sv+=f'<rect x="-3" y="-3" width="72" height="19" fill="{p}"/><path d="M-3 16H69" stroke="{L}" stroke-width=".6"/>'
  sv+=f'<g transform="translate(6 1.7) scale(.98)">'+T(0,3,2.7,'HITSTAR RUS','#fff','Oswald',0,'font-weight="600"','start',.25)+'</g>'+T(60,4.64,2.65,'ЖУРНАЛ ХИТОВ','#fff','Oswald',0,'font-weight="600"','end',.2)
  so=f'stroke="{L}" stroke-width="1.5" stroke-linejoin="round" paint-order="stroke"'
  if col: sv+=T(33.5,14.2,8.9,'ПОПСА',L,'dela',0,so.replace('1.5','1.7')+' textLength="54" lengthAdjust="spacingAndGlyphs"')
  sv+=T(33,13.7,8.9,'ПОПСА','#ffe23d' if col else '#fff','dela',0,(so if col else '')+' textLength="54" lengthAdjust="spacingAndGlyphs"')
  sv+=f'<rect x="-3" y="59.2" width="72" height="10" fill="{L}"/>'
  body=f'<div class="q" style="left:14.2mm;top:18.2mm;width:37.6mm;height:37.6mm;background:#fff;border:.6mm solid {L};padding:1.7mm;box-sizing:border-box">{qr(s["code"],34.2-1.2)}</div>'
  tx=lambda x,y0,ls,cc:''.join(T(x,y0+i*z*1.12+0,z,t,cc,'Oswald',0,'font-weight="700"') for i,(t,z) in enumerate(ls))
  over=boom(7.9,24.8,6.1,c if col else '#fff',14,.84,f'stroke="{L}" stroke-width=".55"')+T(7.9,24.9,3.7,'60',L,'dela',-10)+T(8.1,27.6,2.15,'ХИТОВ',L,'Oswald',-10,'font-weight="700"')
  over+=f'<circle cx="58.3" cy="47.6" r="5.7" fill="{p}" stroke="{L}" stroke-width=".55"/>'+''.join(T(58.3,46.9+i*2.8,2.3,t,'#fff','Oswald',10,'font-weight="700"') for i,t in enumerate(('УГАДАЙ','ГОД!')))
  over+=heart(58.8,24.4,3.2,p if col else '#fff',12,f'stroke="{L}" stroke-width=".17"')+bolt(7.2,46.6,1.05,p if col else '#fff',L,-10)
  over+=barcode(4,60.3,11.4,4.1)+T(40.5,64.1,3.9,'РУССКИЕ ПОП-ХИТЫ','#ffe23d' if col else '#fff','Oswald',0,'font-weight="700"',ls=.35)
  return card(sv,body+SV(over),y,L)
def sheet6(cards,front_,col,n,tot):
  cells=bg=m=''
  for i,s in enumerate(cards):
    r,c=divmod(i,3); c=c if front_ else 2-c   # оборот зеркально: переворот по длинному краю
    pos=f'left:{GX+c*CARD}mm;top:{GY+r*CARD}mm'
    if col: bg+=f'<div style="position:absolute;left:{GX+c*CARD-BL}mm;top:{GY+r*CARD-BL}mm;width:{CARD+2*BL}mm;height:{CARD+2*BL}mm;background:{"#ffe23d" if front_ else PAL[s["card"]%5][0]}"></div>'
    cells+=f'<div style="position:absolute;{pos}">{Gfr(s,col) if front_ else Gbk(s,col)}</div>'
  for i in range(4):
    x=GX+i*CARD
    for t in (GY-BL-5,GY+4*CARD+BL+1): m+=f'<i style="left:{x-.1}mm;top:{t}mm;width:.2mm;height:4mm"></i>'
  for i in range(5):
    y=GY+i*CARD
    for l in (.5,207): m+=f'<i style="top:{y-.1}mm;left:{l}mm;height:.2mm;width:2.5mm"></i>'
  return f'<section class="{"neon" if col else "bw"}">{bg}{cells}{m}<div class="lb">HITSTAR RUS · Русская попса · {"цветные" if col else "чёрно-белые"} · лист {n} из {tot} · {"Лицо" if front_ else "Оборот"}</div></section>'
async def main6():
  P=[S6[i:i+12] for i in range(0,len(S6),12)]
  html=''.join(sheet6(c,f,col,i+1,len(P)) for col in (0,1) for i,c in enumerate(P) for f in (True,False))
  css=DG+FCSS+RD+CSS+'@page{size:210mm 297mm;margin:0}section{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always;background:#fff}section:last-child{page-break-after:auto}section>i{position:absolute;background:#555}.lb{position:absolute;left:20mm;top:5.5mm;font:400 2.6mm Oswald;color:#666;letter-spacing:.3mm}.neon .c,.neon .bd{border-radius:0}'
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=await b.new_page(viewport={'width':900,'height':1200})
    await pg.set_content(f'<!doctype html><html lang="ru"><meta charset="utf-8"><title>Hitstar RUS — Русская попса</title><style>{css}</style><body>{html}</body></html>',timeout=120000)
    await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(1500);await pg.evaluate(FIT);await pg.wait_for_timeout(500)
    print('не влезло:',sorted(set(await pg.evaluate(CHK))))
    await pg.pdf(path=ROOT+'/print/hitstar-rus-koloda-6.pdf',width='210mm',height='297mm',print_background=True,prefer_css_page_size=True);await b.close()
if __name__=='__main__': asyncio.run(main6())
