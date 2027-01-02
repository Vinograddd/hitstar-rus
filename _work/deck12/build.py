# Колода 12 «Disney»: список list.txt + записи rt.txt → data/songs-12.json. Год — выход фильма или сериала.
import json,glob,random,os
R='/home/claude/hitstar-rus/';W=R+'_work/deck12/'
L=[l.strip().split('|') for l in open(W+'list.txt')];V={int(l.split(':')[0]):l.split(':')[1].split() for l in open(W+'rt.txt')}
SC=dict(sea='Русалочка|Пираты Карибского моря|Моана|Лило и Стич|Планета сокровищ|Пиноккио|Питер Пэн',savanna='Король Лев|Король Лев 2|Тарзан|Книга джунглей|Тачки|Геркулес|Каникулы Гуфи|Дэви Крокетт|Чудеса на виражах',snow='Холодное сердце|Холодное сердце II|Мулан|Братец медвежонок|Кошмар перед Рождеством|Храбрая сердцем|ВАЛЛ-И|Трон: Наследие|Вверх',desert='Аладдин|Дамбо|Похождения императора|Тайна Коко|Утиные истории|Энканто',forest='Белоснежка и семь гномов|Три поросёнка|Робин Гуд|Спящая красавица|Покахонтас|Мишки Гамми|Меч в камне|Рапунцель|Малефисента|Алиса в Стране чудес|Чип и Дейл спешат на помощь|Гравити Фолз|Принцесса и лягушка|Фокус-покус')
S_={f:k for k,v in SC.items() for f in v.split('|')}
codes={s['code'] for f in glob.glob(R+'data/songs*.json') if 'songs-12' not in f for s in json.load(open(f))['songs']};r=random.Random(1212);S=[]
SHORT={113:'Dove Cameron, Sofia Carson',53:'Carmen Twillie & Lebo M.',54:'Nathan Lane & Ernie Sabella',0:'Mary Moder, Dorothy Compton',20:'Julie Andrews & Dick Van Dyke',21:'Dick Van Dyke & Julie Andrews',108:'Kristen Bell, Agatha Lee Monn',24:'Louis Prima & Phil Harris',23:'Phil Harris & Bruce Reitherman',16:'Mary Costa & Bill Shirley',27:'Phil Harris & Scatman Crothers',42:'Jerry Orbach & Angela Lansbury',44:"Paige O'Hara & Richard White",45:'Jesse Corti & Richard White',46:'Brad Kane & Lea Salonga',55:'Jason Weaver & Rowan Atkinson',76:'Billy Crystal & John Goodman',85:'Zac Efron & Vanessa Hudgens',120:'Anthony Gonzalez & Gael García Bernal',15:'Fess Parker',78:"Mark Keali'i Ho'omalu",114:"Auli'i Cravalho",117:"Opetaia Foa'i & Lin-Manuel Miranda"}
TT={11:'You Can Fly!',20:'Supercalifragilistic\u00adexpialidocious'}   # мягкий перенос: слово делится только там, где не помещается
for i,rt in sorted(V.items(),key=lambda q:(int(L[q[0]][0]),q[0])):
  y,a,t,f,e,k=L[i];a=SHORT.get(i,a);t=TT.get(i,t)
  while (c:=str(r.randint(10000000,99999999))) in codes: pass
  codes.add(c);both=f+' · '+a
  if len(both)>40: both=f+' · '+a.replace(' & ',', ').split(', ')[0]
  S.append(dict(code=c,card=len(S)+1,year=int(y),artist=both if len(both)<=42 else f,title=t,performer=a,film=f,film_kind={'фильм':'к/ф','сериал':'м/с','м/ф':'м/ф'}[k] if f not in('Клуб Микки Мауса','Ханна Монтана') else 'ТВ',scene=S_.get(f,'town'),sources=[{'type':'rutube','id':x} for x in rt]))
assert len(S)==130 and all(ord(ch)<0x2000 or ch in '–—“”„…·' for s in S for ch in s['performer']+s['title'])
# 02.01.2027: колода сокращена вдвое — только самые знаменитые. Коды прежние, поэтому напечатанные карты работают.
KEEP="Who's Afraid of the Big Bad Wolf?|Heigh-Ho|Someday My Prince Will Come|When You Wish Upon a Star|Bibbidi-Bobbidi-Boo|Bella Notte|Mickey Mouse March|Cruella De Vil|Supercali|Chim Chim Cher-ee|The Bare Necessities|I Wan'na Be Like You|Ev'rybody Wants to Be a Cat|Gummi Bears Theme|DuckTales Theme|Under the Sea|Part of Your World|Kiss the Girl|Chip 'n Dale Rescue Rangers Theme|TaleSpin Theme|Darkwing Duck Theme|Be Our Guest|Beauty and the Beast|A Whole New World|Friend Like Me|This Is Halloween|I Put a Spell on You|Circle of Life|Hakuna Matata|I Just Can't Wait to Be King|Can You Feel the Love Tonight|Colors of the Wind|You've Got a Friend in Me|I Won't Say (I'm in Love)|Go the Distance|I'll Make a Man Out of You|Reflection|You'll Be in My Heart|Strangers Like Me|If I Didn't Have You|I'm Still Here|Hawaiian Roller Coaster Ride|He's a Pirate|Life Is a Highway|Breaking Free|We're All in This Together|The Best of Both Worlds|Le Festin|The Climb|I See the Light|Derezzed|Gravity Falls Theme|Let It Go|Do You Want to Build a Snowman?|Love Is an Open Door|Once Upon a Dream|How Far I'll Go|You're Welcome|Try Everything|Remember Me|Into the Unknown|Speechless|We Don't Talk About Bruno|Zoo".split('|')
S=[s for s in S if any(s['title']==k or (k=='Supercali' and s['title'].startswith(k)) for k in KEEP)]
miss=[k for k in KEEP if not any(s['title'].startswith(k) for s in S)];assert not miss,miss
for n,s in enumerate(S,1): s['card']=n
assert len(S)==65,len(S)
json.dump({'deck':'Disney','deck_no':12,'label':'Disney','look':'castle','songs':S},open(R+'data/songs-12.json','w'),ensure_ascii=False,indent=1);open(R+'data/songs-12.json','a').write('\n')
p=R+'data/decks.json';d=json.load(open(p));d['decks']=[x for x in d['decks'] if x['id']!='12']
n=dict(id='12',name='Disney',info=f'{len(S)} карт · {S[0]["year"]}–{S[-1]["year"]}',pdf='print/hitstar-rus-koloda-12.pdf',pages=24,ready=True,look='castle')
d['decks'].append(n);json.dump(d,open(p,'w'),ensure_ascii=False,indent=1);open(p,'a').write('\n')
from collections import Counter;print(Counter(s['scene'] for s in S),max(len(s['artist']) for s in S),[s['film'] for s in S if s['artist']==s['film']])
