# PDF колоды 9 «Хохма»: карты 66 мм, обложка шуточного журнала. Лицо — QR-код и смеющаяся рожица,
# оборот — герой своей эпохи (7 героев), который «произносит» название песни. Все рисунки свои.
# Сначала чёрно-белые листы, потом цветные. Шрифт Dela Gothic One — свободный (OFL), лежит в _tools/fonts.
# Запуск: python3 _tools/cardsjoke.py  →  print/hitstar-rus-koloda-9.pdf
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cards80 import *
import html,re
from PIL import ImageFont
S9=sorted(json.load(open(ROOT+'/data/songs-9.json'))['songs'],key=lambda s:s['card'])
CY='U+0400-052F,U+2116';LA='U+0000-00FF,U+2013-201E'
JF=''.join(f'@font-face{{font-family:dela;src:url(data:font/woff2;base64,{base64.b64encode(open(f"{ROOT}/_tools/fonts/dela-{u}.woff2","rb").read()).decode()}) format("woff2");unicode-range:{r}}}' for u,r in(('cyrillic',CY),('latin',LA)))
K='#1d1a1a';S='#f4c39a';SD='#e09f74'
def o(c,w=5): return f'fill="{c}" stroke="{K}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'
def ln(d,w=5,c=K): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def head(eyes='',mouth='',nose=1,skin=S):
  h=f'<path d="M100 175V205Q120 218 142 205V175z" {o(skin)}/><ellipse cx="57" cy="122" rx="14" ry="19" {o(skin)}/><ellipse cx="183" cy="122" rx="14" ry="19" {o(skin)}/>'
  h+=f'<path d="M62 100Q62 50 120 50T178 100Q182 140 166 166Q148 192 120 192T74 166Q58 140 62 100z" {o(skin)}/><ellipse cx="82" cy="146" rx="13" ry="8" fill="#ee8a72" opacity=".6"/><ellipse cx="160" cy="146" rx="13" ry="8" fill="#ee8a72" opacity=".6"/>'
  h+=eyes or f'<ellipse cx="98" cy="108" rx="15" ry="18" {o("#fff",4)}/><ellipse cx="142" cy="108" rx="15" ry="18" {o("#fff",4)}/><circle cx="93" cy="111" r="6" fill="{K}"/><circle cx="137" cy="111" r="6" fill="{K}"/>'
  h+=mouth or f'<path d="M90 156Q120 170 152 154Q148 184 120 184T90 156z" {o("#8d1f24",4)}/><path d="M97 160Q120 170 146 158L144 166Q120 174 99 168z" fill="#fff"/>'
  if nose: h+=f'<path d="M116 108Q100 130 100 138Q102 152 120 152T142 138Q141 130 126 110" {o("#f0a988" if skin==S else SD,4.500)}/><path d="M108 134q3 -7 9 -9" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round" opacity=".8"/>'
  return h
def brow(a='M80 84Q96 72 112 82',b='M130 82Q146 72 162 84',w=9,c=K): return ln(a,w,c)+ln(b,w,c)
hand=lambda x,y,r=17:f'<circle cx="{x}" cy="{y}" r="{r}" {o(S)}/>'
def konf():
  b=f'<path d="M20 372Q22 232 74 212L120 200L168 212Q218 232 222 372z" {o("#26262e")}/><path d="M92 206L120 330L150 206Q120 222 92 206z" {o("#fff")}/><path d="M84 212L66 262L92 268L120 340L150 268L176 262L160 212L120 336z" {o("#3d3d49",4)}/>'
  b+=head(eyes=f'<ellipse cx="98" cy="110" rx="15" ry="16" {o("#fff",4)}/><ellipse cx="142" cy="110" rx="15" ry="16" {o("#fff",4)}/><circle cx="96" cy="112" r="6" fill="{K}"/><circle cx="140" cy="112" r="6" fill="{K}"/><circle cx="142" cy="110" r="22" fill="none" stroke="#d9a62e" stroke-width="5"/>'+ln('M160 124Q176 170 158 230',3,'#d9a62e'))
  b+=f'<path d="M118 154Q96 142 84 156Q100 166 118 158zM122 154Q144 142 156 156Q140 166 122 158z" fill="{K}"/>'
  b+=f'<path d="M62 98Q58 44 120 42T178 98Q170 66 124 62Q122 54 118 62Q70 66 62 98z" fill="{K}" stroke="{K}" stroke-width="5" stroke-linejoin="round"/>'+brow('M80 86Q96 74 112 84','M130 76Q146 64 164 76',7)
  b+=f'<path d="M118 214L86 198V234zM122 214L154 198V234z" {o("#d92f2b")}/><circle cx="120" cy="215" r="9" {o("#d92f2b")}/>'
  b+=f'<path d="M10 372V262" stroke="{K}" stroke-width="7"/><rect x="-10" y="212" width="40" height="54" rx="18" {o("#c9ced3")}/>'+ln('M-8 230H28M-8 243H28',3)+f'<path d="M34 372Q34 300 24 292" stroke="{K}" stroke-width="5" fill="none"/>'+hand(14,300)
  b+=f'<path d="M160 268l22 -6v12z" fill="#fff" stroke="{K}" stroke-width="3"/>';return b
