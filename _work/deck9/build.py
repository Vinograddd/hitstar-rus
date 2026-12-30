# Только для первого выпуска: повторный запуск выдаст другие коды!
import json,glob,random
R='/home/claude/hitstar-rus/'
T={'Космонавты (Таких не берут в космонавты)':'Таких не берут в космонавты','Письмо в редакцию «Очевидного — невероятного»':'Канатчикова дача'}
L=[l.strip().split('|') for l in open(R+'_work/deck9/final.txt')];assert len(L)==96
codes={s['code'] for f in glob.glob(R+'data/songs*.json') if 'songs-9' not in f for s in json.load(open(f))['songs']}
r=random.Random(999);S=[]
for c,(y,a,t,v) in enumerate(L,1):
  while (k:=str(r.randint(10000000,99999999))) in codes: pass
  codes.add(k);S.append(dict(code=k,card=c,year=int(y),artist=a,title=T.get(t,t),sources=[{'type':'youtube','id':i} for i in v.split()]))
json.dump({'deck':'Хохма','deck_no':9,'label':'Хохма','look':'joke','songs':S},open(R+'data/songs-9.json','w'),ensure_ascii=False,indent=1)
