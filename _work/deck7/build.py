import json,glob,random,collections
R='/home/claude/hitstar-rus/';W=R+'_work/deck7/'
L=[l.strip().split('|') for l in open(W+'list.txt') if l.strip()];assert len(L)==48
L[11][1]='Музыкальная чайхана';L[15][1]='Твоя улыбка';L[16][1]='В Багдаде всё спокойно';L[17][1]='Бомбей-буги';L[18][1]='Виват, король!'
Y=[1957,1964,1967,1971,1967,1965,1969,1980,1979,1981,1984,1988,1986,1985,1989,1989,1991,1991,1989,1992,1995,1994,1997,1995,1996,1997,1998,1998,2005,2000,2002,2002,2002,2005,2005,2007,2013,2016,2014,2015,2015,2016,2016,2018,2018,2019,2021,2020]
V={int(l.split()[0]):l.split()[1:3] for l in open(W+'yt.txt')}
V.update({1:['0dzskSKwidw','bU4lqc1UWRo'],10:['WJLcPja_6V8','XzQeDZOtgqs'],12:['DuZlkwN8F-g','zaYVEhGbFQw','kJLFBrcZFPc'],18:['yaiV5_Hvowo','F0_ou4Vm39A'],22:['Re6rDTnwd3Y','vb-Rhq-XAxk'],30:['whYsDO1t4aY'],33:['WcmxlSupYdo','Yzj1f4veBZQ']})
codes={s['code'] for f in glob.glob(R+'data/songs*.json') if 'songs-7' not in f for s in json.load(open(f))['songs']}
r=random.Random(777);o=list(range(48));k0=lambda a:L[a][0].split()[0]
while 1:
  r.shuffle(o)
  if all(k0(a)!=k0(b) and Y[a]!=Y[b] for a,b in zip(o,o[1:])): break
S=[]
for c,n in enumerate(o,1):
  while (k:=str(r.randint(10000000,99999999))) in codes: pass
  codes.add(k);S.append(dict(code=k,card=c,year=Y[n],artist=L[n][0],title=L[n][1],sources=[{'type':'youtube','id':i} for i in V[n+1]]))
json.dump({'deck':'Восточный базар','deck_no':7,'label':json.load(open(R+'data/songs-6.json'))['label'].replace('Русская попса','Восточный базар').replace('6','7'),'look':'bazar','songs':S},open(R+'data/songs-7.json','w'),ensure_ascii=False,indent=1)
print(min(Y),max(Y),sum(y<2000 for y in Y));print(' '.join(i for v in V.values() for i in v))
