import json,glob,random
R='/home/claude/hitstar-rus/';W=R+'_work/deck6b/'
L=[l.strip().split('|') for l in open(W+'list.tsv')]
Y={5:1986,6:1986,10:1986,15:1991,16:1988,22:1995,25:1993,26:1991,30:1995,35:1992,36:1992,37:1991,39:1997,41:1998,46:1999,49:1997,50:2000,51:1997,55:2000,58:2001,60:1999,64:2003,65:2004,70:2003,71:2005,75:2004,76:2006,77:2005,79:2003,81:2007,83:2009,85:2008,94:2000,95:2002}
V={int(l.split()[0]):l.split()[1:] for l in open(W+'yt.tsv')}
V.update({13:['yYIlkoWGF9Y','Fx3PK6ppHxI'],15:['B9qimTkdLg0','beMtnt8V7cY'],20:['2Aa_sRAcSaM','rXFGdJTOOAk'],24:['COi_OXUQxA4','nvMOzowP2CY'],26:['mCF_VG7cNSc','CVPrLQ1kfck'],37:['Sj1dfcfmaJw','A3NNZwHChf0'],40:['8D5yx4dQS9k','MnbqlLdQgcc'],47:['yc0rnOGZKdY','v8YjqpquB3M'],60:['mm9zeq2j_Rc','pfuAU9Ywabk'],76:['NlgLITPoGv0','I6cyB3VfZqQ'],85:['O-5DOjAoq3k','qRr7Hn6-NYE']})
codes={s['code'] for f in glob.glob(R+'data/songs*.json') for s in json.load(open(f))['songs']}
d=json.load(open(R+'data/songs-6.json'));assert len(d['songs'])==59
for s in d['songs']:
  if s['card']==23: s['sources'][:1]=[{'type':'youtube','id':i} for i in('ytRDC2Xiipk','wxol1xzendY')]
r=random.Random(156156);o=list(range(1,98))
while 1:   # соседние карты: разные исполнители и не один и тот же год
  r.shuffle(o)
  if all(L[a-1][1].split()[0]!=L[b-1][1].split()[0] for a,b in zip(o,o[1:])): break
for c,n in enumerate(o,60):
  while (k:=str(r.randint(10000000,99999999))) in codes: pass
  codes.add(k);y,a,t=L[n-1]
  d['songs'].append(dict(code=k,card=c,year=Y.get(n,int(y)),artist=a,title=t,sources=[{'type':'youtube','id':i} for i in V[n]]))
json.dump(d,open(R+'data/songs-6.json','w'),ensure_ascii=False,indent=1)
p=R+'data/decks.json';x=open(p).read();x2=x.replace('59 карт · 1985–2011','156 карт · 1980–2017');i=x2.index('156 карт');x2=x2[:i]+x2[i:].replace('"pages": 20','"pages": 52',1);open(p,'w').write(x2)
ys=[s['year'] for s in d['songs']];print(len(ys),min(ys),max(ys));import collections;print(sorted(collections.Counter(ys).items()))
for n,y in sorted(Y.items()):
  if int(L[n-1][0])!=y: print(L[n-1][1],'—',L[n-1][2],L[n-1][0],'→',y)