def stil():
  b=f'<path d="M14 372Q14 236 70 212L120 202L170 212Q228 236 228 372z" {o("#f2b632")}/>'
  for i,(x,y) in enumerate([(40,262),(66,246),(34,306),(62,300),(48,342),(196,262),(176,240),(206,306),(180,302),(196,344),(76,344),(168,344)]): b+=f'<circle cx="{x}" cy="{y}" r="8" fill="{"#d7372f" if i%2 else "#23807a"}"/>'
  b+=f'<path d="M94 208L120 300L148 208z" {o("#fff")}/><path d="M86 208L70 256L96 262L120 342L146 262L172 256L156 208L120 320z" {o("#23807a",4.500)}/>'
  b+=f'<path d="M110 216H132L128 232L144 316L120 350L98 316L114 232z" {o("#d7372f",4)}/><path d="M121 312V270M121 270q-14 -10 -18 4M121 270q14 -10 18 4M121 270q-10 -20 -16 -10M121 270q10 -20 16 -10" stroke="#ffe27a" stroke-width="4" fill="none" stroke-linecap="round"/>'
  b+=head(eyes=f'<path d="M72 96H114L110 120Q92 130 78 118zM126 96H170L162 118Q148 130 130 120z" {o("#26262e")}/><path d="M112 102H128" stroke="{K}" stroke-width="6"/><path d="M84 104l12 10M138 104l12 10" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".75"/>',mouth=ln('M94 164Q126 182 152 152',6))
  b+=f'<path d="M64 112Q50 66 70 42Q60 14 96 14Q116 -14 160 -2Q206 0 204 38Q200 62 176 66Q182 84 178 112Q168 84 160 74Q120 84 92 70Q72 82 64 112z" {o("#5a2f16")}/>'+ln('M88 42Q116 14 166 22M102 56Q136 36 182 40',5,'#a35e2c')
  b+=f'<path d="M60 100V140H72V104zM180 100V140H168V104z" fill="#5a2f16"/>'
  b+=f'<path d="M20 372Q4 312 26 296L48 316Q42 340 58 372z" {o("#f2b632")}/>'+hand(36,296)+ln('M44 284L58 264',10,K)+ln('M44 284L58 264',5,S);return b
