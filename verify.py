from itertools import product,combinations_with_replacement
def test(p):
    q=len(p[0]); f=[min(row[i] for row in p) for i in range(q)]
    b=[[row[i]-f[i] for i in range(q)] for row in p]; W=sum(b[0])
    e=[[min(b[v][i],b[(v+1)%4][i]) for i in range(q)] for v in range(4)]
    l=[[max(0,e[v-1][i]+e[v][i]-b[v][i]) for i in range(q)] for v in range(4)]
    u=[[min(e[v-1][i],e[v][i]) for i in range(q)] for v in range(4)]
    S=[sum(max(0,b[v][i]-max(b[v-1][i],b[(v+1)%4][i])) for i in range(q)) for v in range(4)]
    E,L,U=([sum(row) for row in z] for z in (e,l,u))
    a=[E[v-1]+E[v]-W for v in range(4)]
    assert a==[U[v]-S[v] for v in range(4)]
    if sum(E)>2*W or any(L[v]>S[(v+2)%4] for v in range(4)): return False
    T=[0]*4
    for v in (0,1):
        j=v+2; d=max(L[v]-U[j],a[v]); assert d<=min(U[v]-L[j],-a[j])
        T[j]=max(L[j],L[v]-d); T[v]=T[j]+d
    t=[]
    for v in range(4):
        row=l[v].copy(); r=T[v]-L[v]
        for i in range(q):
            inc=min(r,u[v][i]-row[i]); row[i]+=inc; r-=inc
        assert r==0
        t.append(row)
    P=[sum(e[v][i]-t[v][i]-t[(v+1)%4][i] for i in range(q)) for v in range(4)]
    assert sum(T)+max(P[0],P[2])+max(P[1],P[3])<=W
    for v,i in product(range(4),range(q)):
        assert e[v][i]>=t[v][i]+t[(v+1)%4][i]
        assert 0<=e[v-1][i]+e[v][i]-t[v][i]<=b[v][i]
    return True
laws=[tuple(x.count(i) for i in range(3)) for x in combinations_with_replacement(range(3),2)]
r=[test(p) for p in product(laws,repeat=4)]
assert len(r)==1296 and 0<sum(r)<len(r)
assert not test(((1,1,0),(0,1,1),(1,0,1),(1,1,0)))
assert test(((1,1,0),(0,1,1),(1,1,0),(0,1,1)))
print(len(r),sum(r),len(r)-sum(r))


def measure(p):
    q=len(p[0])
    b=[[x-min(p[j][i] for j in range(4)) for i,x in enumerate(row)] for row in p]
    m=[list(map(min,b[v],b[(v+1)%4])) for v in range(4)]
    E=list(map(sum,m))
    L=[sum(max(0,m[v-1][i]+m[v][i]-b[v][i]) for i in range(q)) for v in range(4)]
    S=[sum(max(0,b[v][i]-max(b[v-1][i],b[(v+1)%4][i])) for i in range(q)) for v in range(4)]
    return E,L,S,[sum(E)<=2*sum(b[0])]+[L[v]<=S[(v+2)%4] for v in range(4)]
p1=((3,2,0,2),(2,3,2,0),(0,2,3,2),(2,0,2,3))
assert measure(p1)==([4]*4,[1]*4,[1]*4,[False]+[True]*4)
p2=((0,0,1,1),(0,1,0,1),(1,1,0,0),(1,0,0,1))
assert measure(p2)==([1]*4,[1,0,0,0],[1,0,0,0],[True,False,True,True,True])
for v in range(4):
    flags=measure(p2[-v:]+p2[:-v])[-1]
    assert flags.count(False)==1 and not flags[1+v]
print("five exact irredundancy witnesses passed")
