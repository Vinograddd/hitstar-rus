import urllib.request,urllib.parse
UA={'User-Agent':'Mozilla/5.0 (hitstar-rus link check)'}
q=urllib.parse.quote('Мираж Музыка нас связала')
for u in(f'https://rutube.ru/api/search/video/?query={q}&page=1',f'https://rutube.ru/api/search/video/?query={q}',f'https://rutube.ru/api/search/video/?query={q}&format=json&page=1&per_page=20'):
  try:
    r=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=25);b=r.read().decode('utf-8','replace');print('ОТВ',r.status,r.headers.get('content-type'),len(b),b[:900])
  except Exception as e:
    print('ОШ',e,(e.read()[:400] if hasattr(e,'read') else ''))
