import asyncio,subprocess,time
from playwright.async_api import async_playwright
srv=subprocess.Popen(['python3','-m','http.server','8799'],cwd='/home/claude/hitstar-rus',stdout=-3,stderr=-3);time.sleep(1)
SET='''(mode)=>{const ov=document.querySelector('.modeov');if(ov)ov.remove();const d=document.getElementById('deck');document.getElementById('msg').style.display='none';
 const S=(t,tm)=>{document.getElementById('status').textContent=t;document.getElementById('time').textContent=tm;document.querySelector('.lcd').classList.remove('call','ad');document.getElementById('play').classList.remove('callme')};document.querySelectorAll('iframe,video').forEach(e=>e.style.visibility='hidden');S('Стоп','0:00');
 if(mode!=='idle'){S('Пуск','0:12');d.classList.add('playing','moving');}
 if(mode==='reveal'){d.classList.add('revealed');document.getElementById('reveal').classList.add('down');}
 if(mode==='menu'){d.classList.remove('playing','moving');document.getElementById('pdfKey').click();}
 return document.querySelector('.modeov')?1:0}'''
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for mode in ['idle','play','reveal','menu']:
      g=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
      await g.goto('http://localhost:8799/?c=79252783&nointro=1');await g.wait_for_timeout(1800)
      print(mode,await g.evaluate('('+SET+')(%r)'%mode));await g.wait_for_timeout(900);await g.screenshot(path=f'p_{mode}.png')
    await b.close()
asyncio.run(m());srv.kill()
