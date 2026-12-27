# замены записей, которые YouTube не даёт показывать на чужих сайтах (проверено в Chrome 27.12.2026)
import json
F={7:{5:'gnvSSa4uCto a_GPbBtOLV4',10:'pQSJvf87IUM N5-zv9xA4hI',16:'C7OqHvkLGxA zF4BXb78iBE',22:'M8pwmH4csUA 2cCkwzBuC00',23:'faIrhV66qso wvnN2sOWAlM',27:'5Y5I3L3gMog XmOlGBXcR4Q',33:'7jLnjf-bKUA FVPG8MojNmw',34:'pmOTZkawNKo qcbHirjoy-I',36:'ZGe2yo4M5NY htlTgXC2DJw',42:'CEVSek1Y9bU 1zyX2h-OPCg'},4:{60:'oK6LeQLbCTw imq8OsPEIgw'}}
for n,m in F.items():
  p=f'data/songs-{n}.json';raw=open(p).read();d=json.loads(raw)
  assert json.dumps(d,ensure_ascii=False,indent=1).strip()==raw.strip(),n
  for s in d['songs']:
    if s['card'] in m:
      new=[{'type':'youtube','id':i} for i in m[s['card']].split()]
      k=next(i for i,x in enumerate(s['sources']) if x['type']=='youtube')
      rest=[x for x in s['sources'] if x['type']!='youtube'];s['sources']=rest[:k]+new+rest[k:];print(n,s['card'],s['title'],s['sources'])
  open(p,'w').write(json.dumps(d,ensure_ascii=False,indent=1)+('\n' if raw.endswith('\n') else ''))
