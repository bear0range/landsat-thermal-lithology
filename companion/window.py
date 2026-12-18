"""Synthetic finite experiment. No files, packages or coordinates needed."""
from math import exp,log,fsum
from itertools import permutations,combinations
import json
def prob(x,r):
 z=[x+.8*r,-x+.3*x*r,.7-.4*r]
 w=list(map(exp,z))
 return [a/sum(w) for a in w]
n=5
Y=[0,1,2,1,2]
F=[.4,.1,-.5,.2,-.6]
R=[1.2,-1.3,-.8,.2,-.2]
N=range(n)
P=[[prob(x,r) for r in R] for x in F]
E=[(i,j) for i,j in combinations(N,2) if Y[i]!=Y[j]]
def evaluate(mat):
 terms=dict(T=0.,U=0.,Q=0.,W=0.,H=0.,like=0.)
 for i,j in combinations(N,2):
  a,b=Y[i],Y[j]
  def change(k,l):return [log(m/v) for m,v in zip(mat[k][k],mat[k][l])]
  d,e=change(i,j),change(j,i)
  G=d[a]+e[b];T=.5*(d[a]-e[a]-d[b]+e[b])
  terms['T']+=T;terms['U']+=G-T
  if a==b:terms['like']+=G;continue
  for k,l,t in [(i,j,a),(j,i,b)]:
   def parts(u):
    s=u[a]+u[b]
    return log(s),log(u[t]/s),.5*log(u[a]*u[b]/s**2)
   for h,x,z in zip(('Q','H','W'),parts(mat[k][k]),parts(mat[k][l])):terms[h]+=x-z
 terms={k:v/n**2 for k,v in terms.items()}
 def draw(seq):
  p=[mat[i][seq[i]] for i in N]
  score=fsum(log(p[i][Y[i]]) for i in N)/n
  def sign(i,j):
   a,b=Y[i],Y[j];s=log(p[i][a]/p[i][b])-log(p[j][a]/p[j][b])
   return .5 if abs(s)<=1e-10 else float(s>0)
  rank=fsum(sign(i,j) for i,j in E)/len(E)
  visits=set(sorted(N,key=lambda i:(-p[i][2],i))[:2])
  return score,rank,sum(Y[i]==2 for i in visits),visits
 obs=draw(N);ds=[draw(pi) for pi in permutations(N)]
 for j,k in enumerate(('G','Place','hitGain')):terms[k]=obs[j]-fsum(d[j] for d in ds)/len(ds)
 terms['hits']=obs[2];terms['order']=obs[1]
 terms['J']=fsum(len(d[3]&obs[3])/len(d[3]|obs[3]) for d in ds)/len(ds)
 t=terms
 assert max(abs(t['G']-t['T']-t['U']),abs(t['H']-t['T']-t['W']),abs(t['G']-t['like']-t['Q']-t['H']))<1e-12
 return terms
v=evaluate(P)
def shift(p):
 u=[p[0],p[1],p[2]*2];return [x/sum(u) for x in u]
assert abs(v['T']-evaluate([[shift(p) for p in r] for r in P])['T'])<1e-12
assert evaluate([[prob(x,sum(R)/n)]*n for x in F])['J']==1
print(json.dumps({k:round(x,10) for k,x in v.items()},sort_keys=True,indent=2))

