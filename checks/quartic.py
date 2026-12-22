"""v0.10 (2026-12-22). Exact finite check for the split pair (2,4), §22."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import ceil, gcd
from functools import reduce
from sympy import QQ, Poly, cancel, diff, expand, fraction, groebner, resultant, symbols
from sympy import gcd as polynomial_gcd

if not __debug__:
    raise RuntimeError("Run without -O")


def orders(n, p, q, lower=0):
    """Multiplicity tuples over a partition n, with m_i <= n_i p."""
    if not n:
        if not q:
            yield ()
        return
    for i in range(max(lower, q-p*sum(n[1:])), min(n[0]*p, q)+1):
        start = i if len(n)>1 and n[1]==n[0] else 0
        for sub in orders(n[1:], p, q-i, start):
            yield (i, *sub)


def obstructed(p, mu):
    q = sum(mu)
    # The two quadratic orders are >=1, with sum p and max <= ceil(p/2).
    if q*ceil(max(mu)) + p*((p+1)//2) <= p*q:
        return True
    return any(sum(sub)==p and sum(min(1,x) for x in sub)>=2
               for size in range(2,5) for sub in combinations(mu,size))


def candidates():
    for p in range(3,25,2):
        for q in range(p+2,2*p+1,2):
            for n in [(4,), (1,3), (2,2), (1,1,2), (1,1,1,1)]:
                k = len(n)
                for m in orders(n,p,q):
                    spread = sum(abs(m[i]*n[j]-m[j]*n[i])
                                 for i,j in combinations(range(k),2))
                    excess = spread-(k-1)
                    if excess<0 or spread>max(0,3*(2*k-3)):
                        continue
                    slopes = tuple(Fraction(u,v) for u,v in zip(m,n))
                    pos = [x for x in slopes if x]
                    if excess!=sum(v-1 for u,v in zip(m,n) if u==0) and len(set(pos))==len(pos) and all(
                            gcd(u,v)==1 for u,v in zip(m,n) if u):
                        continue
                    mu = tuple(x for x,r in zip(slopes,n) for _ in range(r))
                    if any(obstructed(h, z) for h,z in (
                            (p,mu), (2*q-p,mu), (p,tuple(p-x for x in mu)))):
                        continue
                    yield p,q,n,m,excess


def contact(a,b):
    """The two branches at 1,-1 cannot agree through the quadratic term."""
    x,c,d,z = symbols("x c d z")
    F = (x**2-1)*(x-c)*(x-d)
    R = (x-c)**a*(x-d)**b
    J = (a/(x-c)+b/(x-d))/diff(F,x)

    def equal_values(expr):
        num, den = fraction(cancel(expr))
        return expand(num.subs(x,1)*den.subs(x,-1)-num.subs(x,-1)*den.subs(x,1))

    D = (c**2-1)*(d**2-1)*(c-d)
    equations = [equal_values(expr) for expr in (R,J,diff(J,x)/diff(F,x))]
    def clean(polynomial):
        f = Poly(polynomial, c, d, domain=QQ)
        assert not f.is_zero
        for factor in (c-1, c+1, d-1, d+1, c-d):
            g = Poly(factor, c, d, domain=QQ)
            while f.rem(g).is_zero:
                f = f.exquo(g)
        return f.as_expr()

    clean_equations = [clean(f) for f in equations]
    values = [resultant(f, g, d) for f,g in combinations(clean_equations,2)]
    common = Poly(reduce(polynomial_gcd,values), c, domain=QQ).monic()
    exponent = common.degree()//2
    assert common == Poly((c**2-1)**exponent, c, domain=QQ)
    # Independent elimination with a variable inverting the forbidden factors.
    basis = groebner([*equations,z*D-1],z,c,d,domain=QQ,order="grevlex")
    assert list(basis)==[1], (a,b,basis)
    return exponent


if __name__ == "__main__":
    rows = sorted(candidates())
    print("p, q, n, m, excess")
    for row in rows:
        print(*row)
    multiple = [x for x in rows if len(x[2])!=4]
    assert multiple == [(3,5,(1,1,2),(0,3,2),7)]
    pairs = set()
    for p,q,n,m,excess in rows:
        if len(n)==4:
            counts = Counter(m)
            assert sorted(counts.values()) == [1,1,2] and excess>=6
            h = next(i for i in counts if counts[i]==2)
            pairs.add(tuple(i-h for i in m if i!=h))
    assert len(rows)==12
    exponents = [contact(a,b) for a,b in sorted(pairs)]
    assert exponents == [6,1,4,2,2,1,1,2]
    print("Resultant exponents", exponents)
    print("Contact ideals are unit ideals for", sorted(pairs))
