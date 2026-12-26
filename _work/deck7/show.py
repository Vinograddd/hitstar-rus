import re
L=open('_work/deck7/list.txt').read().split('\n');C=dict(m.groups() for l in open('_work/deck7/check.txt',errors='replace') if (m:=re.match(r'YT (\S+) (.*)',l)))
for l in open('_work/deck7/yt.txt'):
  n,*i=l.split();print(n,L[int(n)-1]);[print('   ',x,C.get(x,'???')[:110]) for x in i]
