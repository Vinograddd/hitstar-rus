import re
src=open('/home/claude/hitstar-rus/_work/deck10/cas.py').read()
from premium import *
import shot2
from shot2 import X,S
from PIL import Image,ImageDraw,ImageFont as IF
for a in S: ptitle(a[2],330,564,560,112)
OUT='/tmp/cp';os.makedirs(OUT,exist_ok=True)
YF=''.join(f'@font-face{{font-family:play;font-weight:900;src:url(data:font/woff2;base64,{base64.b64encode(open(f"{ROOT}/_tools/fonts/playfair-{u}.woff2","rb").read()).decode()}) format("woff2");unicode-range:{r}}}' for u,r in(('cyrillic',CY),('latin',LA)))
async def run():
  h=''.join(card(c,f'z{k}') for k,c in enumerate([pfront('a')]+[pback(*x,f'c{k}') for k,x in enumerate(X)]))
  W=subprocess.Popen(['python3','-m','http.server','8099','-d',ROOT],stdout=-3,stderr=-3);await asyncio.sleep(1);code=json.load(open(ROOT+'/data/songs-9.json'))['songs'][10]['code']
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=await b.new_page(viewport={'width':2030,'height':1530})
    await pg.set_content(f'<meta charset=utf-8><style>{FF}body{{margin:0;background:#d9d4ca;padding:30px;display:grid;grid-template-columns:repeat(4,470px);gap:28px}}</style>{h}');await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(1200);await pg.screenshot(path='/home/claude/out/mirovye-karty.png',full_page=True)
    if len(sys.argv)<2:
      for n,(s,H) in [('front',plabel())]+[(f'b{e}',plabel(e)) for e in range(11)]:
        await pg.set_content(f'<meta charset=utf-8><style>{FF}body{{margin:0}}</style><svg width="1016" height="{H}" viewBox="0 0 1016 {H}">{s}</svg>');await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(250);await pg.screenshot(path=f'{OUT}/{n}.png',clip=dict(x=0,y=0,width=1016,height=H))
      BODY={'black':('#2c2e35','#0c0d11','#1d1f25','#07080a'),'champ':('#efdcae','#a98444','#d8bd82','#8d6a30'),'navy':('#1f3566','#080f24','#162850','#050a18')}
      U=lambda f:'url(data:image/png;base64,'+base64.b64encode(open(f'{OUT}/{f}.png','rb').read()).decode()+')'
      def css(body):
        a,B,c,d=BODY[body];return YF+f'''.deck.world .side{{background:linear-gradient(115deg,transparent 30%,rgba(255,255,255,.13) 42%,transparent 55%),linear-gradient({a},{B})!important;box-shadow:inset 0 0 0 1.5px #d9a84a,inset 0 0 0 3px rgba(0,0,0,.35)}}.deck.world .trap{{background:linear-gradient({c},{d})!important}}
.deck.world .screw{{background:linear-gradient(45deg,rgba(0,0,0,0) 42%,#4a3108 42% 58%,rgba(0,0,0,0) 58%),radial-gradient(circle at 35% 35%,#ffeeb8,#a8751f)!important}}.deck.world .window{{box-shadow:inset 0 2px 6px rgba(0,0,0,.9),0 0 0 2px #e6c06c,0 0 0 3.5px #3a2608!important}}
.deck.world .front .stripe,.deck.world .front .label>div[style],.deck.world .front .band,.deck.world .back .stripe,.deck.world .back .label>div[style]{{display:none!important}}.deck.world .front .label{{background:{U('front')} center/100% 100%!important;clip-path:none}}
.deck.world .year{{left:8px;right:auto;width:190px;top:4px;height:56px;transform:none;font-family:play;font-weight:900;font-size:55px;line-height:56px;letter-spacing:.5px;font-feature-settings:'lnum';background:linear-gradient(100deg,#fff1c2,#d9a84a 18%,#fff6d6 34%,#c08a33 50%,#f9e2a0 64%,#b27b29 80%,#fbe9b4);-webkit-background-clip:text;color:transparent;text-shadow:none;filter:drop-shadow(0 1.5px 0 rgba(20,10,0,.75)) drop-shadow(0 2px 3px rgba(0,0,0,.5))}}
.deck.world .who,.deck.world .who.long{{left:13px;right:auto;width:180px;top:66px;height:46px;gap:2px;justify-content:center;color:{IV}}}.deck.world .who .ar{{color:#f1cf7c;font-size:14px;letter-spacing:1px;line-height:1}}.deck.world .who .ti{{font-family:play;font-size:18px;line-height:1;font-weight:900}}.deck.world .who.long .ar{{font-size:12px}}.deck.world .who.long .ti{{font-size:15.5px}}
'''+''.join(f'.deck.world.e{e} .back .label{{background:{U(f"b{e}")} center/100% 100%!important}}' for e in range(11))
      RM="d.classList.remove('kino','tv','neon','rock','pop','bazar','post','joke')"
      async def page(q,body):
        c=await b.new_context(viewport={'width':430,'height':932},device_scale_factor=2.4);await c.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url or r.request.url.startswith('data:') else r.abort());g=await c.new_page();await g.goto('http://localhost:8099/'+q);await g.wait_for_timeout(1300);await g.add_style_tag(content=css(body));return g
      for body in BODY:
        q=await page('?nointro=1',body);await q.evaluate("()=>{const d=document.getElementById('deck');"+RM+";d.classList.add('world','e0');document.querySelector('.bay-glass').style.display='none';const m=document.getElementById('msg');if(m)m.style.display='none'}");await q.wait_for_timeout(600);await q.locator('#cassette .front').screenshot(path=f'{OUT}/k_{body}.png')
      q=await page('?c='+code,'black');await q.evaluate("()=>{const d=document.getElementById('deck');"+RM+";d.classList.add('world');HSPlayer.reveal(true);document.querySelector('.bay-glass').style.display='none'}");await q.wait_for_timeout(1500)
      for e,(y,a,t) in enumerate(X):
        await q.evaluate("([e,y,a,t])=>{const d=document.getElementById('deck');d.className=d.className.replace(/ e\\d+/g,'')+' e'+e;d.querySelector('.back .year').textContent=y;const w=d.querySelector('.back .who');w.classList.toggle('long',(a+t).length>30);w.querySelector('.ar').textContent=a;w.querySelector('.ti').textContent='«'+t+'»'}",[e,str(y),a,t]);await q.wait_for_timeout(250);await q.locator('#cassette .back').screenshot(path=f'{OUT}/r{e}.png')
      O=lambda f:Image.open(f'{OUT}/{f}.png').convert('RGB');k=O('k_black');w,hh=k.size;m=26;F=IF.truetype(subprocess.check_output(['fc-match','-f','%{file}','Oswald']).decode(),40);wt=w*3+m*4;c4=(w*3+m*2-m*3)//4;h4=hh*c4//w
      im=Image.new('RGB',(wt,hh+3*h4+m*6+140),'#ebe7df');d=ImageDraw.Draw(im);y=m;d.text((m,y-6),'Лицо: корпус 1 чёрный лак, 2 шампань, 3 тёмно-синий',font=F,fill='#2a2622');y+=62
      for j,n in enumerate(BODY): im.paste(O('k_'+n),(m+j*(w+m),y))
      y+=hh+m;d.text((m,y-6),'Оборот с ответом: у каждого десятилетия свой город и тон',font=F,fill='#2a2622');y+=62
      for e in range(11): im.paste(O(f'r{e}').resize((c4,h4),Image.LANCZOS),(m+(e%4)*(c4+m),y+(e//4)*(h4+m)))
      im.save('/home/claude/out/mirovye-kassety.png')
    await b.close()
  W.terminate()
asyncio.run(run())