def dach():
  b=f'<path d="M28 372Q26 236 78 214L120 206L164 214Q214 236 214 372z" {o(S)}/><path d="M58 372Q60 262 82 212L98 210Q120 252 144 210L160 212Q184 262 186 372z" {o("#fff")}/>'+ln('M78 264H166M70 292H174M64 320H180M62 348H182',7,'#3f7fbf')
  b+=ln('M108 226l4 8M120 228v9M132 226l-4 8',3)
  b+=head(eyes=f'<ellipse cx="98" cy="112" rx="15" ry="13" {o("#fff",4)}/><ellipse cx="142" cy="112" rx="15" ry="13" {o("#fff",4)}/><circle cx="90" cy="113" r="6" fill="{K}"/><circle cx="134" cy="113" r="6" fill="{K}"/><path d="M82 108Q98 96 114 108M126 108Q142 96 158 108" {o(SD,4)}/>',mouth=f'<path d="M96 162Q120 176 148 160" fill="none" stroke="{K}" stroke-width="5" stroke-linecap="round"/><path d="M144 162l26 8" stroke="{K}" stroke-width="9" stroke-linecap="round"/><path d="M145 162l24 7" stroke="#fff" stroke-width="4"/>')
  b+=''.join(f'<path d="M{x} {y}v4" stroke="{SD}" stroke-width="3.500" stroke-linecap="round"/>' for x,y in[(84,166),(94,174),(106,180),(120,183),(134,181),(148,174),(158,166)])
  b+=brow('M82 92Q96 84 112 92','M130 92Q146 84 160 92',10,'#7d7d7d')
  b+=f'<path d="M36 78L120 -4L206 78Q120 58 36 78z" {o("#efe8d6")}/><path d="M36 78Q120 58 206 78L198 92Q120 74 44 92z" {o("#ddd3bb")}/><path d="M120 -4V62" stroke="{K}" stroke-width="3"/>'+ln('M84 50H108M78 58H108M96 40H110M132 40H148M132 50H160M132 58H166',3.5,'#8a8272')
  b+=f'<path d="M-14 312H50L42 372H-6z" {o("#4fa35a")}/><path d="M-14 322L-46 288" stroke="{K}" stroke-width="13" stroke-linecap="round"/><path d="M-14 322L-44 290" stroke="#4fa35a" stroke-width="5" stroke-linecap="round"/><path d="M-56 296L-36 274" stroke="{K}" stroke-width="11" stroke-linecap="round"/>'+ln('M-4 312Q18 276 42 312',7)+hand(20,294)+''.join(f'<path d="M{x} {y}q-6 9 0 13q7 -4 0 -13z" fill="#4aa3df" stroke="{K}" stroke-width="2"/>' for x,y in[(-60,308),(-50,326),(-66,336)]);return b
def queue():
  b=f'<path d="M20 372Q20 238 72 214L120 204L170 214Q222 238 222 372z" {o("#7a5a3c")}/><path d="M120 214V372" stroke="{K}" stroke-width="4"/>'+''.join(f'<circle cx="138" cy="{y}" r="6" {o("#e8d6a8",3)}/>' for y in(286,326))+f'<path d="M78 212L120 262L164 212L178 226L122 286L64 226z" {o("#c0392f")}/>'
  b+=head(eyes=f'<circle cx="96" cy="110" r="22" {o("#fff")}/><circle cx="146" cy="110" r="22" {o("#fff")}/><path d="M118 108H124M74 106L60 100M168 106L182 100" stroke="{K}" stroke-width="5"/><circle cx="102" cy="112" r="7" fill="{K}"/><circle cx="140" cy="112" r="7" fill="{K}"/>')
  b+=brow('M76 80Q94 66 114 78','M130 78Q148 66 168 80',7,'#6b4527')
  b+=f'<path d="M50 78Q46 22 120 20T192 78Q120 58 50 78z" {o("#5b6f8a")}/><path d="M44 80Q120 54 198 80Q200 94 190 98Q120 72 52 98Q42 94 44 80z" {o("#41536b")}/><circle cx="120" cy="20" r="11" {o("#d9a62e")}/>'
  P=[(58,232),(66,266),(88,292),(120,302),(152,292),(176,266),(184,232)]
  b+=ln('M52 214Q58 300 120 304T190 214',4,'#8a6a3c')+''.join(f'<g transform="translate({x} {y}) rotate({(i-3)*-14})"><rect x="-15" y="-17" width="30" height="34" rx="5" {o("#f3ead9",4)}/><ellipse cx="0" cy="-15" rx="15" ry="6" {o("#fff",3.500)}/><ellipse cx="0" cy="-15" rx="5" ry="2.500" fill="{K}"/></g>' for i,(x,y) in enumerate(P))
  return b
