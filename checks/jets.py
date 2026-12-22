"""2026-12-22 / v0.10. Exact local tests for the remaining smooth slices."""
from math import gcd
from fractions import Fraction
from sympy import (S, Rational, symbols, expand, sqf_part, prod, degree, cancel,
                   binomial, together, solve, gcd as pgcd)
from quintic import candidates, four, frames

if not __debug__:
    raise RuntimeError("Run without -O")


def coefficient(points, data, length, k):
    """Minus k times the inverse-series coefficient at degree k."""
    out = 0
    for i, (z, (_, s)) in enumerate(zip(points, data)):
        if not s:
            continue
        cf = [1]+[0]*(k-1)
        for h, (w, (r, t)) in enumerate(zip(points, data)):
            exponent = t-Rational(k*r, length)-int(h == i)
            co = [binomial(exponent,d)*(-w)**d for d in range(k)]
            cf = [expand(sum(co[q]*cf[d-q] for q in range(d+1))) for d in range(k)]
        out += s*z*cf[k-1]
    return expand(out)


def possible_jets(n, m, excess, i):
    length = n[i]
    j = m[i]//length
    data = [(r,s-r*j) for u,(r,s) in enumerate(zip(n,m)) if u != i]
    assert length in [2,3] and all(r == 1 or gcd(r,s) == 1 for r,s in data)
    a,b = symbols('a b')
    points = [S.One,a,b][:len(data)]
    cross = [t for t,(_,s) in zip(points,data) if s == 0]
    # The first coefficient must vanish.
    assert excess > (length-1)+(2 if cross else 0)
    linear = sum(t*s for t,(_,s) in zip(points,data))
    var = next((t for t in (b,a) if linear.has(t)),None)
    if var is None:
        assert linear != 0
        return
    value, = solve(linear,var)
    points = [t.subs(var,value) for t in points]
    v = a if var == b else b
    bad = prod(points)*prod(t-s for k,t in enumerate(points) for s in points[:k])
    if not expand(bad):
        return
    eq = S.Zero
    for ell in range(2,excess//(length-1)+1):
        if ell % length == 0:
            continue
        term = coefficient(points,data,length,ell)
        rest = excess-(length-1)*ell
        if not rest or (cross and (rest == 2*ell or
                                   (rest % (2*length) == 0 and rest < 2*ell))):
            for t in (cross if rest else [None]):
                cond = S.Zero if not rest else together(
                    prod((1-w/t)**s for w,(_,s) in zip(points,data) if s)-1
                ).as_numer_denom()[0]
                pol = pgcd(eq,cond)
                if not expand(bad*term):
                    continue
                if not pol:
                    yield ell,rest,t,'free'
                else:
                    radical = sqf_part(pol,v)
                    reduced = cancel(radical/pgcd(radical,bad*term))
                    if degree(reduced,v) > 0:
                        yield ell,rest,t,reduced
        eq = pgcd(eq,term)
        if eq and not degree(eq,v):
            break


def main():
    total = simple = tested = 0
    pairs, survivors = [], []
    for p,n,m,mu,rho in candidates():
        if rho >= 1 or four(p,mu):
            continue
        test = frames(p,n,m,rho)
        if not test:
            continue
        matrices = list(test[1])
        if not matrices:
            continue
        total += 1
        excess = sum(abs(x*b-y*a) for i,(a,x) in enumerate(zip(n,m))
                     for b,y in zip(n[:i],m[:i]))-(len(n)-1)
        assert excess > 0
        assert m.count(0) <= 1 and sum(x == p*j for j,x in zip(n,m)) <= 1
        repeated = [i for i,j in enumerate(n) if j > 1 and gcd(m[i],j) > 1]
        if not repeated:
            assert all(n[i] == n[h] == 1 for i in range(len(n))
                       for h in range(i) if n[i]*m[h] == n[h]*m[i])
            simple += 1
            continue
        if len(repeated) > 1:
            pairs.append((p,n,m))
        else:
            tested += 1
            jets = list(possible_jets(n,m,excess,repeated[0]))
            if not jets:
                continue
            print("Local coefficients",p,n,m,jets)
            survivors.append((p,n,m))
        weights = [r for r,x in zip(n,m) if 0 < x < p*r]
        matrices = [M for M in matrices if all(
            sum(r*x*y for r,x,y in zip(weights,v,w)) == min(a*B,b*A)
            for h,(a,b,g,v) in enumerate(M) for A,B,G,w in M[:h])]
        print("Frame",p,n,m,matrices)
        if p == 3:
            assert len(matrices) == 1
            if n == (1,1,1,2):
                assert set(matrices[0]) == {(1,1,1,(1,1,0)),(2,1,1,(0,1,1)),
                                            (2,2,2,(2,0,1))}
            else:
                assert set(matrices[0]) == {(2,4,2,(1,2)),(2,4,2,(2,1))}
    print("Smooth, simple, jet tests, double pairs",total,simple,tested,len(pairs))
    assert (total,simple,tested) == (49,29,18)
    assert sorted(pairs) == [(3,(1,2,2),(3,2,2)),(5,(1,2,2),(0,6,6))]
    assert survivors == [(3,(1,1,1,2),(0,1,2,4))]


if __name__ == '__main__':
    main()
