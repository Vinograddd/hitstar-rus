import json,re,time,urllib.request,urllib.parse,concurrent.futures as cf,threading
UA={'User-Agent':'Mozilla/5.0 (hitstar-rus link check)'}
def get(u,n=3):
  err=''
  for a in range(n):
    try: return json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=25).read())
    except Exception as e:
      err=str(e);time.sleep(4*(a+1))
  return {'err':err}
def clean(t): return re.sub(r'\s*[\(\[].*?[\)\]]','',t).strip()
L=threading.Lock();last=[0]
def itunes(a,t,c):
  with L:
    w=last[0]+3.1-time.time()
    if w>0: time.sleep(w)
    last[0]=time.time()
  d=get('https://itunes.apple.com/search?'+urllib.parse.urlencode(dict(term=a+' '+t,entity='song',limit=12,country=c)),2)
  return [(x.get('artistName'),x.get('trackName'),round(x.get('trackTimeMillis',0)/1000),(x.get('collectionName') or '')[:40]) for x in d.get('results',[])]
def one(j):
  f,s=j;a=re.sub(r'\s+(feat\.?|ft\.?|и|&)\s+.*','',s['artist']);t=clean(s['title']);R={}
  for q in dict.fromkeys([f"{s['artist']} {t}",f"{a} {t}"+(' клип' if f=='songs-6' else ' official video')]):
    d=get('https://rutube.ru/api/search/video/?'+urllib.parse.urlencode(dict(query=q,page=1)))
    if 'err' in d: print('ОШ',s['code'],d['err'])
    for x in (d.get('results') or [])[:20]: R[x['id']]=(x['id'],x['title'][:110],(x.get('author') or {}).get('name','')[:40],x.get('duration'),x.get('hits'),(x.get('publication_ts') or '')[:10])
  it=itunes(a,t,'RU' if f=='songs-6' else 'US') or itunes(a,t,'DE')
  print('@@'+json.dumps(dict(f=f,c=s['code'],rt=list(R.values()),it=it),ensure_ascii=False,separators=(',',':')))
J=[(f,s) for f in('songs-6','songs-10') for s in json.load(open(f'data/{f}.json'))['songs'] if not any(x['type']=='rutube' and not x.get('last') for x in s['sources'])]
print('песен',len(J))
with cf.ThreadPoolExecutor(6) as p: list(p.map(one,J))
