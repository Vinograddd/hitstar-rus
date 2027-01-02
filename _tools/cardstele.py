# Оборот «Старый телевизор» для телезаставок в колоде 2 «Кино и ТВ». Печатает колоду cardskino.py.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cardskino import *
def qq(s,l,t,w,q,x=''): return f'<div class="q" style="left:{l}mm;top:{t}mm;width:{w}mm;height:{w}mm;background:#fff;border-radius:1.6mm;display:flex;align-items:center;justify-content:center;{x}">{qr(s["code"],q)}</div>'
Nz=lambda t,m=1:fs(t,[(9,8.4),(13,7),(17,6),(99,5.4)])*m
UP='text-transform:uppercase;letter-spacing:.1mm'
def tv(col,front=False):
  W=('#8a4f28','#6b3a1b','#a8683a') if col else ('#fff','#fff','#fff');k=K if not col else '#2b150a'
  o=(f'<rect x="-3" y="-3" width="72" height="72" fill="#f2c14b"/><path d="M-3 55H69V69H-3z" fill="#d9782e"/>' if col else '')
  o+=f'<path d="M30 8L19 -1M36 8L47 -1" stroke="{"#4a4a4a" if col else K}" stroke-width=".9" stroke-linecap="round"/><circle cx="19" cy="0" r="1" fill="{k}"/><circle cx="47" cy="0" r="1" fill="{k}"/><path d="M27 9Q33 4.4 39 9z" fill="{k}"/>'
  o+=f'<path d="M12 60L9.6 67M54 60L56.4 67" stroke="{k}" stroke-width="1.8"/>'
  o+=f'<rect x="2.6" y="8" width="60.8" height="53" rx="3.4" fill="{W[0]}" stroke="{k}" stroke-width=".8"/>'
  if col: o+=''.join(f'<path d="M3.4 {y}q15 {d} 30 0t29.4 0" stroke="{W[1]}" stroke-width=".35" fill="none" opacity=".7"/>' for y,d in((10,1),(12.6,-1),(53,1),(55.6,-1),(58,1)))
  o+=f'<path d="M9 11Q33 9.2 57 11Q59.6 11.2 59.8 14Q60.8 30.5 59.8 47Q59.6 49.8 57 50Q33 51.8 9 50Q6.4 49.8 6.2 47Q5.2 30.5 6.2 14Q6.4 11.2 9 11z" fill="{"#eaf4ef" if col else "#fff"}" stroke="{"#1b0f08" if col else K}" stroke-width="{1.6 if col else 1.1}"/>'
  if col: o+='<path d="M10 13.4Q22 12.2 34 12.2Q20 17 9 27Q8.4 18 10 13.4z" fill="#fff" opacity=".75"/>'
  o+=''.join(f'<circle cx="{x}" cy="55.6" r="2.3" fill="{"#e9d7ae" if col else "#fff"}" stroke="{k}" stroke-width=".6"/><path d="M{x} 55.6l{a} {b}" stroke="{k}" stroke-width=".7" stroke-linecap="round"/>' for x,a,b in((10,0,-1.7),(16.6,1.2,-1.2)))
  o+=''.join(f'<path d="M{24+i*1.9:.1f} 53.6V57.6" stroke="{k}" stroke-width=".7" stroke-linecap="round"/>' for i in range(14))
  return o
def b1(s,col):
  i='#1d2b3a' if col else K
  return card(tv(col),tx(s['artist'].replace('«13 ','«13\u00a0').replace(' со ',' со\u00a0'),12.6,13.6,Nz(s['artist'],.92),i,700,UP,8.6)+yr2(s['year'],26.4,21.6,21,'#d6362b' if col else K,'russo-one','',48)+nn(s,'transparent','#f2e2c0' if col else K,'right:5.4mm;bottom:8.4mm;font-size:2.5mm;padding:0;'),'#f2c14b' if col else '#fff',None if col else K)
