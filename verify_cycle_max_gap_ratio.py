from fractions import Fraction as F
from itertools import product
p=((1,1,1,2),(1,1,2,1),(1,1,0,3),(1,0,1,3))
E=tuple((v,(v+1)%4) for v in range(4))
tv=[sum(abs(a-b) for a,b in zip(p[i],p[j]))//2 for i,j in E]
f=[min(row[i] for row in p) for i in range(4)]
b=[[r[i]-f[i] for i in range(4)] for r in p]
m=[[min(a,b) for a,b in zip(b[i],b[j])] for i,j in E]
L=[sum(max(0,m[v-1][i]+m[v][i]-b[v][i]) for i in range(4)) for v in range(4)]
S=[sum(max(0,b[v][i]-max(b[v-1][i],b[(v+1)%4][i])) for i in range(4)) for v in range(4)]
assert sum(map(sum,m))-2*sum(b[0])==max(L[v]-S[(v+2)%4] for v in range(4))==1
lam=(1,2,2,2); u=((0,2,1,0),(0,2,3,0),(0,)*4,(0,)*4)
for w in product(*[[i for i,r in enumerate(row) if r] for row in p]):
    assert sum(c*(w[i]!=w[j]) for c,(i,j) in zip(lam,E))>=sum(u[v][w[v]] for v in range(4))
assert sum(sum(x*y for x,y in zip(row,pv)) for row,pv in zip(u,p))==11
assert sum(a*b for a,b in zip(lam,tv))==9
rows={'0000':9,'1112':2,'1113':2,'1133':4,'1233':1,'2112':1,'2212':4,'2232':2,'2233':2,'3233':9,'3333':9}
assert sum(rows.values())==45
for v,k in product(range(4),repeat=2):
    assert sum(n for w,n in rows.items() if w[v]==str(k))==p[v][k]*9
for t,(i,j) in zip(tv,E):
    assert sum(n for w,n in rows.items() if w[i]!=w[j])==11*t
assert F(11,9)>1+F(1,sum(tv))==F(6,5)
print('144 supported words and 11-word primal: 11/9 > 6/5',L,S)
