# Собирает data/songs-11.json из found.txt. Коды уже выпущенных карт сохраняются при повторном запуске.
import json,glob,random,os
R='/home/claude/hitstar-rus/';O=R+'data/songs-11.json'
SC='''Super Mario Bros.=day;Contra=jungle;DuckTales=space;Tetris (Game Boy)=domes;Sonic the Hedgehog=day;Doom=dungeon;Mortal Kombat=arena;Red Alert=war;Братья Пилоты: По следам полосатого слона=house;Петька и Василий Иванович спасают галактику=space;Heroes of Might and Magic III=valley;Max Payne=city;Mafia=city;Morrowind=valley;GTA: Vice City=city;Космические рейнджеры=space;GTA: San Andreas=race;Half-Life 2=war;S.T.A.L.K.E.R.=valley;GTA IV=city;Angry Birds=jungle;Plants vs. Zombies=house;Minecraft=day;Skyrim=valley;Undertale=dungeon;The Witcher 3=valley;Cyberpunk 2077=city;Chip 'n Dale Rescue Rangers=house;Street Fighter II=arena;Battletoads=space;Worms Armageddon=war;Warcraft II=valley;Pokémon Red & Blue=day;Tomb Raider=ruins;Crash Bandicoot=jungle;StarCraft=space;The Sims=house;Diablo=dungeon;Halo=space;Warcraft III=valley;Need for Speed: Underground 2=race;Portal=tunnel;Assassin's Creed II=ruins;GTA V=race;Silent Hill=tunnel;Age of Empires II=ruins;Корсары: Проклятье дальних морей=sea;Hitman 2: Silent Assassin=city;Lineage II=valley;Как достать соседа=house;World of Warcraft=valley;Ведьмак=dungeon;Metro 2033=tunnel;World of Tanks=war;The Last of Us=jungle;Five Nights at Freddy's=house;Among Us=space;Genshin Impact=day;Elden Ring=ruins;Atomic Heart=domes'''
SC=dict(x.split('=') for x in SC.split(';'))
L=[l.strip('\n').split('|') for l in open(R+'_work/deck11/found.txt') if '|' in l and l[0]!='#']
L.sort(key=lambda r:int(r[0]))
old={s['artist']:s for s in json.load(open(O))['songs']} if os.path.exists(O) else {}
codes={s['code'] for f in glob.glob(R+'data/songs*.json') if 'songs-11' not in f for s in json.load(open(f))['songs']}|{s['code'] for s in old.values()}
r=random.Random();S=[]
for c,(y,g,t,ids) in enumerate(L,1):
  k=old.get(g,{}).get('code')
  while not k or (g not in old and k in codes): k=str(r.randint(10000000,99999999))
  codes.add(k);t={'Main Theme':'Главная тема','Ground Theme':'Ground Theme'}.get(t,t)
  S.append(dict(code=k,card=c,year=int(y),artist=g,title=t,title_plain=True,scene=SC[g],sources=[{'type':'youtube','id':i} for i in ids.split()]))
  if not ids.strip(): print('нет записи:',g)
assert len({s['code'] for s in S})==len(S)
json.dump({'deck':'Игротека','deck_no':11,'label':'Игротека','look':'pixel','songs':S},open(O,'w'),ensure_ascii=False,indent=1)
print(len(S),S[0]['year'],S[-1]['year'],'одна запись:',[s['artist'] for s in S if len(s['sources'])==1])
