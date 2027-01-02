# PDF колоды 2 «Кино и ТВ»: карты 66 мм. Лицо у всех — «Хлопушка», оборот песен из кино — «Хлопушка», телезаставок — «Старый телевизор» (cardstele.py). Сначала чёрно-белые листы, потом цветные.
# Запуск: python3 _tools/cardskino.py  →  print/hitstar-rus-koloda-2.pdf   (шрифт Rubik Dirt, OFL, лежит в _tools/fonts)
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cardsrock import *
S2=sorted(json.load(open(ROOT+'/data/songs-2.json'))['songs'],key=lambda s:s['card'])
def tx(t,top,h,z,c,w=600,x='',pad=5,cls='tx'): return f'<div class="a {cls}" style="top:{top}mm;height:{h}mm;padding:0 {pad}mm;display:flex;align-items:center;justify-content:center;text-align:center;font-weight:{w};font-size:{z}mm;line-height:1.08;color:{c};{x}"><span style="text-wrap:balance">{t}</span></div>'
def yr2(y,top,h,f,c,font,x='',w=50): return f'<div class="a y2" data-w="{w}" data-f="{f}" style="top:{top}mm;height:{h}mm;display:flex;align-items:center;justify-content:center;line-height:1;color:{c};font-family:{font};{x}"><span style="white-space:nowrap;display:inline-block">{y}</span></div>'
Az=lambda A,k=1:fs(A,[(13,5.8),(16,4.9),(20,4.35),(27,3.95),(99,3.6)])*k
Tz=lambda T,k=1:fs(T,[(18,4.9),(24,4.4),(38,3.9),(99,3.3)])*k
Fz=lambda F,k=1:fs(F,[(12,4.7),(17,4.2),(31,3.6),(99,3.3)])*k
def nn(s,b,c,x=''): return f'<div class="nn" style="background:{b};color:{c};{x}">№ {s["card"]}</div>'
def film(s,small='.72em'): return f'<span style="font-size:{small};font-weight:500;line-height:0;letter-spacing:.1mm">{s["film_kind"]}</span> «{s["film"]}»'
def ttl(c,top,f='Oswald',z=6.6,x=''): return f'<div class="a" style="top:{top}mm;height:9.6mm;display:flex;align-items:center;justify-content:center;color:{c};font:700 {z}mm {f};letter-spacing:.9mm;{x}">КИНО И ТВ</div>'
def clap(y,h,c1,c2,skew,bd,cid):
  o=f'<clipPath id="{cid}"><rect x="-3" y="{y}" width="72" height="{h}"/></clipPath><g clip-path="url(#{cid})"><rect x="-3" y="{y}" width="72" height="{h}" fill="{c1}"/>'
  for i in range(-1,8):
    a=i*11-2;o+=f'<path d="M{a} {y}h5.5l{skew} {h}h-5.5z" fill="{c2}"/>'
  return o+f'</g><path d="M-3 {y+h}H69" stroke="{bd}" stroke-width=".5"/>'
def slate(col):
  bg='#1d2127' if col else '#fff';o=f'<rect x="-3" y="-3" width="72" height="72" fill="{bg}"/>'
  a,b=('#ffc21f','#1d2127') if col else ('#fff',K)
  return o+clap(-3,7.6,a,b,5,K,'cla')+clap(5.2,4.6,a,b,-4,K,'clb')
def b3(s,col):
  l='#6b7480' if col else K;w='#f3f1ea' if col else K
  sv=slate(col)+f'<path d="M4 20.6H62M4 42.4H62M4 53.8H62" stroke="{l}" stroke-width=".4"/>'
  lab=lambda t,top:f'<div style="position:absolute;left:4mm;top:{top}mm;font:500 2.15mm Oswald;letter-spacing:.25mm;color:{"#ffc21f" if col else K}">{t}</div>'
  return card(sv,lab('ИСПОЛНИТЕЛЬ',10.5)+lab('ГОД',21)+lab('ПЕСНЯ',42.8)+lab('ФИЛЬМ',54.2)+tx(s['artist'],12.2,8.2,Az(s['artist'],.92),w,700,'text-transform:uppercase;letter-spacing:.1mm;white-space:nowrap',4)+yr2(s['year'],21.6,20.4,21.5,'#ffc21f' if col else K,'rubik-dirt','-webkit-text-stroke:.3mm currentColor;',52)+tx('«'+s['title'].replace(' (','<br>(')+'»',44.2,9.4,Tz(s['title'],.92),w,600,'',4)+tx(film(s),55.4,8.6,Fz(s['film'],.94),w,700,'',7)+nn(s,'transparent','#8b94a0' if col else K,'right:3mm;top:10mm;bottom:auto;font-size:2.4mm;padding:.4mm 0;'),'#1d2127' if col else '#fff','#1d2127' if col else K)
