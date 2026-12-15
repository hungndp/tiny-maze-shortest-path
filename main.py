import os
p,=os.listdir('/input')
_,*t=open('/input/'+p).read().split()
f=open('/output/'+p[:-2]+'out','w')
while t:
 r=int(t[0]);w=len(t[2])+1;g='#'*w+'#'.join(t[2:2+r])+'#'*w;t=t[2+r:];q=v={g.find('S')};e=g.find('E');a=0
 while{e}-q and q:v|=(q:={x+d for x in q for d in(1,-1,w,-w)if g[x+d]>'#'}-v);a+=1
 print(a*(e in q)or-1,file=f)