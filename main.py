import glob
f=glob.glob('/input/*')[0];t=open(f).read().split();i=1;o=[]
for _ in[0]*int(t[0]):
 R,C=map(int,t[i:i+2]);W=C+2;g='#'*W+''.join('#'+r+'#'for r in t[i+2:i+2+R])+'#'*W;i+=2+R
 q=[g.index('S')];v={q[0]:0}
 for p in q:
  for x in p-1,p+1,p-W,p+W:
   if g[x]!='#'and x not in v:v[x]=v[p]+1;q+=[x]
 o+=[str(v.get(g.index('E'),-1))]
open('/output/'+f[7:-3]+'.out','w').write('\n'.join(o))