def novyj():
  b=f'<path d="M4 372Q4 234 68 210L120 200L174 210Q238 234 238 372z" {o("#b3174a")}/><path d="M88 208L120 320L154 208z" {o(K)}/><path d="M78 208L58 262L88 270L120 356L152 270L184 262L164 208L120 334z" {o("#cf2a60",4.500)}/>'
  b+=f'<path d="M86 210Q88 284 120 290T156 210" fill="none" stroke="{K}" stroke-width="15"/><path d="M86 210Q88 284 120 290T156 210" fill="none" stroke="#ffc936" stroke-width="8" stroke-dasharray="11 3"/><circle cx="120" cy="298" r="17" {o("#ffc936",4.500)}/><path d="M113 300q-2 -10 7 -8t6 10q-6 5 -13 -2z" fill="{K}"/>'
  b+=head(eyes=f'<ellipse cx="98" cy="112" rx="13" ry="10" {o("#fff",4)}/><ellipse cx="142" cy="112" rx="13" ry="10" {o("#fff",4)}/><circle cx="98" cy="113" r="5.500" fill="{K}"/><circle cx="142" cy="113" r="5.500" fill="{K}"/>',mouth=f'<path d="M92 160Q122 172 150 158Q146 180 120 180T92 160z" {o("#8d1f24",4)}/><path d="M98 163Q122 171 144 162L143 169Q120 176 100 169z" fill="#fff"/><path d="M126 167l9 -2v7l-9 1z" fill="#ffc936"/>')
  b+=brow('M80 90L114 98','M128 98L162 90',10)+f'<path d="M62 100Q58 46 120 44T178 100Q176 78 160 70Q120 58 82 70Q64 78 62 100z" {o("#6f5138")}/>'+''.join(f'<path d="M{x} 56v8" stroke="{K}" stroke-width="3" stroke-linecap="round"/>' for x in range(84,160,12))
  b+=f'<path d="M198 372Q250 300 222 210L196 214Q206 270 172 330z" {o("#cf2a60")}/><g transform="rotate(8 200 130)"><rect x="188" y="84" width="32" height="92" rx="7" {o("#2d3038")}/><path d="M212 84V34" stroke="{K}" stroke-width="8" stroke-linecap="round"/><rect x="194" y="94" width="20" height="14" fill="#9fd08a"/></g>'+hand(206,176,20)+f'<rect x="196" y="186" width="22" height="9" rx="4" {o("#ffc936",3)}/>';return b
def blog():
  b=f'<path d="M22 372Q22 240 74 216L120 206L168 216Q218 240 220 372z" {o("#7c4dff")}/><path d="M84 210Q80 250 120 252T158 210Q176 222 166 246Q150 272 120 272T74 246Q66 222 84 210z" {o("#6236e0")}/>'+ln('M104 268V306M138 268V306',4,'#fff')
  b+=f'<path d="M100 330Q120 310 142 330L120 354z" fill="#ffd84a" stroke="{K}" stroke-width="4"/>'
  b+=head(mouth=f'<path d="M62 118Q62 176 84 194Q120 222 158 194Q180 176 178 118Q172 146 150 146Q120 136 92 146Q68 146 62 118z" {o("#7a4320")}/><path d="M96 162Q120 156 146 162Q142 184 120 184T96 162z" {o("#8d1f24",4)}/><path d="M100 164Q120 159 142 164V170Q120 166 101 171z" fill="#fff"/>')
  b+=brow('M80 82Q96 66 112 80','M130 76Q146 60 162 74',8,'#5a2f16')
  b+=f'<path d="M60 96Q44 34 120 32T182 96Q120 74 60 96z" {o("#ff6b4a")}/><path d="M56 98Q120 70 186 98L182 112Q120 88 60 112z" {o("#e24a2c")}/><path d="M56 100Q42 78 48 66M190 100Q196 78 190 66" fill="none" stroke="{K}" stroke-width="0"/><rect x="42" y="100" width="26" height="44" rx="12" {o("#22c1c3")}/><rect x="172" y="100" width="26" height="44" rx="12" {o("#22c1c3")}/><path d="M54 102Q52 14 120 14T186 102" fill="none" stroke="{K}" stroke-width="13"/><path d="M54 102Q52 14 120 14T186 102" fill="none" stroke="#22c1c3" stroke-width="5"/>'
  b+=f'<path d="M36 372Q20 330 0 300" fill="none" stroke="{K}" stroke-width="40" stroke-linecap="round"/><path d="M36 372Q20 330 0 300" fill="none" stroke="#7c4dff" stroke-width="30" stroke-linecap="round"/>'+ln('M-2 296L-18 262',8)+f'<g transform="translate(-2 38) rotate(-14 -26 200)"><rect x="-50" y="150" width="46" height="84" rx="8" {o("#25262e")}/><rect x="-44" y="160" width="34" height="62" fill="#8be0ff"/><path d="M-27 206q-16 -14 -10 -22q6 -6 10 2q4 -8 10 -2q6 8 -10 22z" fill="#ff3d5e"/></g>'+hand(-2,296);return b
