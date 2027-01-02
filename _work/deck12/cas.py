import asyncio,subprocess,time,base64
from playwright.async_api import async_playwright
from PIL import Image
R='/home/claude/hitstar-rus'
PL={'C':('#3a3348,#241f30 50%,#100d18','#c9a24b','#1b1724','#0c0a12'),'D':('#8f6be0,#6f49c9 50%,#40258f','#c9b4ff','#54329f','#3a1f78'),'E':('#ffd65c,#ffc531 50%,#e09a14','#fff0b8','#eeb022','#d08c10')}
async def go():
  srv=subprocess.Popen(['python3','-m','http.server','8834'],cwd=R,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for n,(g1,e1,t1,t2) in PL.items():
      g=await b.new_page(viewport={'width':430,'height':932},device_scale_factor=2.4)
      await g.goto('http://localhost:8834/?nointro=1');await g.wait_for_timeout(1500)
      im=base64.b64encode(open(f'/tmp/lab{n}.png','rb').read()).decode()
      await g.add_style_tag(content=f'.deck.pixel .front .label{{background-image:url(data:image/png;base64,{im})!important}}.deck.pixel .side{{background:linear-gradient(115deg,rgba(255,255,255,0) 30%,rgba(255,255,255,.28) 42%,rgba(255,255,255,0) 55%),linear-gradient({g1})!important;box-shadow:inset 0 0 0 1.5px {e1},inset 0 0 0 3px rgba(0,0,0,.18)!important}}.deck.pixel .trap{{background:linear-gradient({t1},{t2})!important}}')
      await g.evaluate("()=>{const d=document.getElementById('deck');['tv','neon','rock','pop','bazar','post','joke','world'].forEach(c=>d.classList.remove(c));d.classList.add('pixel');document.querySelector('.bay-glass').style.display='none';document.getElementById('msg').style.display='none'}")
      await g.wait_for_timeout(300);await g.locator('#cassette .front').screenshot(path=f'/tmp/cas{n}.png',omit_background=True)
    await b.close()
  srv.kill()
asyncio.run(go())
