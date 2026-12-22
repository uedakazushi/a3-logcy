"""Exact supplementary checks of Sections 23 and 29. Run with assertions enabled.

Finite tests of the semigroup classification, integer determinant identities
and slope estimate. These do not test the geometric hypotheses.
"""
from fractions import Fraction
from math import gcd, prod
from random import Random
from sympy import Matrix, eye, diag, zeros, ones

if not __debug__:
    raise RuntimeError("Run without -O")

# Hilbert basis of a cyclic cone: a non-axis indecomposable has both
# coordinates strictly between 0 and Delta. A decomposition of such a
# point cannot use either axis generator. Test the classification directly
# by subtraction, not by determinants of adjacent candidates.
tested = accepted = 0
for Delta in range(1, 101):
    for c in range(1, Delta + 1):
        if gcd(Delta, c) != 1:
            continue
        tested += 1
        interior = {(i, (c*i) % Delta) for i in range(1, Delta)}
        indecomp = {v for v in interior if not any(
            (v[0]-u[0], v[1]-u[1]) in interior
            for u in interior if u[0] < v[0] and u[1] < v[1])}
        if Delta == 1 or c == 1:
            assert indecomp == (set() if Delta == 1 else {(1, 1)})
            r, s = 2, Delta+2
        elif len(indecomp) <= 2:
            i, j = c, pow(c, -1, Delta)
            assert indecomp == {(1, i), (j, 1)}
            assert i*j-1 == Delta
            r, s = j+1, i+1
            # Exponents of P Q in terms of x and y.
            assert (j-1+j*(i-1), i*(j-1)+i-1) == (Delta, Delta)
        else:
            continue
        accepted += 1
        assert r*s-r-s == Delta and r*s > Delta
print(f"Cyclic cones: {tested} lattices, {accepted} of the two allowed types.")

# Independent exact integer Gram tests. First choose a primitive normal M
# with first component 1 (hence a direct explicit basis of M-perp), and
# change that row basis by unimodular elementary matrices.
rng = Random(20261222)
for size in range(2, 9):
    for _ in range(12):
        m = Matrix([1]+[rng.choice([i for i in range(-9,10) if i])
                         for _ in range(size-1)])
        B = Matrix.hstack(-m[1:, :], eye(size-1))
        for _ in range(5):
            if size > 2:
                i,j = rng.sample(range(size-1),2)
                B[i,:] += rng.randint(-3,3)*B[j,:]
        ns = [rng.randint(1,10) for _ in range(size)]
        N = diag(*ns)
        I = Matrix([int(int(v) > 0) for v in m])
        J = ones(size,1)-I
        a, b = B*N*I, B*N*J
        p,q = I.dot(m), -J.dot(m)
        S = sum(Fraction(int(v*v),n) for v,n in zip(m,ns))
        G = B*N*B.T
        assert B*m == zeros(size-1,1)
        assert G.det() == S*prod(ns)
        assert (G-a*b.T).det() == (S-p*q)*prod(ns)
print("84 integral Gram determinant tests passed.")

# Section 29: integer reflection product and quadratic coefficient without
# knowing a Coxeter order. Start with diag(E_r Cartan,0), and use root bases
# obtained by permutations and single-column reflections, with radical shifts.
for r in (6,7,8):
    V = eye(r+1)
    R = Matrix.hstack(*([V[:,j]-V[:,j+1] for j in range(1,r)] +
                         [V[:,0]-V[:,1]-V[:,2]-V[:,3]]))
    C = R.T*diag(-1,*([1]*r))*R
    G0 = diag(C,0)
    # Replace radical basis vector with a simple root plus radical.
    U = eye(r+1)
    U[0,r] = 1
    for _ in range(16):
        i,j = rng.sample(range(r+1),2)
        if rng.randrange(3) == 0:
            U.col_swap(i,j)
        else:
            # New column is reflection of a root in another root.
            U[:,j] -= (U[:,i].T*G0*U[:,j])[0]*U[:,i]
        G = U.T*G0*U
        assert all(G[i,i]==2 for i in range(r+1))
        A = Matrix(r+1,r+1,lambda i,j: 1 if i==j else (G[i,j] if i<j else 0))
        T = eye(r+1)
        for j in range(r+1):
            S = eye(r+1)
            S[j,:] -= G[j,:]
            T = T*S
        assert T == -A.inv()*A.T
        assert eye(r+1)-T == A.inv()*G
        tau = U.inv()*eye(r+1)[:,r]
        y = A*tau
        assert gcd(*map(int,y)) == 1 and y.dot(tau)==0
        # Transport y to the original basis with its final coordinate radical.
        Y = (U.T.inv()*y)[:r,:]
        assert y == G*U.inv()*Matrix.vstack(C.inv()*Y, zeros(1,1))
        cp = T.charpoly().as_poly()
        X = cp.gens[0]
        # coefficient at s^2 of det(1-T+sI) = charpoly''(1)/2
        assert cp.diff().diff().eval(1)/2 == C.det()*(Y.T*C.inv()*Y)[0]
