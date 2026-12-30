import sys;sys.path.insert(0,'/home/claude/hitstar-rus/_work/deck10')
from world import *
S=[l.rstrip('\n').split('|') for l in open('/home/claude/hitstar-rus/_work/deck10/final.txt')]
pick=lambda t:next((int(y),a,b) for y,a,b in S if b.startswith(t))
X=[pick(t) for t in('Charleston','Bei Mir','La vie','Volare','Yesterday','Hotel Cal','Lambada','Wind of','Hips','Gangnam','APT')]
async def cards():
  h=''.join(card(c,f'z{k}') for k,c in enumerate([front1('a')]+[back(*x,f'c{k}') for k,x in enumerate(X)]))
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=await b.new_page(viewport={'width':2030,'height':1530})
    await pg.set_content(f'<meta charset=utf-8><style>{FF}body{{margin:0;background:#2b2f36;padding:30px;display:grid;grid-template-columns:repeat(4,470px);gap:28px}}</style>{h}');await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(800);await pg.screenshot(path='/home/claude/out/mirovye-karty.png',full_page=True);await b.close()
if __name__=='__main__': asyncio.run(cards())
