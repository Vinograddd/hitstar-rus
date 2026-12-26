import json,random,re,os
R='/home/claude/hitstar-rus/'
L=[l.rstrip('\n').split('\t') for l in open(R+'_work/deck6/list.tsv')]
r=lambda i:('rutube',i);y=lambda i:('youtube',i);z=lambda i:('rutube',i,1)
S={
'Белая ночь':[y('LClwmEtSq18'),y('gUJy5DsDILE')],
'Две звезды':[r('352a5d742badf95395365701d7e9443e'),y('RtcC18l5FMc'),z('9e1bd773b8e257b7540182e7cb13bb2a')],
'Яблоки на снегу':[r('bceffaa925fcf77a66c7bf9ee6a2a1f0'),y('vFZFijjQ3pg'),z('880c83a05190c868bd7d9435313e5b88')],
'Мадонна':[r('f8b7ade6a10e1ee00803ae25fe75048c'),y('oH6o2iat4oY')],
'Музыка нас связала':[y('YAnZolxW_4U'),z('eb6b7c6997101e29c1a43ccc318ad490')],
'Девочка моя синеглазая':[y('ZMYQ_yrodww'),y('9VLmLtYKw7A')],
'Седая ночь':[y('1WsZdC0vTkY'),y('D4u8Fi3XnvY')],
'Эскадрон':[r('d3df63738f0e0be21b3bcb2482a51ec5')],
'Жёлтые тюльпаны':[r('4deeabbf65331ce7364eaf39bd454c9e'),z('cfeef71c639e99455e5ffa3a6459a6be')],
'Играй, музыкант':[r('d97f9bd5c0685952f990ae384a5fe5c8')],
'Бухгалтер':[y('DM5JLyJAGQE'),z('cb85b36fcf7650727f58e296565efbdc')],
'Делай как я':[r('1f7f2d00deff5d91fff5e412399d3f9d'),z('9fc80e7d8432cb918ede1155193588e6')],
'Фаина':[y('oQ2R05kChas'),y('E_4NKRb20cI')],
'Ксюша':[r('e4c25f036ecfbe7f498b4406bc340454'),y('i3BKno94r1E')],
'Стюардесса по имени Жанна':[r('be4d1449c2fce9e9a77e4d46c7d89db9'),z('4900baa5949cf66b0475cc431aa6a27c')],
'Position № 2':[r('c2e89595eacf43a929fcfcd35052955c'),y('l2k5uHczglc')],
'Мальчик мой':[r('34d2038cbe391d36eac779cf303d658c')],
'Ля-ля-фа':[y('BnqpAKe_18Y'),y('MpYT-wd0BEo')],
'Розовый фламинго':[r('a5026e6b814ff156810e884b55fb6104'),z('04ad713f2d85ec5380fa7e1ece8d8ed8')],
'Хоп хэй, лала лэй':[r('04b434a94ca856396070269be2a3f7b5')],
'Угонщица':[r('77c63eaf936f194a68942d39904f4158'),y('EY_w0jnqGbs')],
'Выпьем за любовь':[r('e10ddbb511d4b7387e2ff6fb56982b40')],
'Ах, какая женщина':[r('5df371e444540ac7cb46ed89fd46474b')],
'Мальчик-бродяга':[r('da06c9eaa6d9c53904afdab1d02074ef'),y('iTYjr4tLtcA')],
'Сэра':[r('8d157bc8944025918921e4f9970712cf'),z('402c504475f916059cab68615a0ac025')],
'Школьная пора':[y('D37QJR1825I'),y('HTmXWrxpY4U')],
'Зайка моя':[r('b58fb7c7b6bb34ac79e78b48b254a381'),y('jlh4PtZAN5U')],
'Позови меня в ночи':[r('a640b22a267bf59bf8671b30cdb5f06a'),z('549b74260ef8ca8267dfbd8e10672873')],
'Ясный мой свет':[r('b43a12134dabf16c89e0a7daec02fb16'),y('UKfQTQvmQ2s')],
'Голубые глазки':[r('f3bda05ffb68abaea685aa1869455c7b'),z('5d50c5abf773c2fb6b7909bd1fb2a8de')],
'Я убью тебя, лодочник':[r('a5d4f3949c33f25de426c5410776450a'),z('2767cfb47be5685f31659903240f3f8c')],
'Мальчик хочет в Тамбов':[r('fb78c16ca55afcda624d445c5480ba55'),z('758c0808b58b8de961522ac398536a3f')],
'Там, только там':[r('43f6662919df7bd10f845aa3c9a76f71'),y('5EhFIGuxw_w')],
'Влюблённый самолёт':[r('5b18a0f24e4bf7d25ac1f89e18470cc8')],
'Чашка кофею':[r('fafd0929083f471d847412bba3c2ca3b'),z('f8d1901eff65d2b3d73843f84808e618')],
'Девочка-видение':[r('37037269863593eb4b3158e2faf9dadf'),y('2ZD8-dOkzO8')],
'Тополиный пух':[r('05d26b305e0cc31281074e1b69f75a1e'),z('d8306b7425fac5974248ece225d5e79a')],
'Крошка моя':[r('ca4c9bb5983d518ec9e72b337b1fadaf'),z('0afa253b8ef9a6192b6aeb34e613d593')],
'На вечеринке':[r('5bcf2b0780eb85c991b73f0369e029e6'),z('beb6711558058a4d10aa978ef52b2c1b')],
'Ветер с моря дул':[r('13b33c7161ead4e8bddc3eba13e26b4e'),z('ef68d0d8010516c71540c193f40ff04e')],
'Звезда моя далёкая':[y('31f8_8zVzEY')],
'Ты меня не ищи':[r('c10ddb310c3b300884008ca817050226')],
'Зимний сон':[r('c50d8f397245b9840b3e2a49673ca23b'),z('02ac324bd627f22058a3a0a8fe5a9fcc')],
'Люби меня, люби':[y('e0LH4DFpZew'),y('YfdUdoE8QdQ')],
'Улетели навсегда':[r('4595f2c2db35200789bc35752c2fd5b5'),y('lwrxs6zEfrc')],
'Московская ночь':[r('a05fc44e10a2689cfe697d965920f826')],
'Я сошла с ума':[r('407eac2b215b00166652724ae11bace7')],
'Старший брат':[r('b682bba85a6b1e5729f88940d19779f1'),z('4ed2b0a83ff66414ea6530e9f939ae0f')],
'Мелом':[r('331c9e7e4e85f3f9a0aa0afbe8fcf04b'),z('abe0e456a0d37c4befa6bdaca1b8472d')],
'Мой мармеладный':[r('e9c97fa4bde5fdc3799b6a7740c2e094'),z('a88f5988e14fb1b9bdb5dbbce179c906')],
'Всё будет хорошо':[r('636a6d83daebcbf93a5685c5c92cee8d'),z('a07fadc5649691f0c738c6cf50059eb6')],
'Небо':[r('c9444a1fe5abed12ffa819ce9eba3f6a')],
'Притяженья больше нет':[r('6a6dd750ea895d642bd134bc38e53aec')],
'Чёрные глаза':[r('c0d50588639c83dffe8a3e2e5a415ed2'),z('09c8b705dd651b852503bb209754fdf0')],
'Невозможное возможно':[r('4e7abdc81873f1bc5540cf79e79a2238'),y('kPy-PMlGZhM')],
'Я устал':[r('9db58ce5f0752175c9c736b2d36f6382'),z('ee522cd52e9db00873605048f55d50f5')],
'Волна':[r('a695210dcf25ef098d4accd183ff37b2'),z('c72e412a62f195179603c1e1d62d9548')],
'Ева':[y('zftzkE76htg'),y('oQiRufzWjlo')],
'Любовь спасёт мир':[r('222e67ec6aeff1026c1465284ded52d5')],
'Чумачечая весна':[r('d8aee7410c61ee9aa0f1e209ded551eb'),z('6d274aaa0c49eba1dc4c3b07d347eee4')]}
assert set(S)=={l[2] for l in L},set(S)^{l[2] for l in L}
ids=[x[1] for v in S.values() for x in v];assert len(ids)==len(set(ids))
for v in S.values():
  for x in v: assert re.fullmatch(r'[0-9a-f]{32}' if x[0]=='rutube' else r'[\w-]{11}',x[1]),x
used={s['code'] for f in('songs','songs-2','songs-3','songs-4','songs-5') for s in json.load(open(R+f'data/{f}.json'))['songs']}
p=R+'data/songs-6.json';old={s['title']:(s['card'],s['code']) for s in json.load(open(p))['songs']} if os.path.exists(p) else {}
g=random.Random(1226);order=L[:];g.shuffle(order);out=[]
for i,(yr,a,t) in enumerate(order,1):
  if t in old: c,code=old[t]
  else:
    c=i
    while (code:=str(g.randrange(10**7,10**8))) in used: pass
    used.add(code)
  out.append(dict(code=code,card=c,year=int(yr),artist=a,title=t,sources=[dict(type=x[0],id=x[1],**({'last':True} if len(x)>2 else {})) for x in S[t]]))
out.sort(key=lambda s:s['card'])
json.dump(dict(deck='Русская попса',deck_no=6,label='Русская попса',look='pop',songs=out),open(p,'w'),ensure_ascii=False,indent=1)
print(len(out),sum(len(s['sources'])==1 for s in out),'с одной ссылкой')