print("48 reflection bases: matrix formula, primitive covector and quadratic term verified.")

# Arbitrary rational means p/d and q/e: check the exact upper estimates
# with the minimality constraints, including equality/p=2.
def F(d,p):
    k=p//d
    return (2*k+1)*p-d*k*(k+1)
for p in range(2,25):
    for q in range(p+1,80):
        for d in range(1,15):
            for e in range(1,15):
                if d*e<=4 or 2*q>e*p or 2*p>d*q:
                    continue
                if d==1 and q%p==0:
                    continue
                assert F(d,p)+F(e,q)<=p*q-1
print("Slope bound: p<25, q<80, d,e<15 verified.")

# Verify the weighted normal-form algorithm itself (not just number of
# parameters). Work over Q with generic-looking independent rational inputs.
from sympy import Poly, symbols, expand
x,y,z,b=symbols("x y z b")
variables=(x,y,z)
for degree,weights,p,leading in [
    (3,(1,1,1),3,x**3+y**3+x*y*z),
    (4,(1,1,2),4,x**4+z**2+x*y*z),
    (6,(1,2,3),5,y**3+z**2+x*y*z),
]:
    allowed={(j,0,0) for j in range(p)}|{(0,1,0),(0,2,0),(0,0,1)}
    node_term=(0,0,2) if degree==3 else ((0,3,0) if degree==4 else (5,0,0))
    below=[(i,j,k) for i in range(degree) for j in range(degree)
           for k in range(degree) if i*weights[0]+j*weights[1]+k*weights[2]<degree]
    node=prod(v**n for v,n in zip(variables,node_term))
    for _ in range(3):
        F0=leading+node+sum(rng.randint(-8,8)*prod(v**n for v,n in zip(variables,m))
                            for m in below if m!=node_term)
        if degree==3:
            steps=[(x,1,(0,1,1)),(y,1,(1,0,1)),(z,1,(1,1,0))]
        elif degree==4:
            steps=[(z,x,(2,1,0)),(z,y,(1,2,0)),
                   (x,1,(0,1,1)),(y,1,(1,0,1)),(z,1,(1,1,0))]
        else:
            steps=[(z,x*x,(3,1,0)),(y,x,(2,0,1)),
                   (z,y,(1,2,0)),(x,1,(0,1,1)),
                   (z,x,(2,1,0)),(y,1,(1,0,1)),(z,1,(1,1,0))]
        done=[]
        for variable,shift,target in steps:
            F1=Poly(expand(F0.subs(variable,variable+b*shift)),*variables)
            coeff=Poly(F1.coeff_monomial(target),b)
            assert coeff.degree()==1 and coeff.nth(1)!=0
            F0=expand(F1.as_expr().subs(b,-coeff.nth(0)/coeff.nth(1)))
            done.append(target)
            assert all(Poly(F0,*variables).coeff_monomial(m)==0 for m in done)
        rem=Poly(F0-leading-node,*variables)
        assert all(m in allowed for m in rem.monoms())
print("Weighted normal-form elimination checked in degrees 3, 2 and 1.")
