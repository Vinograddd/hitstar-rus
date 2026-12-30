import sys;sys.path.insert(0,'/home/claude/hitstar-rus/_work/deck9')
from standup import *
import os
OUT='/tmp/cj';os.makedirs(OUT,exist_ok=True)
def room(i,c,H,seed): # стена, сцена и свет под размер этикетки 1016×H
  return f'<g transform="scale(1.54)">{wall(i,c,seed)}</g>'
def floor(i,y,H): return f'<defs>{gr("sg"+i,[(0,"#b46c32"),(1,"#4a270e")])}</defs><rect y="{y-10}" width="1016" height="12" fill="#160c08"/><rect y="{y}" width="1016" height="{H-y}" fill="url(#sg{i})"/>'+''.join(f'<path d="M{508+(x-508)*.8:.0f} {y}L{x} {H}" stroke="#2a1306" stroke-width="3" opacity=".6"/>' for x in range(-100,1160,62))+f'<path d="M0 {y}H1016" stroke="#f0b878" stroke-width="3"/>'
def chalk(x,y,t,sz,r): return f'<text x="{x}" y="{y}" transform="rotate({r} {x} {y})" text-anchor="middle" font-family="hand2" font-size="{sz}" fill="#fff6e2" opacity=".85">{t}</text>'
def front9():
  i='cf';H=448
  s=room(i,'#9c4a34',H,5)+floor(i,392,H)+f'<path d="M880 -20H960L1040 400H760z" fill="#fff4cf" opacity=".2"/>'
  s+=sign('ХОХМА',424,12,712,140,86,'#c8272d',i,112,12,(23,2))
  s+=chalk(74,236,'ха!',58,-14)+chalk(66,318,'ха-ха',50,8)
  return s+star9(938,318,.93,i,None),H
def back9(e):
  c,l=E9[e];i=f'cb{e}';H=496
  s=room(i,c,H,7+e)+floor(i,452,H)+'<path d="M850 -20H930L1060 470H740z" fill="#fff4cf" opacity=".18"/>'
  sg=sign('',392,14,700,206,10,l,i,0,0,(22,5));s+=sg
  return s+board(34,258,744,204,i)+star9(898,342,.95,i,e),H
async def art():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=await b.new_page(viewport={'width':1016,'height':496})
    for n,(s,H) in [('front',front9())]+[(f'back{e}',back9(e)) for e in range(7)]:
      await pg.set_content(f'<meta charset=utf-8><style>{FN+JF}body{{margin:0}}</style><svg width="1016" height="{H}" viewBox="0 0 1016 {H}">{s}</svg>');await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(300)
      await pg.screenshot(path=f'{OUT}/{n}.png',clip=dict(x=0,y=0,width=1016,height=H))
    await b.close()
