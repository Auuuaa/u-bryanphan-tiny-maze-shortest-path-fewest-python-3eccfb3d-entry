from os import*;del open
i=getenv('MAKEFUN_INPUT_DIR','/input');o=getenv('MAKEFUN_OUTPUT_DIR','/output');f=listdir(i)[0]
t=iter(open(i+'/'+f).read().split());n=next;a=[]
for _ in range(int(n(t))):
 R=int(n(t));W=int(n(t))+1;g='#'*W+'#'.join(n(t)for _ in range(R))+'#'*W
 e=g.index('E');q=v={g.index('S')};d=0
 while q and e not in q:
  q={x for p in q for x in(p-1,p+1,p-W,p+W)if g[x]!='#'}-v;v|=q;d+=1
 a+=str(d if e in q else-1),
open(o+'/'+f[:-3]+'.out','w').write('\n'.join(a))
