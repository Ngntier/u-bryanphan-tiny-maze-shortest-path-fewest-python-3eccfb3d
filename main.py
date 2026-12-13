import os
f,=os.listdir(d:='/input/')
a=open(d+f).read().split()[:0:-1]
p=a.pop;o=''
while a:
 r=int(p());w=int(p())+1
 g='#'*w+'#'.join(p()for _ in[0]*r)+'#'*w
 i=g.index;d={i('S'):0};q=[*d]
 for x in q:
  for y in x-1,x+1,x-w,x+w:
   if g[y]>'#'and y not in d:d[y]=d[x]+1;q+=[y]
 o+=f'{d.get(i("E"),-1)}\n'
open('/output/'+f[:-2]+'out','w').write(o)
