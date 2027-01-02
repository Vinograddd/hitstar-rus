# 02.01.2027: 34 песни, которые были только на YouTube, заменены на 42 песни с RUTUBE; 8 главных хитов оставлены
import json,glob,random
R='/home/claude/hitstar-rus/'
KEEP={'Marmor, Stein und Eisen bricht','Über den Wolken','Er gehört zu mir','Am Fenster','Über sieben Brücken musst du gehn','Skandal im Sperrbezirk','Tage wie diese','Auf uns'}
YT='Qh9LDOH2GHk AhGMPmK6l7k fNeIwFjM86E KpXtbqUqJf4 JM-tMgb_Fik 2OqgIupSf5k EYLCecLfuyA j1Nmcdxz_EM 3VRE2DkggE0 2lrDpgLr0tk zOfh7YdugzQ Yg4E4HZ4R6Y YyLtxKtYe50 sjf1SRkniOw wLme-EQY-bQ zCtJlVpGzbw FLjYjQUd4RU xwBMrYJODmM sVz-ugOE_Tc cvUuyGgvBaI bfXiObdgflk ifGwzD9zCww Urw-iutHw5E y-7bICa-KWc G-NrSn3K6gM 9qKo2_ZH5Bk XC-HspEa2vs 7meWf9ya5qE JaR4RQAE2fc j_zVkbFegFg GhQkGRWYTt0 _yWU0lFghxU dwziWWOvIu0 qC8u8XYd13M 8wrIHqg0Y9E 4BAKb2p450Q ZPJlyRv_IGI aPCP545vYGQ VTogdK-LHZg xyno53dCO7Q JjCP1iedkHc LMzAssOr2zE'.split()
TT='Ich bin die fesche Lola|Davon geht die Welt nicht unter|Ganz Paris träumt von der Liebe|Heimweh|Sugar Baby|Ich will keine Schokolade|Liebeskummer lohnt sich nicht|Ganz in Weiß|La Paloma ade|Die kleine Kneipe|Trans Europa Express|Ti amo|Hadschi Halef Omar|Santa Maria|Goldener Reiter|Der blaue Planet|Adios Amor|Codo|Leuchtturm|Fragezeichen|Engel 07|Terra Titanic|Jeanny|Tausendmal du|Westerland|Gabi und Klaus|Abenteuerland|Kleine Maus|Bonnie & Clyde|Verpiss dich|Durch die Nacht|Ding|Gott ist ein Popstar|Spring nicht|Allein Allein|Nur noch kurz die Welt retten|Leider geil|Lieder|Au revoir|Astronaut|Berlin lebt|Friesenjung'.split('|')
YT=dict(zip(TT,YT));assert len(YT)==42==len(set(YT.values()))
ALT={'Ganz in Weiß':'efc7155791773c896b57d4b963b4a593','Trans Europa Express':'304eb03224c5673d804c6916f3b280fd','Hadschi Halef Omar':'1a72110e40ea313cbe894259611cffbe','Goldener Reiter':'2390e522fe1a1114645507e6c3716bf3','Leuchtturm':'2afc6a5e8836b3e5d4db462b952cd813','Terra Titanic':'5236e6009e6c9c3cdd9fef952ee8a4ad','Jeanny':'1ac3444e199de29e76313349d06e6e42','Kleine Maus':'d6feca2d13773ec5948d64de8baf6108','Verpiss dich':'768198bd57fe04491892d17ffe30992b','Gott ist ein Popstar':'00bd5d58db321560951fd80b78412307','Spring nicht':'53e27235b9e4ccdb3fe724ce2a5c59f0','Nur noch kurz die Welt retten':'90363461565458a47b90b5b8a6c0d5bb','Astronaut':'9190a2700b31a3435f4955d5b1aae73f'}
p=R+'data/songs-8.json';d=json.load(open(p));old=d['songs'];assert len(old)==105
keep=[s for s in old if s['sources'][0]['type']=='rutube' or s['title'] in KEEP];assert len(keep)==71,len(keep)
codes={s['code'] for f in glob.glob(R+'data/songs*.json') for s in json.load(open(f))['songs']};r=random.Random(2027);new=[]
for l in open(R+'_work/deck8/zamena_2027.txt'):
  if l[0]=='#': continue
  y,a,t,i=l.strip().split('|')
  if t.startswith('Nur noch'): i='611cf7e980adcc477d0fca8412e78ef7'
  while (k:=str(r.randint(10000000,99999999))) in codes: pass
  codes.add(k);new.append(dict(code=k,card=0,year=int(y),artist=a,title=t,sources=[{'type':'rutube','id':x} for x in(i,ALT.get(t)) if x]+[{'type':'youtube','id':YT[t]}]))
S=sorted(keep+new,key=lambda s:s['year'])
for n,s in enumerate(S,1): s['card']=n
ids=[x['id'] for s in S for x in s['sources']];assert len(ids)==len(set(ids)) and len(S)==113
d['songs']=S;json.dump(d,open(p,'w'),ensure_ascii=False,indent=1);open(p,'a').write('\n')
open('/tmp/new8.txt','w').write('\n'.join(s['code']+' '+','.join(x['id'] for x in s['sources'] if x['type']=='rutube')+' '+s['title'] for s in new))
q=R+'data/decks.json';t=open(q).read();t=t.replace('105 карт · 1928–2023',f'113 карт · {S[0]["year"]}–{S[-1]["year"]}');open(q,'w').write(t)