BODY={'red':('#c3303a','#7d1019','#a8222c','#640b13'),'black':('#3b3f47','#17191d','#2f333a','#101215'),'gold':('#f2b53a','#b87412','#dd9a22','#99600c')}
def css(body):
  a,b,c,d=BODY[body];U=lambda f:'url(data:image/png;base64,'+base64.b64encode(open(f'{OUT}/{f}.png','rb').read()).decode()+')'
  L=[mix(E9[e][1],'#000000',.62) for e in range(7)]
  return f'''.deck.joke .side{{background:repeating-linear-gradient(0deg,rgba(255,255,255,.04) 0 1px,transparent 1px 4px),linear-gradient({a},{b})!important}}.deck.joke .trap{{background:linear-gradient({c},{d})!important}}
.deck.joke .front .band{{display:none!important}}.deck.joke .front .label{{background:{U('front')} center/100% 100%!important;clip-path:none}}
.deck.joke .year{{left:0;right:auto;width:196px;top:3px;height:52px;transform:none;font-family:yDela;font-size:37px;line-height:52px;letter-spacing:1px;color:#fff2cf;text-shadow:-1.5px -1.5px 0 var(--dk),1.5px -1.5px 0 var(--dk),-1.5px 1.5px 0 var(--dk),1.5px 1.5px 0 var(--dk),0 -2px 0 var(--dk),0 2px 0 var(--dk),-2px 0 0 var(--dk),2px 0 0 var(--dk),2px 4px 0 var(--dk)}}
.deck.joke .who,.deck.joke .who.long{{left:11px;right:auto;width:181px;top:66px;height:48px;gap:0;justify-content:center;color:#17191c}}.deck.joke .who .ar{{color:#a8161d;font-size:15px;letter-spacing:.3px;line-height:1.05}}.deck.joke .who .ti{{font-size:20px;line-height:1.03;font-weight:700}}.deck.joke .who.long .ar{{font-size:13px;letter-spacing:.2px}}.deck.joke .who.long .ti{{font-size:16px;line-height:1}}
'''+''.join(f'.deck.joke.e{e} .back .label{{background:{U(f"back{e}")} center/100% 100%!important}}.deck.joke.e{e}{{--dk:{L[e]}}}' for e in range(7))
async def shots():
  W=subprocess.Popen(['python3','-m','http.server','8099','-d',ROOT],stdout=-3,stderr=-3);await asyncio.sleep(1)
  X=[next(s for s in S9 if s['title'].startswith(t)) for t in('Всё хорошо','Я одессит','Канатчикова','Тридцать','Я на тебе','Dancing','Skibidi')]
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    async def pg(q,body):
      c=await b.new_context(viewport={'width':430,'height':932},device_scale_factor=2.4);await c.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url or r.request.url.startswith('data:') else r.abort());g=await c.new_page();await g.goto('http://localhost:8099/'+q);await g.wait_for_timeout(1300);await g.add_style_tag(content=css(body));return g
    for body in BODY:
      g=await pg('?nointro=1',body);await g.evaluate("()=>{const d=document.getElementById('deck');d.classList.remove('kino','tv','neon','rock','pop','bazar','post');d.classList.add('joke','e0');document.querySelector('.bay-glass').style.display='none';const m=document.getElementById('msg');if(m)m.style.display='none'}");await g.wait_for_timeout(500);await g.locator('#cassette .front').screenshot(path=f'{OUT}/k_{body}.png')
    for e,s in enumerate(X):
      g=await pg('?c='+s['code'],'red');await g.evaluate("e=>{document.getElementById('deck').classList.add('e'+e);HSPlayer.reveal(true);document.querySelector('.bay-glass').style.display='none'}",e);await g.wait_for_timeout(1400);await g.locator('#cassette .back').screenshot(path=f'{OUT}/b{e}.png')
    await b.close()
  W.terminate()
if __name__=='__main__':
  asyncio.run(art());asyncio.run(shots())
  from PIL import Image,ImageDraw,ImageFont
  O=lambda f:Image.open(f'{OUT}/{f}.png').convert('RGB');k=O('k_red');w,h=k.size;m=26
  im=Image.new('RGB',(w*3+m*4,h*4+m*5+130),'#ebe7df');d=ImageDraw.Draw(im);F=ImageFont.truetype(subprocess.check_output(['fc-match','-f','%{file}','Oswald']).decode(),40)
  y=m;d.text((m,y-6),'Лицо: корпус 1 красный, 2 чёрный, 3 золотой',font=F,fill='#2a2622');y+=62
  for j,n in enumerate(BODY): im.paste(O('k_'+n),(m+j*(w+m),y))
  y+=h+m;d.text((m,y-6),'Оборот с ответом: у каждой эпохи свой костюм и цвет вывески',font=F,fill='#2a2622');y+=62
  c4=(w*3+m*2-m*3)//4;h4=h*c4//w
  P=[0,1,2,3];Q=[4,5,6]
  for j,e in enumerate(P): im.paste(O(f'b{e}').resize((c4,h4),Image.LANCZOS),(m+j*(c4+m),y))
  y+=h4+m
  for j,e in enumerate(Q): im.paste(O(f'b{e}'),(m+j*(w+m),y))
  im=im.crop((0,0,im.width,y+h+m));im.save('/home/claude/out/hohma-kassety.png');print(im.size)
