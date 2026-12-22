"""2026-12-22 / v0.10. Branch vectors and split node tests for (1,5)."""
from math import gcd, isqrt, prod
from quintic import candidates, four, det


if not __debug__:
    raise RuntimeError("Run without -O")


def branch_pairs(J, delta):
    """Enumerate primitive branch vectors (A,B),(C,D) at a split node."""
    limit = isqrt(5*J)
    for A in range(1,limit):
        for B in range(1,limit-A):
            if gcd(A,B) != 1:
                continue
            # BC-AD = delta determines D modulo B.
            first = (-delta*pow(A,-1,B)-1) % B + 1
            for D in range(first,limit-A-B,B):
                C = (delta+A*D)//B
                a,b = A+C,B+D
                if a+b > limit:
                    break
                G = a*b-delta
                if gcd(C,D) == 1 and G <= J and (a+b)**2 <= 5*G:
                    yield A,B,C,D,a,b,G


def split_frames(p,n,m,mu,rho):
    """Enumerate compatible split node data in degree five."""
    k = len(n)
    assert 0 < mu[0] <= mu[-1] < p
    M = prod(n)*p*p
    d = M*(rho-1)
    assert d.denominator == 1

    def vectors(a,b,norm):
        def add(row,total,weight,square):
            i = len(row)
            if total == 0:
                if weight == square == 0:
                    yield row+(0,)*(k-i)
                return
            if i == k or total*total < square or total*total > square*sum(n[i:]):
                return
            for u in range(min(total//n[i],weight//m[i],isqrt(square//n[i]))+1):
                yield from add(row+(u,),total-u*n[i],weight-u*m[i],square-u*u*n[i])
        yield from add((),a+b,p*a,norm)

    def compatible(left,right):
        a,b,g,v = left
        c,d,h,w = right
        excess = sum(j*x*y for j,x,y in zip(n,v,w))-min(a*d,b*c)
        return excess == 0 or (a*d == b*c and g != h and excess == min(g,h))

    def extend(rows,chosen):
        if len(chosen) == k:
            if abs(det(tuple(chosen))) == p:
                yield chosen
            return
        for i,row in enumerate(rows):
            rest = [w for w in rows[i+1:] if compatible(row,w)]
            yield from extend(rest,chosen+[row[-1]])

    # A lower bound for every left contribution r(sG-rb^2), with
    # r/s < A/B and r/(r+s) no smaller than the least centre slope.
    def lower(A,B,D,b,G,J,least):
        cost = J+1
        for r in range(1,J+1):
            if r*(B+3*D) >= cost:
                break
            s = B*r//A+1
            if r*least.denominator >= (r+s)*least.numerator:
                cost = min(cost,r*(s*G-r*b*b))
        return cost

    for L in range(1,gcd(M,int(d))+1):
        if M % L or int(d) % L:
            continue
        J,delta = M//L,int(d)//L
        for A,B,C,D,a,b,G in branch_pairs(J,delta):
            if not mu[0]*(a+b) <= p*a <= mu[-1]*(a+b):
                continue
            if k > 1:
                cost = min(lower(A,B,D,b,G,J,mu[0]/p),
                           lower(D,C,A,a,G,J,1-mu[-1]/p))
                if G+(k-1)*cost > J:
                    continue
            # Aggregate the successive differences in a common group:
            # the original row with gcd g contributes at least g*r(sG-rb^2).
            def side(R,S,T,t,swap):
                for g in range(1,L+k-1):
                    for r in range(1,(J-G)//(g*(S+3*T))+1):
                        max_s = ((J-G)//(g*r)+r*t*t)//G
                        for s in range(S*r//R+1,max_s+1):
                            if gcd(r,s) != 1:
                                continue
                            x,y = (g*s,g*r) if swap else (g*r,g*s)
                            if not mu[0]*(x+y) <= p*x <= mu[-1]*(x+y):
                                continue
                            for row in vectors(x,y,x*y+g):
                                yield x,y,g,row

            rows = None
            for z in vectors(a,b,G):
                if rows is None:
                    rows = list(side(A,B,D,b,False))+list(side(D,C,A,a,True))
                matches = [(x,y,g,w) for x,y,g,w in rows
                           if sum(j*i*h for j,i,h in zip(n,z,w)) == min(a*y,b*x)]
                for matrix in extend(matches,[z]):
                    yield (A,B,C,D),matrix


def contacts():
    """Exclude order-three contact for p=8 and the triple root for p=9."""
    from sympy import QQ, cancel, diff, expand, fraction, groebner, symbols
    x,c,d,z,t = symbols("x c d z t")
    F = (x*x-1)*(x-c)*(x-d)**2
    R = (x-c)**4/(x-d)
    J = (4/(x-c)-1/(x-d))/diff(F,x)

    def difference(f):
        a,b = fraction(cancel(f))
        return expand(a.subs(x,1)*b.subs(x,-1)-a.subs(x,-1)*b.subs(x,1))

    eqs = [difference(f) for f in (R,J,diff(J,x)/diff(F,x))]
    eqs.append(z*(c-d)*(1-c*c)*(1-d*d)-1)
    assert list(groebner(eqs,z,c,d,domain=QQ,order="grevlex")) == [1]
    F = x*x*(x-1)*(x-t)*(x-c)
    f = expand(F.subs(x,x*t)-F)
    eqs = [diff(f,x,i).subs(x,1) for i in (1,2)]
    eqs.extend([sum(t**i for i in range(6)),z*c*(c-1)*(c-t)-1])
    assert list(groebner(eqs,z,c,t,domain=QQ,order="grevlex")) == [1]
    print("Both contact ideals are unit ideals over QQ")


def main():
    total = 0
    results = []
    for p,n,m,mu,rho in candidates():
        if rho > 1 and not four(p,mu):
            total += 1
            pairs = {branches for branches, matrix in split_frames(p,n,m,mu,rho)}
            for branches in sorted(pairs):
                print(p,n,m,branches)
                results.append((p,n,m,branches))
    assert total == 1845
    assert sorted(results) == [
        (3, (5,), (7,), (3,5,4,3)),
        (8, (1,1,1,2), (3,3,7,5), (2,3,1,1)),
        (9, (1,1,1,2), (5,5,5,4), (5,8,3,2)),
        (15, (1,1,1,1,1), (5,5,5,5,12), (5,7,3,2)),
    ]
    print("Split node candidates",total,"reduced to",len(results))


if __name__ == "__main__":
    main()
    contacts()
