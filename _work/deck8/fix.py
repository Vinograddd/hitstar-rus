# Правки после публикации (коды карт не меняются): год «Vollmond» 2000, записи № 7 и № 15.
import json
p='/home/claude/hitstar-rus/data/songs-8.json';d=json.load(open(p));S=d['songs'];g=lambda t:next(s for s in S if s['title']==t)
g('Vollmond')['year']=2000   # сингл — 4 сентября 2000, альбом — 2001
yt=lambda *a:[{'type':'youtube','id':i} for i in a]
g('Capri-Fischer')['sources']=yt('lk2CeufcqBk','nNHU020TZ54');g('Merci, Chérie')['sources']=yt('4UVc6wjFOWc','_FEpvhiVys8')
S.sort(key=lambda s:(s['year'],s['card']))
for i,s in enumerate(S,1): s['card']=i
json.dump(d,open(p,'w'),ensure_ascii=False,indent=1)
