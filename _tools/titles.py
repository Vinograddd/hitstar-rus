import json,glob,urllib.request,urllib.parse
from concurrent.futures import ThreadPoolExecutor
def g(u):
    for _ in range(3):
        try: return json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (hitstar-rus link check)'}),timeout=20).read())
        except Exception as e: err=str(e)
    return {'err':err}
def one(a):
    f,s,x=a
    if x['type']=='rutube':
        v=g('https://rutube.ru/api/video/%s/'%x['id']);p=g('https://rutube.ru/api/play/options/%s/?no_404=true&referer=https%%3A%%2F%%2Fvinograddd.github.io%%2F'%x['id'])
        r='%s | %s | %s | %s | %s'%(v.get('title',v.get('err')),v.get('duration'),(v.get('author') or {}).get('name'),'OK' if p.get('video_balancer') else 'NOSTREAM',' '.join((v.get('description') or '').split())[:110])
    else:
        v=g('https://www.youtube.com/oembed?format=json&url='+urllib.parse.quote('https://www.youtube.com/watch?v='+x['id']));r='%s | %s'%(v.get('title',v.get('err')),v.get('author_name'))
    return 'ROW %s | %s | %s — %s | %s | %s | %s'%(f,s['card'],s['artist'],s['title'],x['type'],x['id'],r)
J=[(f[5:-5],s,x) for f in sorted(glob.glob('data/songs*.json')) for s in json.load(open(f))['songs'] for x in s['sources'] if x['type'] in('rutube','youtube')]
with ThreadPoolExecutor(5) as e:
    for r in e.map(one,J): print(r)
