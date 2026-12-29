import json,glob,random,re
R='/home/claude/hitstar-rus/'
L=[l.strip().split('|') for l in open(R+'_work/deck4b/list.txt') if l.strip()];assert len(L)==59
old=[s for f in glob.glob(R+'data/songs*.json') for s in json.load(open(f))['songs']]
codes={s['code'] for s in old};ids={x['id'] for s in old for x in s['sources']}
new=[i for l in L for i in l[3].split()];assert len(new)==len(set(new))==118 and not ids&set(new) and all(len(i)==11 for i in new),ids&set(new)
p=R+'data/songs-4.json';d=json.load(open(p));S=d['songs'];assert len(S)==60 and [s['card'] for s in S]==sorted(s['card'] for s in S)
have={(s['artist'],s['title']) for s in S};assert not have&{(l[1],l[2]) for l in L}
r=random.Random(119119);o=L[:]
while 1:
  r.shuffle(o)
  if all(a[1]!=b[1] and a[0]!=b[0] for a,b in zip(o,o[1:])) and o[0][1]!=S[-1]['artist']: break
for c,(y,a,t,v) in enumerate(o,63):
  while (k:=str(r.randint(10000000,99999999))) in codes: pass
  codes.add(k);S.append(dict(code=k,card=c,year=int(y),artist=a,title=t,sources=[{'type':'youtube','id':i} for i in v.split()]))
json.dump(d,open(p,'w'),ensure_ascii=False,indent=1)
p=R+'data/decks.json';x=open(p).read();i=x.index('60 карт · 1980–1999');x=x[:i]+x[i:].replace('60 карт','119 карт',1).replace('"pages": 20','"pages": 40',1);json.loads(x);open(p,'w').write(x)
print(len(S),S[-1])
