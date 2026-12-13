import os,glob
d=os.getenv
p=glob.glob(d('MAKEFUN_INPUT_DIR')+'/*')[0]
a=iter(open(p).read().split())
o=''
for _ in' '*int(next(a)):
 R,C=int(next(a)),int(next(a));w=C+1;g='#'*w+'#'.join(next(a)for _ in' '*R)+'#'*w;s,e=map(g.find,'SE');v=f={s};n=0
 while f and e not in f:
  f={q for x in f for q in(x-1,x+1,x-w,x+w)if g[q]>'#'and q not in v};v|=f;n+=1
 o+=f'{n*(e in f)or-1}\n'
open(d('MAKEFUN_OUTPUT_DIR')+'/'+p[p.rfind('/')+1:-2]+'out','w').write(o)