def glam():
  b=f'<path d="M64 100Q30 190 48 262Q84 282 120 262Q156 282 192 262Q212 190 176 100z" {o("#f7d774")}/>'
  b+=f'<path d="M30 372Q30 244 82 216L120 208L160 216Q210 244 210 372z" {o("#ff5fa2")}/><path d="M86 214Q96 250 120 250T156 214L146 206H96z" {o(S)}/><path d="M62 232Q120 300 180 232L172 220Q120 272 70 220z" {o("#fff")}/>'
  b+=f'<path d="M100 262h40" stroke="{K}" stroke-width="0"/>'+''.join(f'<path d="M{x} {y}l4 9 9 4 -9 4 -4 9 -4 -9 -9 -4 9 -4z" fill="#ffe27a"/>' for x,y in((92,300),(142,318),(112,340)))
  b+=head(eyes=f'<path d="M66 88Q92 76 116 92Q120 126 94 132Q66 130 66 88zM124 92Q148 76 174 88Q176 130 148 132Q122 126 124 92z" {o("#5a2a4a")}/><path d="M78 98l14 -4M136 98l14 -4" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".8"/>',mouth=f'<path d="M92 160Q106 150 120 157Q134 150 150 160Q138 180 120 180T92 160z" {o("#e2264d",4)}/><path d="M98 162Q120 168 144 162" stroke="{K}" stroke-width="3" fill="none"/>')
  b+=f'<path d="M58 118Q50 34 120 34T184 118Q178 82 150 66Q112 92 72 78Q62 96 58 118z" {o("#f7d774")}/>'+ln('M92 52Q112 70 146 62M74 74Q70 88 66 100',4,'#d9ab3a')
  b+=f'<circle cx="54" cy="150" r="9" {o("#fff",4)}/><circle cx="187" cy="150" r="9" {o("#fff",4)}/>'
  b+=f'<path d="M210 372Q246 306 216 226L190 230Q206 286 180 334z" {o("#ff86b8")}/><g transform="rotate(10 204 150)"><rect x="190" y="150" width="30" height="42" rx="6" {o("#c9ced3")}/><path d="M190 150L178 108H208L220 150z" {o("#e8ecef")}/><path d="M188 142L180 116H205L212 142z" fill="#8be0ff"/></g>'+hand(204,196,18)
  # собачка в сумочке
  b+=f'<path d="M-34 316H44L36 372H-26z" {o("#7c4dff")}/><path d="M-20 318Q4 262 30 318" fill="none" stroke="{K}" stroke-width="7"/><path d="M-20 300L-30 268L-8 282zM22 300L32 268L10 282z" {o("#8a5a34")}/><ellipse cx="1" cy="300" rx="25" ry="23" {o("#b9814f")}/><circle cx="-8" cy="296" r="4.500" fill="{K}"/><circle cx="10" cy="296" r="4.500" fill="{K}"/><ellipse cx="1" cy="306" rx="6" ry="4.500" fill="{K}"/><path d="M-5 313Q1 318 7 313" fill="none" stroke="{K}" stroke-width="3" stroke-linecap="round"/><path d="M-2 280l-9 -7v13zM2 280l9 -7v13z" fill="#ff3d5e" stroke="{K}" stroke-width="2.500"/>'
  return b
