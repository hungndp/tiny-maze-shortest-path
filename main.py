import glob,os
def f(d):
 o='';i=1;t=d.split()
 for _ in range(int(t[0])):
  r,c=map(int,t[i:i+2]);i+=2;w=c+1
  g='#'*w+'#'.join(t[i:i+r])+'#'*w;i+=r
  q=v={g.index('S')};e=g.index('E');a=0
  while q and e not in q:
   q={y for x in q for y in(x+1,x-1,x+w,x-w)if g[y]!='#'and y not in v}
   v|=q;a+=1
  o+=f'{a*(e in q)or-1}\n'
 return o
if F:=sorted(glob.glob('/input/*.in')):
 os.makedirs('/output',exist_ok=1)
 for p in F:open('/output/'+p.split('/')[-1][:-3]+'.out','w').write(f(open(p).read()))
else:print(f(open(0).read()),end='')
