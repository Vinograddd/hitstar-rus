import re
s=open('/tmp/e2e.py').read()
i=s.index("    h=await page(390,844,'host')");j=s.index("W=subprocess.Popen")
new='''    h=await page(390,844,'host');await h.goto(BASE+'');await h.wait_for_timeout(1200)
    await h.click('[data-a=phones]');await h.wait_for_timeout(1500);await h.wait_for_timeout(1500)
    await h.click('[data-t="5"]');go='.deck .pt-key.y.pt-only'
    await h.click(go);await h.wait_for_timeout(900)
    room=await h.evaluate("JSON.parse(localStorage['hs-party']).room");G=[]
    for n in ['Маша','Олег','Лена','Костя','Аня']:
      g=await page(390,844,n);await g.goto(BASE+'igra/?'+room);await g.wait_for_timeout(300);await g.fill('#nm',n);await g.click('.pt-key.y');G.append(g)
    await h.click('[data-me]');await h.fill('.pt-dlg input','Игорь');await h.click('.pt-dlg [data-a=yes]');await h.wait_for_timeout(700)
    O='/home/claude/mock/v2/w/'
    await h.screenshot(path=O+'lobby.png');await G[0].screenshot(path=O+'in.png')
    await h.click(go);await h.wait_for_timeout(1500);await h.screenshot(path=O+'song.png')
    g=G[0];st=await h.evaluate("JSON.parse(localStorage['hs-party']).g");print(st['cur'],await g.inner_text('.pt-lcd .y'))
    bx=await g.locator('.pt-wheel').bounding_box();print(bx);cy=bx['y']+bx['height']*.45;x0=bx['x']+bx['width']*.86
    await g.mouse.move(x0,cy);await g.mouse.down();k=0
    for a in range(0,40):
      x=x0-(bx['width']*.72)*a/39;await g.mouse.move(x,cy);await g.wait_for_timeout(60);await g.screenshot(path=O+f'a{a:02d}.png')
    print(await g.inner_text('.pt-lcd .y'));await g.wait_for_timeout(150);await g.mouse.up();await g.wait_for_timeout(700);await g.screenshot(path=O+'end.png');print(await g.inner_text('.pt-lcd .y'),await g.locator('.go').bounding_box())
    await g.click('.go');await g.wait_for_timeout(400);await g.screenshot(path=O+'lock.png')
    print(errs);await b.close()
'''
open('/tmp/wheel_run.py','w').write(s[:i]+new+s[j:])