ER=[(konf,'#f0d9a6','#c4342b','#e6c583'),(stil,'#8fd3c8','#d7372f','#76c2b6'),(dach,'#bfe08a','#2e7d43','#a9d06f'),(queue,'#f6cf66','#b5332a','#eebf48'),(novyj,'#9fc4ee','#b3174a','#86b1e2'),(glam,'#ffb3cf','#c2186b','#ff9cc0'),(blog,'#a4e4df','#6236e0','#87d6d0')]
def era9(y): return 0 if y<1950 else 1 if y<1970 else 2 if y<1980 else 3 if y<1990 else 4 if y<=2000 else 5 if y<=2010 else 6
def rays(c,x=520,y=480): return ''.join(f'<path d="M{x} {y}L{x+1200*math.cos(a):.0f} {y+1200*math.sin(a):.0f}L{x+1200*math.cos(a+.13):.0f} {y+1200*math.sin(a+.13):.0f}z" fill="{c}"/>' for a in[i*math.pi/12 for i in range(24)])
def stamp(x,y,r,c,s=1): return f'<g transform="translate({x} {y}) rotate({r}) scale({s})" opacity=".9"><rect x="-122" y="-41" width="244" height="82" rx="10" fill="none" stroke="{c}" stroke-width="6"/><rect x="-113" y="-32" width="226" height="64" rx="5" fill="none" stroke="{c}" stroke-width="2.500"/><text y="-4" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="27" letter-spacing="3" fill="{c}">ПРОВЕРЕНО:</text><text y="25" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="29" letter-spacing="5" fill="{c}">СМЕШНО</text></g>'
def lum(h):
  h=h if len(h)==6 else ''.join(c*2 for c in h);r,g,b=[(int(h[i:i+2],16)/255)**2.2 for i in(0,2,4)];return .2126*r+.7152*g+.0722*b
def bw(t):
  """Чёрно-белый вариант рисунка: светлое — белое, тёмное и контуры — чёрные."""
  t=re.sub(r'<ellipse[^>]*opacity=".6"/>','',t)
  t=re.sub(r'fill="#([0-9a-fA-F]{3,6})"',lambda m:'fill="#000"' if lum(m[1])<.1 else 'fill="#fff"',t)
  return re.sub(r'stroke="#([0-9a-fA-F]{3,6})"',lambda m:'stroke="#fff"' if lum(m[1])>.95 else 'stroke="#000"',t)
_O=ImageFont.truetype(subprocess.check_output(['fc-match','-f','%{file}','Oswald']).decode(),200);_O.set_variation_by_axes([700])
def pw(t): return _O.getlength(t)/200
def wrap(t,z,w):
  # переносим по пробелам и после дефиса («Борька-|бабник»)
  L=['']
  for q in re.findall(r'[^ -]+-?|[^ ]+| ',t):
    if q==' ': L[-1]+=' ' if L[-1] else ''
    elif L[-1].strip() and pw(L[-1]+q)*z>w: L[-1]=L[-1].rstrip();L.append(q)
    else: L[-1]+=q
  return L
MZ=[99,99]
def fit(t,w,h,a,b):
  for z in range(a,b-1,-1):
    L=wrap(t,z,w)
    if len(L)*z*1.1<=h and max(pw(l) for l in L)*z<=w: return z
  raise SystemExit('не помещается: '+t)
def jback(s,col):
  f,bg,ac,ry=ER[era9(s['year'])];n=f'{s["card"]}{col}';fz=fit('«'+s['title']+'»',332,156,66,30);fa=min(46,int(596/(pw(s['artist'].upper())+.02*len(s['artist']))));MZ[0]=min(MZ[0],fz);MZ[1]=min(MZ[1],fa);TL='<br>'.join(html.escape(l) for l in wrap('«'+s['title']+'»',fz,332))
  hero=f'<g transform="translate(414 324) scale(.93)">{f()}</g>'
  top=f'<rect width="660" height="660" fill="{bg}"/>{rays(ry)}<rect width="660" height="84" fill="{ac}"/><rect y="84" width="660" height="5" fill="{K}"/>' if col else '<rect y="84" width="660" height="5" fill="#000"/>'
  svg=f'<svg viewBox="0 0 660 660"><rect width="660" height="660" fill="{"#fffaf0" if col else "#fff"}"/><clipPath id="c{n}"><rect x="16" y="16" width="628" height="628" rx="16"/></clipPath><g clip-path="url(#c{n})">{top}{hero if col else bw(hero)}</g>'
  svg+=f'<path d="M52 320H372Q392 320 392 340V360L424 384L392 396V472Q392 492 372 492H52Q32 492 32 472V340Q32 320 52 320z" {o("#fff",6)}/>{stamp(176,570,-6,"#c4231f" if col else "#000",1.1)}<rect x="16" y="16" width="628" height="628" rx="16" fill="none" stroke="{K if col else "#000"}" stroke-width="6"/></svg>'
  return f'<div class="c" style="background:{"#fffaf0" if col else "#fff"}"><div class="p j{"" if col else " b0"}">{svg}<div class="m" style="left:32px;top:22px">ХОХМА</div><div class="n">№ {s["card"]} · цена: 1 улыбка</div>{f'<div class="yr ys">{s["year"]}</div>' if col else ""}<div class="yr" style="color:{ac if col else "#000"}">{s["year"]}</div><div class="t a" style="font-size:{fa}px"><span>{html.escape(s["artist"])}</span></div><div class="t b" style="font-size:{fz}px"><span>{TL}</span></div></div></div>'
