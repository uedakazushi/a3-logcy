"""2026-12-22 / v0.10. Necessary integer conditions in the (1,5) model."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import ceil, gcd, prod, isqrt

if not __debug__:
    raise RuntimeError("Run without -O")


def partitions(d, start=1):
    if not d:
        yield ()
    for j in range(start, d + 1):
        for rest in partitions(d - j, j):
            yield (j,) + rest


def representatives(n):
    """a_i=m_i-h n_i with min floor(a_i/n_i)=0."""
    k = len(n)
    bound = max(0, 4*(2*k-3))

    def extend(a, spread):
        i = len(a)
        if i == k:
            if min(x//j for x, j in zip(a, n)) == 0:
                yield a, spread-k+1
            return
        low = a[-1] if i and n[i-1] == n[i] else 0
        for x in range(low, n[i]+bound):
            extra = sum(abs(y*n[i]-x*n[j]) for j, y in enumerate(a))
            if spread + extra <= bound:
                yield from extend(a+(x,), spread+extra)

    yield from extend((), 0)


def candidates():
    for n in partitions(5):
        for a, excess in representatives(n):
            if sum(a) % 5 == 0 or excess < 0:
                continue
            roots = tuple(sorted(Fraction(x, j) for x, j in zip(a, n)
                                 for _ in range(j)))
            if excess and len(set(roots)) == 5:
                continue
            for p in range(2, 76):
                for h in range((2*p-sum(a))//5+1, (5*p-2*sum(a))//10+1):
                    m = tuple(x+h*j for x, j in zip(a, n))
                    q = sum(m)
                    if roots[-1]+h > p or roots[0]+h < 0 or gcd(p, *m) > 1:
                        continue
                    if (p-ceil(roots[-1]+h))*q >= p*p:
                        continue
                    if (p-ceil(p-roots[0]-h))*(5*p-q) >= p*p:
                        continue
                    mu = tuple(t+h for t in roots)
                    rho = sum(x*(p-x) for x in mu)/(p*p)
                    yield p, n, m, mu, rho


def four(p, mu):
    return any(sum(mu)-x == 2*p and all(1 <= y <= p-1
               for j,y in enumerate(mu) if j != i) for i,x in enumerate(mu))


def frames(p,n,m,rho):
    """Enumerate smooth rows and compatible nonsingular matrices."""
    z = [(j,x) for j,x in zip(n,m) if 0<x<p*j]
    n,m=zip(*z)
    k=len(n)
    h = 1/(1-rho)
    if h.denominator > 1 or any((h*x/(p*j)).denominator>1 for j,x in z): return None
    L=prod(n)*p*p//int(h)
    bA=int(h*sum(Fraction(x*x,p*p*j) for j,x in z))
    bB=int(h*sum(Fraction((p*j-x)**2,p*p*j) for j,x in z))
    h=int(h)
    rows=[]
    def add(v,total,rem,weight):
        # Residual sums of n_i*v_i, n_i*v_i^2 and m_i*v_i.
        i=len(v)
        if i==k:
            if total==rem==0 and weight==0:
                rows.append((a,b,g,v))
            return
        if not min(Fraction(x,j) for j,x in z[i:])*total<=weight<=max(Fraction(x,j) for j,x in z[i:])*total:return
        j=n[i]
        if total**2>sum(n[i:])*rem:return
        for u in range(min(total//j,isqrt(rem//j))+1):
            add(v+(u,),total-u*j,rem-u*u*j,weight-m[i]*u)
    for g in range(1,L+k):
        for a in range(g,isqrt(g*bA)+1,g):
            for b in range(g,min(isqrt(g*bB),g*(h-1)//a)+1,g):
                if gcd(a,b)!=g:continue
                add((),a+b,a*b+g,p*a)
    def rec(chosen,start):
        if len(chosen)==k:
            if abs(det(tuple(r[3] for r in chosen)))==p:yield chosen
            return
        for j in range(start,len(rows)):
            a,b,g,v=rows[j]
            for A,B,G,w in chosen:
                diff=sum(a0*x*y for a0,x,y in zip(n,v,w))-min(a*B,A*b)
                if diff and (a*B!=A*b or g==G or diff!=min(g,G)):break
            else:
                yield from rec(chosen+[rows[j]],j+1)
    return rows,rec([],0)

def det(M):
    if not M:return 1
    return sum((-1)**i*x*det(tuple(w[:i]+w[i+1:] for w in M[1:])) for i,x in enumerate(M[0]) if x)


def main():
    counts = Counter()
    equal = []
    for p, n, m, mu, rho in candidates():
        if four(p, mu):
            counts["four"] += 1
        elif rho > 1:
            counts["split"] += 1
        elif rho < 1:
            result = frames(p,n,m,rho)
            if result is None:
                counts["integrality"] += 1
            elif next(result[1],None) is None:
                counts["matrix"] += 1
            else:
                counts["smooth"] += 1
                print("smooth candidate", p, n, m)
        else:
            equal.append((p,m))
            assert n == (1,)*5 and p % 2 == 0 and 0 < m[0] <= m[-1] < p
            ranges = [range(x%2, min(x,p-x)+1, 2) for x in m]
            assert not any(sum(x*y for x,y in zip(m,z)) % (2*p) == 0
                           for z in product(*ranges))
    print("Nonsplit node test",sorted(equal))
    assert sorted(equal) == [(8,(1,3,3,5,6)), (10,(1,5,5,5,8)), (10,(3,3,3,7,8))]
    print(counts)


if __name__ == "__main__":
    main()
