import os
p=os.listdir('/input')[0]
t=open('/input/'+p).read().split();i=1
f=open('/output/'+p[:-2]+'out','w')
while t[i:]:
 r,c=map(int,t[i:i+2]);i+=2;w=c+1
 g='#'*w+'#'.join(t[i:i+r])+'#'*w;i+=r
 q=v={g.index('S')};e=g.index('E');a=0
 while q and{e}-q:
  v|=(q:={x+d for x in q for d in(1,-1,w,-w)if g[x+d]>'#'}-v);a+=1
 print(a*(e in q)or-1,file=f)