def face(x,y,k=1): return f'<g transform="translate({x} {y}) scale({k})"><path d="M-62 -18Q-66 -78 0 -80T62 -18Q70 40 40 66Q0 92 -40 66Q-70 40 -62 -18z" {o("#f4c39a",6)}/><path d="M-50 -26Q-28 -50 -10 -24M10 -24Q28 -50 50 -26" fill="none" stroke="{K}" stroke-width="8" stroke-linecap="round"/><path d="M-46 18Q0 34 48 16Q44 66 0 66T-46 18z" {o("#8d1f24",5)}/><path d="M-38 25Q0 36 40 23L37 36Q0 46 -34 38z" fill="#fff"/><path d="M-8 52Q6 38 22 54Q8 66 -8 52z" fill="#ee6d6d"/><path d="M-4 -22Q-22 2 -20 10Q-16 24 2 24T24 8Q22 0 8 -20" {o("#f0a988",5)}/><path d="M-66 0q-16 14 -8 24q12 4 14 -8zM66 0q16 14 8 24q-12 4 -14 -8z" {o("#6cc4f2",3.500)}/><path d="M-60 -34Q-44 -100 6 -92Q62 -96 60 -34Q44 -66 20 -62Q-20 -58 -34 -66Q-54 -56 -60 -34z" {o("#d97a22",6)}/></g>'
def jfront(s,col):
  n=f'f{s["card"]}{col}';top=f'<rect width="660" height="660" fill="#ffd23f"/>{rays("#ffc51f")}<rect width="660" height="128" fill="#d7302a"/>' if col else ''
  svg=f'<svg viewBox="0 0 660 660"><rect width="660" height="660" fill="{"#fffaf0" if col else "#fff"}"/><clipPath id="{n}"><rect x="16" y="16" width="628" height="628" rx="16"/></clipPath><g clip-path="url(#{n})">{top}<rect y="128" width="660" height="6" fill="{K if col else "#000"}"/></g><rect x="32" y="152" width="418" height="418" {o("#fff",6)}/>{face(546,262,.94) if col else bw(face(546,262,.94))}<rect x="16" y="16" width="628" height="628" rx="16" fill="none" stroke="{K if col else "#000"}" stroke-width="6"/></svg>'
  return f'<div class="c" style="background:{"#fffaf0" if col else "#fff"}"><div class="p j{"" if col else " b0"}">{svg}<div class="m" style="left:34px;top:26px;font-size:80px">ХОХМА</div><div class="n" style="top:44px;font-size:23px;line-height:1.35;text-align:right">HITSTAR RUS<br>журнал песен</div><div style="position:absolute;left:56px;top:176px;width:370px;height:370px">{qr(s["code"],37).replace("37mm","370px")}</div><div class="t" style="left:462px;top:372px;width:170px;height:196px;font-weight:700;font-size:33px;line-height:1.2"><span>Угадай год<br>и не<br>засмейся</span></div><div class="t" style="left:30px;top:584px;width:600px;height:46px;font-weight:600;font-size:29px;letter-spacing:.06em"><span>БЕЗ МАТА · С ПРИПЕВОМ · ДЛЯ ВСЕЙ СЕМЬИ</span></div></div></div>'
