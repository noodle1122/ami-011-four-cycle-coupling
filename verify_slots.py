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
    Q=range(q)
    words=[]
    def blank(): return [-1]*4
    for v in range(4):
        for i in Q:
            for _ in range(t[v][i]):
                w=blank()
                for j in (v-1,v,(v+1)%4): w[j]=i
                words.append(w)
    for v in (0,1):
        def labels(j):
            return [i for i in Q for _ in range(e[j][i]-t[j][i]-t[(j+1)%4][i])]
        a0,a1=labels(v),labels(v+2)
        for k in range(max(len(a0),len(a1))):
            w=blank()
            for j,a in ((v,a0),(v+2,a1)):
                if k<len(a): w[j]=w[(j+1)%4]=a[k]
            words.append(w)
    words += [blank() for _ in range(W-len(words))]
    for v in range(4):
        spare=[i for i in Q for _ in range(b[v][i]-sum(w[v]==i for w in words))]
        empty=[w for w in words if w[v]<0]
        assert len(empty)==len(spare)
        for w,i in zip(empty,spare): w[v]=i
    for i in Q: words.extend([[i]*4 for _ in range(f[i])])
    assert len(words)==sum(p[0])
    for v,i in product(range(4),Q):
        assert sum(w[v]==i for w in words)==p[v][i]
        assert sum(w[v]==i==w[(v+1)%4] for w in words)==min(p[v][i],p[(v+1)%4][i])
    return True

laws=[tuple(x.count(i) for i in range(3)) for x in combinations_with_replacement(range(3),2)]
r=[test(p) for p in product(laws,repeat=4)]
assert len(r)==1296 and 0<sum(r)<len(r)
assert not test(((1,1,0),(0,1,1),(1,0,1),(1,1,0)))
assert test(((1,1,0),(0,1,1),(1,1,0),(0,1,1)))
print(len(r),sum(r),len(r)-sum(r))


