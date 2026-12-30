from shot2 import *
from PIL import Image,ImageDraw,ImageFont
OUT='/tmp/cw';os.makedirs(OUT,exist_ok=True)
async def art():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=await b.new_page(viewport={'width':1016,'height':496})
    for n,(s,H) in [('front',label())]+[(f'b{e}',label(e)) for e in range(11)]:
      await pg.set_content(f'<meta charset=utf-8><style>{FF}body{{margin:0}}</style><svg width="1016" height="{H}" viewBox="0 0 1016 {H}">{s}</svg>');await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(250)
      await pg.screenshot(path=f'{OUT}/{n}.png',clip=dict(x=0,y=0,width=1016,height=H))
    await b.close()
BODY={'mustard':('#f3bd47','#c98518','#e0a22a','#a96a10'),'cream':('#f6ead0','#d3bf97','#e6d6b2','#bda57a'),'brown':('#a4683a','#5d3216','#87502a','#48240e')}
def css(body):
  a,b,c,d=BODY[body];U=lambda f:'url(data:image/png;base64,'+base64.b64encode(open(f'{OUT}/{f}.png','rb').read()).decode()+')'
  return f'''.deck.world .side{{background:repeating-linear-gradient(0deg,rgba(255,255,255,.05) 0 1px,transparent 1px 4px),linear-gradient({a},{b})!important}}.deck.world .trap{{background:linear-gradient({c},{d})!important}}
.deck.world .front .stripe,.deck.world .front .label>div[style],.deck.world .front .band,.deck.world .back .stripe,.deck.world .back .label>div[style]{{display:none!important}}.deck.world .front .label{{background:{U('front')} center/100% 100%!important;clip-path:none}}
.deck.world .year{{left:0;right:auto;width:200px;top:5px;height:54px;background:none;transform:none;font-family:yDela;font-size:44px;line-height:54px;letter-spacing:1px;color:var(--pp);text-shadow:-1px -1px 0 var(--dk),1px -1px 0 var(--dk),-1px 1px 0 var(--dk),1px 1px 0 var(--dk),1px 2px 0 var(--dk),2px 3px 0 var(--dk)}}
.deck.world .who,.deck.world .who.long{{left:11px;right:auto;width:181px;top:66px;height:48px;gap:1px;justify-content:center;color:var(--dk)}}.deck.world .who .ar{{color:var(--ac);font-size:15px;letter-spacing:.3px;line-height:1}}.deck.world .who .ti{{font-size:18px;line-height:1;font-weight:700}}.deck.world .who.long .ar{{font-size:13px}}.deck.world .who.long .ti{{font-size:16px}}
'''+''.join(f'.deck.world.e{e} .back .label{{background:{U(f"b{e}")} center/100% 100%!important}}.deck.world.e{e}{{--dk:{CI[e][2]};--pp:{CI[e][3]};--ac:{CI[e][4]}}}' for e in range(11))
async def shots():
  W=subprocess.Popen(['python3','-m','http.server','8099','-d',ROOT],stdout=-3,stderr=-3);await asyncio.sleep(1);code=json.load(open(ROOT+'/data/songs-9.json'))['songs'][10]['code']
  RM="d.classList.remove('kino','tv','neon','rock','pop','bazar','post','joke')"
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    async def pg(q,body,st=True):
      c=await b.new_context(viewport={'width':430,'height':932},device_scale_factor=2.4);await c.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url or r.request.url.startswith('data:') else r.abort());g=await c.new_page();await g.goto('http://localhost:8099/'+q);await g.wait_for_timeout(1300);await g.add_style_tag(content=css(body));return g
    for body in BODY:
      g=await pg('?nointro=1',body);await g.evaluate("()=>{const d=document.getElementById('deck');"+RM+";d.classList.add('world','e0');document.querySelector('.bay-glass').style.display='none';const m=document.getElementById('msg');if(m)m.style.display='none'}");await g.wait_for_timeout(500);await g.locator('#cassette .front').screenshot(path=f'{OUT}/k_{body}.png')
      if body=='mustard':
        await g.evaluate("()=>document.querySelector('.bay-glass').style.display=''");await g.screenshot(path=f'{OUT}/player.png')
    g=await pg('?c='+code,'mustard');await g.evaluate("()=>{const d=document.getElementById('deck');"+RM+";d.classList.add('world');HSPlayer.reveal(true);document.querySelector('.bay-glass').style.display='none'}");await g.wait_for_timeout(1500)
    for e,(y,a,t) in enumerate(X):
      await g.evaluate("([e,y,a,t])=>{const d=document.getElementById('deck');d.className=d.className.replace(/ e\\d+/g,'')+' e'+e;d.querySelector('.back .year').textContent=y;const w=d.querySelector('.back .who');w.classList.toggle('long',(a+t).length>30);w.querySelector('.ar').textContent=a;w.querySelector('.ti').textContent='«'+t+'»'}",[e,str(y),a,t]);await g.wait_for_timeout(250);await g.locator('#cassette .back').screenshot(path=f'{OUT}/r{e}.png')
    await b.close()
  W.terminate()
asyncio.run(cards());asyncio.run(art());asyncio.run(shots())
O=lambda f:Image.open(f'{OUT}/{f}.png').convert('RGB');k=O('k_mustard');w,h=k.size;m=26
F=ImageFont.truetype(subprocess.check_output(['fc-match','-f','%{file}','Oswald']).decode(),40);wt=w*3+m*4;c4=(w*3+m*2-m*3)//4;h4=h*c4//w
im=Image.new('RGB',(wt,h+3*h4+m*6+140),'#ebe7df');d=ImageDraw.Draw(im);y=m;d.text((m,y-6),'Лицо: корпус 1 горчичный, 2 кремовый, 3 коричневый, как чемодан',font=F,fill='#2a2622');y+=62
for j,n in enumerate(BODY): im.paste(O('k_'+n),(m+j*(w+m),y))
y+=h+m;d.text((m,y-6),'Оборот с ответом: у каждого десятилетия свой город',font=F,fill='#2a2622');y+=62
for e in range(11): im.paste(O(f'r{e}').resize((c4,h4),Image.LANCZOS),(m+(e%4)*(c4+m),y+(e//4)*(h4+m)))
im.save('/home/claude/out/mirovye-kassety.png');print(im.size)