JCSS='.j{position:absolute;left:0;top:0;width:660px;height:660px;zoom:.3779528;font-family:Oswald;color:#000;overflow:hidden}.j>svg{position:absolute;inset:0;width:660px;height:660px}.j .t{position:absolute;text-align:center;line-height:1.1;display:flex;align-items:center;justify-content:center}.j .m{position:absolute;font-family:dela;font-size:46px;line-height:1.25;color:#fff;letter-spacing:.02em;text-shadow:4px 4px 0 #1d1a1a;white-space:nowrap}.j .n{position:absolute;right:36px;top:37px;color:#fff;font-weight:600;font-size:24px;letter-spacing:.03em}.j .yr{position:absolute;left:0;width:660px;text-align:center;top:92px;font-family:dela;font-size:138px;line-height:1.12;-webkit-text-stroke:14px #fff;paint-order:stroke fill;text-shadow:none}.j .a{left:30px;top:250px;width:600px;height:58px;font-weight:700;text-transform:uppercase;letter-spacing:.02em;white-space:nowrap}.j .b{white-space:nowrap;left:44px;top:326px;width:336px;height:160px;font-weight:700}.j .ys{color:#1d1a1a;-webkit-text-stroke-color:#1d1a1a;transform:translate(5px,6px)}.b0 .m{color:#000;text-shadow:none}.b0 .n{color:#000}.b0 .yr{-webkit-text-stroke:0}'
CHKJ="""()=>{const o=[];document.querySelectorAll('.j .t>span').forEach(e=>{const r=document.createRange();r.selectNodeContents(e);const a=r.getBoundingClientRect(),b=e.closest('.t').getBoundingClientRect(),k=e.closest('.c').getBoundingClientRect().width/660;if(a.width>b.width+2*k||a.height>b.height+30*k)o.push(e.textContent+' '+(a.width/k|0)+'x'+(a.height/k|0)+' в '+(b.width/k|0)+'x'+(b.height/k|0))});return [...new Set(o)]}"""
DP='@page{size:210mm 297mm;margin:0}section{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always;background:#fff}section:last-child{page-break-after:auto}section>i{position:absolute;background:#555}.lb{position:absolute;left:20mm;top:5.5mm;font:400 2.6mm Oswald;color:#666;letter-spacing:.3mm}.neon .c{border-radius:0}'
def sheet9(cards,front_,col,n,tot):
  cells=bg=m=''
  if col:
    rows=(len(cards)+2)//3
    bg=f'<div style="position:absolute;left:{GX-BL}mm;top:{GY-BL}mm;width:{3*CARD+2*BL}mm;height:{rows*CARD+2*BL}mm;background:#fffaf0"></div>'
  for i,s in enumerate(cards):
    r,c=divmod(i,3); c=c if front_ else 2-c   # оборот зеркально: переворот по длинному краю
    cells+=f'<div style="position:absolute;left:{GX+c*CARD}mm;top:{GY+r*CARD}mm">{(jfront if front_ else jback)(s,col)}</div>'
  for i in range(4):
    x=GX+i*CARD
    for t in (GY-BL-5,GY+4*CARD+BL+1): m+=f'<i style="left:{x-.1}mm;top:{t}mm;width:.2mm;height:4mm"></i>'
  for i in range(5):
    y=GY+i*CARD
    for l in (.5,207): m+=f'<i style="top:{y-.1}mm;left:{l}mm;height:.2mm;width:2.5mm"></i>'
  return f'<section class="{"neon" if col else "bw"}">{bg}{cells}{m}<div class="lb">HITSTAR RUS · Хохма · {"цветные" if col else "чёрно-белые"} · лист {n} из {tot} · {"Лицо" if front_ else "Оборот"}</div></section>'
async def main9():
  P=[S9[i:i+12] for i in range(0,len(S9),12)]
  h=''.join(sheet9(c,f,col,i+1,len(P)) for col in (0,1) for i,c in enumerate(P) for f in (True,False))
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=await b.new_page(viewport={'width':900,'height':1200})
    await pg.set_content(f'<!doctype html><html lang="ru"><meta charset="utf-8"><title>Hitstar RUS — Хохма</title><style>{JF+CSS+JCSS+DP}</style><body>{h}</body></html>',timeout=120000)
    await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(1500);print('не влезло:',await pg.evaluate(CHKJ),'самые мелкие, мм: название',MZ[0]/10,'исполнитель',MZ[1]/10)
    await pg.pdf(path=ROOT+'/print/hitstar-rus-koloda-9.pdf',width='210mm',height='297mm',print_background=True,prefer_css_page_size=True);await b.close()
if __name__=='__main__': asyncio.run(main9())
