import os
os.chdir(os.getenv('MAKEFUN_INPUT_DIR','/input'))
f=os.listdir()[0];a=open(f).read().split();p=1;r=''
while p<len(a):
 R,w=map(int,a[p:p+2]);w+=1;p+=2;g='#'.join(a[p:p+R])+'#'*w;p+=R;e=g.index('E');q=v={g.index('S')};n=0
 while q and e not in q:n+=1;q={j for i in q for j in(i-1,i+1,i-w,i+w)if g[j]!='#'}-v;v|=q
 r+=f'{n*(e in q)or-1}\n'
os.chdir(os.getenv('MAKEFUN_OUTPUT_DIR','/output'));open(f[:-2]+'out','w').write(r)