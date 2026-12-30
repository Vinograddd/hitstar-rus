# Только для первого выпуска: повторный запуск выдаст другие коды!
import json,glob,random,re,unicodedata
R='/home/claude/hitstar-rus/'
nz=lambda s:re.sub('[^a-z0-9]','',unicodedata.normalize('NFKD',s.lower()))
P='''1 9ozuoKJvCO8 4pTscWvmIkw
2 9GsP5z8SmKg N91S51sNKdo
3 VxNbAtTMZXc VGvuUOtHGkk
4 vrqUEUGRocg DAExrFCVVT0
5 A9kL0LOJNkk hclK-UKJNgk
6 jiEGYUGNq5k 2Tx6CXxOoko
7 CEnm98dn4QY XiaDM5GyquU
8 GAkFwgcW4Ug hnPa69hbF7o
9 FOA2iQcu4qY tIHjS1C_--E
10 2wnrPqYWSBI jM3DNpnNv5k
11 EtWd5wito-M hM8qB3l0Q7g
12 loQncCu67_A SmAs3262L9c
13 THflqYOqm3A uYUqbnk7tCY
14 u_E0UVNtJ9Y FS0JOTmiieo
15 sd9vAOAjTjs EGveTSQbH30
16 dVh3ZzVDZik 7vMTZBVBkPU
17 YdvV-uKef_A C14m0mX717E
18 QGZ6jigic_I XRJmhONun_I
19 ivCcPZPZMtU TXDShIt6VzQ
20 IEwwQkqJbN8 uYaqPD4ddqY
21 wKJ9Rv8v1Yw lemtaUo8csE
22 I3vernBfmpQ RWTQqpYBHQ8
23 0QUOR_KPf34 3E8NpkTRcVI
24 uRX_NZ7kTt0 4ay_WGBHlBY
25 TGIj_YUB9Pg -0KvBnIvTFs
26 TwDI5THq7m4 hQxQG1iQUNM
27 KsRqhCWYfsQ sQWqoWzc9cU
28 2L7Ei47n108 -Hlbn3O7Rpo
29 5mbLfZZgC-E J76ExFgg0Vs
30 NnIIvWnpaBU hw-YucwsVEM
31 n7_BEM0hrTw tV0CegHzums
32 YO7M0Hx_1D8 oKD_PfCQx9A
33 ARRKNB07Ixc sUw6TSMBErc
34 KfEbsZdTrfA PpsUOOfb-vE
35 V_FAqr6rP4w e9rJb-CZ_LA
36 TReqmJ7iX2M Y-9Y4CCIWnM
37 6jWsIpAbo-8 ViJgTYju8Gg
38 4hswHOEQfj8 U_JFLb1IItM
39 4r454dad7tc GRHbKfen18U
40 oDRxmwF_ElY 5qllmuBighs
41 uSiHqxgE2d0 -aUMOgjX-nw
42 jDiWq_wjFlk EHXfwANDk0Q
43 FzGunoJyhxI X8rqd_4LbE0
44 3KFvoDDs0XM Ikweq0THs88
45 AEuFaRBGDcw PqW4GCmQSt4
46 NrgmdOz227I fCV9oqtwyVA
47 nrIPxlFzDi0 MSSxnv1_J2g
48 Sek1vLw3s20 CnPy7DmMHgQ
49 9iayJ8u4Qew A134hShx_gw
50 rBrd_3VMC3c CaCSuzR4DwM
51 Ry5GHJifMWY ozCoq4osSwk
52 tDWeLlvYyYU 1JhYYUWOBBs
53 8LhkyyCvUHk IPj2zCSrkoU
54 yNSZfEiwvcI wvUQcnfwUUM
55 rAn-AWXtHv0 YkgkThdzX-8
56 Q2FzZSBD5LE qK7j_EERgT4
57 VvqKjahzm6w f4LKlOyC-To
58 bjnFXgdyyLw IUrBEMSCW0M
59 fVCAFvIq_F8 abfQQ1hzN9M
60 fJ9rUzIMcZQ sBspSJWRT2E
61 xFrGuyw1V8s -sVB91NTa4A
62 TMKyhjuaAvU aOKhjCM38QQ
63 dLl4PZtxia8 x2yd-XZtkvk
64 Z6qnRS36EgE VUS27t8TOn4
65 Ygb0F-VCTPI o5FLDmPAr1s
66 fNFzfwLM72c WlgoUlOkyzU
67 FHhZPp08s74 6dYWe1c3OyU
68 gj2LOqSugfw CS9OO0S5w2k
69 A6iqfDrQ0_o HrxX9TBj2zY
73 OMOGaugKpzs 6cucosmPj-A
78 9AjkUyX0rVw _cDNhqNv2HY
84 tAGnKpE4NCI ozXZnwYTMbs
85 hTWKbfoikeg lVkUZh7Jj-0
86 tP0zj220CbQ 3JWTaaS7LdU
89 6Ejga4kJUts lRrC_d6dRZw
90 wCQfkEkePx8 7m9ivNr-HLE
92 cJnSrovvM74 9bFHsd3o1w0
94 FGBhQbmPwH8 WYhv-hR6Q2U
95 gB9P0kpc1O4 eVTXPUF4Oz4
96 c18441Eh_WE pKB9JqLAHNY
97 hLeUL4i9PNw arZZw8NyPq8
98 3xx0s147Xj4 YnopHCL1Jk8
99 0J2QdDbelmY KcZ73FRFLzY
100 KUmZp8pR1uc PdxH9DkUIjM
101 DUT5rEU6pqM p3pEe6aAJ4k
102 CvBfHwUxHIk EPtrQpx9VDw
103 bESGLojNYSo u9ARYzXyp08
104 bDtjO-R0QSo rYEDA3JcQqw
105 8UVNT4wvIGY jYlyFIRGaIE
106 WC7tzEi7D3o hcm55lU9knw
107 CVxMTl6cUSE 9bZkp7q19f0
108 C7dPqrmDWxs y6Sxv-sUYtM
109 WNa60w5HOB4 oiKj0Z_Xnjc
110 OPf0YbXqDm0 7Ya2U8XN_Zw
111 _dK2tDK9grQ JGwWNGJdvx8
112 IhP3J0j9JmY 7wtfhZwyrcc
113 t3IyUATcAbE kJQP7kiw5Fk
114 fHI8X4OXluQ XwxLwG2_Sxk
115 1__CAdTJ5JU q0hyYWKXF0Q
116 BflFNMl_UWY gdZLi9oWNZg
117 YjEqEHTgXLk IoXMusXrik8
118 V1Z586zoeeE H5v3kku4y6Q
119 G7KNmW9a75Y 7V3jqsIe8c0
120 8Ebqe2Dbzls ekr2nIex040'''
Y={int(l.split()[0]):l.split()[1:] for l in P.split('\n')}
L=[l.strip().split('|') for l in open(R+'_work/deck10/final.txt')];assert len(L)==120
old={nz(s['title']):s for s in json.load(open(R+'data/songs-4.json'))['songs']}
codes={s['code'] for f in glob.glob(R+'data/songs*.json') if 'songs-10' not in f for s in json.load(open(f))['songs']}
r=random.Random(1010);S=[]
for c,(y,a,t) in enumerate(L,1):
  while (k:=str(r.randint(10000000,99999999))) in codes: pass
  codes.add(k);src=[{'type':'youtube','id':i} for i in Y[c]] if c in Y else [dict(x) for x in old[nz(t)]['sources']]
  if c not in Y: assert nz(old[nz(t)]['artist'])[:5]==nz(a)[:5]
  S.append(dict(code=k,card=c,year=int(y),artist=a,title=t,sources=src))
json.dump({'deck':'Мировые хиты','deck_no':10,'label':'Мировые хиты','look':'world','songs':S},open(R+'data/songs-10.json','w'),ensure_ascii=False,indent=1)
print(len(S),len({s['code'] for s in S}))
