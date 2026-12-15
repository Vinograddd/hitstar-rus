import math, random
GR='#7d7d7d'; GL='#a9a9a9'
def rot(pts,cx,cy,a):
    c,s=math.cos(a),math.sin(a)
    return [(cx+(x-cx)*c-(y-cy)*s, cy+(x-cx)*s+(y-cy)*c) for x,y in pts]
def P(pts): return 'M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)+' Z'
def old_fence(seed,y0,y1,missing=True):
    r=random.Random(seed)
    boards=[]; x=-6
    i=0
    while x<500:
        w=r.uniform(56,74); gap=r.uniform(3,9)
        boards.append((x,w)); x+=w+gap; i+=1
    miss=r.choice([0,len(boards)-1]) if missing else -1
    polys=[]; deco=''; 
    for k,(x,w) in enumerate(boards):
        if k==miss: continue
        top=y0+r.uniform(-8,10); bot=y1+r.uniform(-6,8)
        # верх: неровный, иногда сломан
        tp=[]
        n=5
        broken=r.random()<.35
        for j in range(n+1):
            tx=x+w*j/n; ty=top+r.uniform(-3,3)
            if broken and 0<j<n: ty=top+r.uniform(8,34)*(1 if j%2 else .4)
            tp.append((tx,ty))
        bp=[(x+w*j/3, bot+r.uniform(-4,4)) for j in range(3,-1,-1)]
        pts=tp+bp
        a=math.radians(r.uniform(-3,3))
        pts=rot(pts,x+w/2,bot,a)
        polys.append(pts)
        p=P(pts)
        deco+=f'<path d="{p}" fill="#fff" stroke="{GR}" stroke-width="2.4" stroke-linejoin="round"/>'
        # волокна
        g=''
        for q in range(r.randint(3,5)):
            gx=x+r.uniform(6,w-6); yy=top+r.uniform(10,30); L=r.uniform(60,(bot-top)-20)
            d=f'M{gx:.1f} {yy:.1f} q{r.uniform(-5,5):.1f} {L/2:.0f} {r.uniform(-3,3):.1f} {L:.0f}'
            g+=f'<path d="{d}" fill="none" stroke="{GL}" stroke-width="1"/>'
        # сучок
        if r.random()<.5:
            kx=x+r.uniform(15,w-15); ky=r.uniform(top+40,bot-40)
            g+=f'<ellipse cx="{kx:.0f}" cy="{ky:.0f}" rx="5" ry="9" fill="none" stroke="{GR}" stroke-width="1.6"/><ellipse cx="{kx:.0f}" cy="{ky:.0f}" rx="9" ry="16" fill="none" stroke="{GL}" stroke-width="1"/>'
        # трещина
        if r.random()<.4:
            cx=x+r.uniform(10,w-10); cy=top+r.uniform(5,20)
            d=f'M{cx:.0f} {cy:.0f}'+''.join(f' l{r.uniform(-4,4):.1f} {r.uniform(8,16):.1f}' for _ in range(r.randint(3,6)))
            g+=f'<path d="{d}" fill="none" stroke="{GR}" stroke-width="1.4"/>'
        # гвозди с ржавыми потёками
        for ny in (top+18, bot-18):
            nx=x+w/2+r.uniform(-6,6)
            g+=f'<circle cx="{nx:.0f}" cy="{ny:.0f}" r="3.6" fill="{GR}"/><path d="M{nx:.0f} {ny+4:.0f} q1 8 -1 {r.uniform(8,18):.0f}" stroke="{GL}" stroke-width="2" fill="none"/>'
        deco+=f'<g transform="rotate({math.degrees(a):.2f} {x+w/2:.1f} {bot:.1f})">{g}</g>'
    # поперечины (видны в щелях)
    rails=f'<rect x="-10" y="{y0+28}" width="512" height="18" fill="#fff" stroke="{GR}" stroke-width="2" transform="rotate(-1.2 246 {y0+37})"/><rect x="-10" y="{y1-48}" width="512" height="18" fill="#fff" stroke="{GR}" stroke-width="2" transform="rotate(.8 246 {y1-39})"/>'
    bg=rails+deco
    # маска щелей поверх краски: всё вне досок внутри полосы — белое, и там видны поперечины
    cid=f'gp{seed}'
    holes=''.join(f'<path d="{P(p)}" fill="#000"/>' for p in polys)
    ov=(f'<mask id="{cid}" maskUnits="userSpaceOnUse" x="-20" y="0" width="540" height="492"><rect x="-20" y="{y0+36}" width="540" height="{y1-y0-50}" fill="#fff"/>{holes}</mask>'
        f'<g mask="url(#{cid})"><rect x="-20" y="{y0+36}" width="540" height="{y1-y0-50}" fill="#fff"/>{rails}</g>')
    return bg, ov
