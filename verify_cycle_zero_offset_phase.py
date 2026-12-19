from fractions import Fraction as F
count=0
for i in range(19):
    for j in range(19-i):
        a,b,c=F(i,18),F(j,18),F(18-i-j,18)
        E=min(a,b)+min(a,c)
        L=max(0,E-a)
        S=max(0,a-max(b,c))+max(0,b-a)+max(0,c-a)
        if E>F(1,2):
            assert F(1,4)<a<F(1,2) and b<F(1,2) and c<F(1,2)
        else:
            assert L<=S
        count+=1
a,b,c=F(2,5),F(3,10),F(3,10)
E=min(a,b)+min(a,c)
assert 4*E-2==F(2,5) and E-a-(a-max(b,c))==F(1,10)
# Explicit orbit mixture at this same simultaneous-positive point.
laws={}
for w,n in (((3,2,2,2),2),((3,2,3,3),2),((3,1,1,3),3),((1,1,3,3),3)):
    for k in range(4):
        w2=tuple((w[(v-k)%4]+k)%4 for v in range(4))
        laws[w2]=laws.get(w2,0)+F(n,40)
assert sum(laws.values())==1
for v in range(4):
    assert all(sum(n for w,n in laws.items() if w[v]==k)==(a,b,0,c)[(k-v)%4] for k in range(4))
    assert sum(n for w,n in laws.items() if w[v]!=w[(v+1)%4])==F(1,2)
print(count,"phase checks; simultaneous-positive exact witness passed")
