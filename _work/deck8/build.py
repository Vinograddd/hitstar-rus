import json,glob,random
R='/home/claude/hitstar-rus/';W=R+'_work/deck8/'
L=[l.strip().split('|') for l in open(W+'list.txt') if l.strip()];assert len(L)==120
C={int(l.split()[0]):l.split()[1:] for l in open(W+'cand2.txt') if l.strip()}
FIX={'Mädchen':1993,'Eisbär':1980,'Schnappi, das kleine Krokodil':2001}
BAD={'GFr3mut9SkM','e6oDrXOLs8w','aK449BfzZeU','Q-L3wj_HaMQ'}
C[30]=['AoArzu4zpDo','XAJ3rlIFM5c']
codes={s['code'] for f in glob.glob(R+'data/songs*.json') if 'songs-8' not in f for s in json.load(open(f))['songs']}
r=random.Random(888);T=[]
for n,(y,a,t) in enumerate(L,1):
  v=[i for i in C[n] if i not in BAD][:2];assert len(v)==2,(n,v)
  T.append((FIX.get(t,int(y)),n,a,t,v))
T.sort();S=[]
for c,(y,n,a,t,v) in enumerate(T,1):
  while (k:=str(r.randint(10000000,99999999))) in codes: pass
  codes.add(k);S.append(dict(code=k,card=c,year=y,artist=a,title=t,sources=[{'type':'youtube','id':i} for i in v]))
ids=[x['id'] for s in S for x in s['sources']];assert len(set(ids))==240 and all(len(i)==11 for i in ids)
json.dump({'deck':'Немецкие хиты','deck_no':8,'label':'Немецкие хиты','look':'post','songs':S},open(R+'data/songs-8.json','w'),ensure_ascii=False,indent=1)
p=R+'data/decks.json';d=json.load(open(p));d['decks']=[x for x in d['decks'] if x['id']!='8']+[dict(id='8',name='Немецкие хиты',info=f'120 карт · {S[0]["year"]}–{S[-1]["year"]}',pdf='print/hitstar-rus-koloda-8.pdf',pages=40,ready=True,look='post')]
json.dump(d,open(p,'w'),ensure_ascii=False,indent=1);open(p,'a').write('\n')