def f3(s,col):
  return card(slate(col),hd('#fff' if col else K,'11.4mm').replace('font-size','font-size')+f'<div class="q" style="left:14.5mm;top:18mm;width:37mm;height:37mm;background:#fff;border-radius:1.4mm;padding:1.75mm">{qr(s["code"],33.5)}</div>'+ttl('#ffc21f' if col else K,56,'rubik-dirt',7,'-webkit-text-stroke:.12mm currentColor;'),'#1d2127' if col else '#fff','#1d2127' if col else K)
NNC='.nn{'+FCSS.split('.nn{')[1].split('}')[0]+'}'
# год — по ширине, остальные строки — уменьшаем, пока не поместятся в своё поле
FIT2="""()=>{const m=[];document.querySelectorAll('.y2 span').forEach(e=>{const p=e.parentNode,k=e.closest('.c').getBoundingClientRect().width/66;let f=+p.dataset.f;e.style.fontSize=f+'mm';const w=e.getBoundingClientRect().width/k;if(w>+p.dataset.w)e.style.fontSize=f*p.dataset.w/w+'mm'});document.querySelectorAll('.tx').forEach(e=>{const k=e.closest('.c').getBoundingClientRect().width/66,s=e.firstElementChild;let f=parseFloat(e.style.fontSize);for(let i=0;i<30;i++){const a=s.getBoundingClientRect(),b=e.getBoundingClientRect();if(a.height<=b.height+.05*k&&a.width<=b.width-2*parseFloat(getComputedStyle(e).paddingLeft)+.5)break;f-=.08;e.style.fontSize=f+'mm'}m.push([+f.toFixed(2),s.textContent])});return m.sort((x,y)=>x[0]-y[0]).slice(0,8)}"""
CHK2="""()=>{const o=[];document.querySelectorAll('.tx').forEach(e=>{const a=e.firstElementChild.getBoundingClientRect(),b=e.getBoundingClientRect(),k=e.closest('.c').getBoundingClientRect().width/66;if(a.height>b.height+.3*k||a.width>b.width)o.push(e.textContent)});return o}"""
def sheet2(cards,front_,col,n,tot):
  from cardstele import b1
  cells=bg=m=''
  for i,s in enumerate(cards):
    r,c=divmod(i,3); c=c if front_ else 2-c   # оборот зеркально: переворот по длинному краю
    pos=f'left:{GX+c*CARD}mm;top:{GY+r*CARD}mm'
    if col: bg+=f'<div style="position:absolute;left:{GX+c*CARD-BL}mm;top:{GY+r*CARD-BL}mm;width:{CARD+2*BL}mm;height:{CARD+2*BL}mm;background:{"#1d2127" if front_ or s.get("film") else "linear-gradient(#f2c14b 81.5%,#d9782e 81.5%)"}"></div>'
    cells+=f'<div style="position:absolute;{pos}">{f3(s,col) if front_ else b3(s,col) if s.get("film") else b1(s,col)}</div>'
  for i in range(4):
    x=GX+i*CARD
    for t in (GY-BL-5,GY+4*CARD+BL+1): m+=f'<i style="left:{x-.1}mm;top:{t}mm;width:.2mm;height:4mm"></i>'
  for i in range(5):
    y=GY+i*CARD
    for l in (.5,207): m+=f'<i style="top:{y-.1}mm;left:{l}mm;height:.2mm;width:2.5mm"></i>'
  return f'<section class="{"neon" if col else "bw"}">{bg}{cells}{m}<div class="lb">HITSTAR RUS · Кино и ТВ · {"цветные" if col else "чёрно-белые"} · лист {n} из {tot} · {"Лицо" if front_ else "Оборот"}</div></section>'
async def main2():
  P=[S2[i:i+12] for i in range(0,len(S2),12)]
  html=''.join(sheet2(c,f,col,i+1,len(P)) for col in (0,1) for i,c in enumerate(P) for f in (True,False))
  css=FCSS+RD+CSS+'.tx[style*=nowrap] span{white-space:nowrap!important}@page{size:210mm 297mm;margin:0}section{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always;background:#fff}section:last-child{page-break-after:auto}section>i{position:absolute;background:#555}.lb{position:absolute;left:20mm;top:5.5mm;font:400 2.6mm Oswald;color:#666;letter-spacing:.3mm}.neon .c,.neon .bd{border-radius:0}'
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=await b.new_page(viewport={'width':900,'height':1200})
    await pg.set_content(f'<!doctype html><html lang="ru"><meta charset="utf-8"><title>Hitstar RUS — Кино и ТВ</title><style>{css}</style><body>{html}</body></html>',timeout=120000)
    await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(1500);print('самые мелкие:',await pg.evaluate(FIT2));await pg.wait_for_timeout(500)
    print('не влезло:',sorted(set(await pg.evaluate(CHK2))))
    await pg.pdf(path=ROOT+'/print/hitstar-rus-koloda-2.pdf',width='210mm',height='297mm',print_background=True,prefer_css_page_size=True);await b.close()
if __name__=='__main__': asyncio.run(main2())
