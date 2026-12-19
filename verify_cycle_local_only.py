from fractions import Fraction as F
from collections import Counter
from itertools import product
supports=((2,3),(1,3),(1,0),(0,3)); masks=(15,23,51,77)
base=Counter(tuple(z[0] if (m>>j)&1 else z[1] for z,m in zip(supports,masks)) for j in range(8))
end=((3,3,6,3),(2,1,1,7),(4,5,0,0))
for j in range(17):
    t=F(j,48); law={w:n*(1-3*t)/8 for w,n in base.items()}
    for w in end: law[w]=law.get(w,0)+t
    assert sum(law.values())==1
    p=[[sum(wt for w,wt in law.items() if w[v]==i) for i in range(8)] for v in range(4)]
    for v,i in product(range(4),range(8)):
        assert p[v][i]==(1-t)*F(i in supports[v],2)+t*(i==4+v)
    e=[[min(x,y) for x,y in zip(p[v],p[(v+1)%4])] for v in range(4)]
    E=list(map(sum,e))
    L=[sum(max(0,e[v-1][i]+e[v][i]-p[v][i]) for i in range(8)) for v in range(4)]
    S=[sum(max(0,p[v][i]-max(p[v-1][i],p[(v+1)%4][i])) for i in range(8)) for v in range(4)]
    assert sum(E)-2==-2*t
    assert [L[v]-S[(v+2)%4] for v in range(4)][0]==(1-3*t)/2
    assert all(L[v]<=S[(v+2)%4] for v in (1,2,3))
    for v in range(4):
        m=sum(wt for w,wt in law.items() if w[v]!=w[(v+1)%4])
        assert m==(5+t)/8
        assert m/(1-E[v])==1+(1-3*t)/(4*(1+t))
print("17 exact mixtures; local lower and coupling upper agree (5/4 to 1)")
