"""v0.16 (2026-12-25). Exact checks of selected identities. Run without -O."""
from itertools import product
from sympy import Matrix, cancel, diag, expand, eye, ones, symbols, zeros

if not __debug__:
    raise RuntimeError("Run without -O")

x, y, z, p, q, r, d, u = symbols("x y z p q r d u")
# The coordinate rings of S_{1,s} and S_{1,s-1} in the notation of
# Pelka-Razny, arXiv:2002.10995v2, Theorem 1.1. Work in C(x,y).
U, V = (y-1)/x, (x-1)/y**2
xp = (1-y)/x
Up, Vp = (y-1)/xp, (xp-1+y)/y**2
assert all(cancel(expr) == 0 for expr in
           (xp+U, Up+x, Vp-U*V, V-(x-1)+x*(1+y)*Vp))
# S_{1,1} and the order-five rotation. u and v are independent.
v = symbols("v")
point = (u, v, (1+u)/v, (1+v)/u)
current = point
for i in range(1, 6):
    a, b, c, e = current
    current = (b, e, a, cancel(c*e-1))
    a, b, c, e = current
    assert cancel(b*c-1-a) == cancel(a*e-1-b) == 0
    assert all(cancel(g-h) == 0 for g, h in zip(current, point)) == (i == 5)
# Polynomial dictionary of W(R,T) with the three-variable equation.
# A_* and B_* may be treated as independent scalars in the identities.
a, b = symbols("a b")
X, Y = (1+u*a)/v, (1+v*b)/u
w = X*Y-a*b
assert all(cancel(g) == 0 for g in
           (u*v*w-1-u*a-v*b, u*w-b-X, v*w-a-Y))
print("Surface rings, order-five automorphism and W(R,T) checked.")

# §12. Inverting the unit for the one-term and the affine linear case.
for n in range(1, 11):
    v = y*z - 1
    f = x*v - y**n
    h = sum((1 + v)**i for i in range(n))
    xp = (x*z**n - h)/f
    assert cancel(xp*v - z**n - 1/f) == 0
    assert cancel(f*(xp*y**n - h) - x) == 0
f = x*(y*z-1) - p - q*y
assert cancel(p*x/f*(y*z-1) - p - q*p*y/f - p**2/f) == 0

# §13. A single coefficient change in the localized two-row presentation.
c, b = symbols("c b")
for n, m in product(range(1, 6), repeat=2):
    w = (1+c*y**n+b*z**m)/(y*z)
    yp = cancel(w*z-c*y**(n-1))
    wp = (y+yp**(n-1)/c)/z
    assert cancel(wp*yp*z - 1 - yp**n/c - b*z**m) == 0
    assert cancel(wp*z - yp**(n-1)/c - y) == 0

# §16. Vieta involutions and the discriminants of boundary lattices.
tail = x*y*z + y*y + z*z + p*x + q*y + r*z + d
# The three involutions of the triangle case are checked in
# d4-logcy/computations/intrinsic.py. Keep the line-conic case here.
cubic = tail + x**3 + u*x*x
for var in (y, z):
    image = -var - cubic.expand().coeff(var, 1)
    assert expand(cubic.subs(var, image) - cubic) == 0
    assert expand(image.subs(var, image) - var) == 0

assert (ones(3) - 2*eye(3)).det() == 4
assert Matrix([[-1, 2], [2, 0]]).det() == -4

def root_lattice(size):
    if size == 1:
        return zeros(0, 0)
    return eye(size-1) + ones(size-1)

for rank, expected in [(4, [5, 8, 9]), (5, [6, 10, 12])]:
    determinants = []
    for n in range(1, (rank+2)//2 + 1):
        form = diag(root_lattice(n), root_lattice(rank + 2 - n))
        determinants.append(form.det())
    assert determinants == expected
    print("rank", rank, "two-row determinants", determinants)

# §17. The double cover and the bound on the two branches.
nodal = x**3 + y**3 + x*y*z + z**2 + u*x**2 + b*y**2 + p*x + q*y + r*z + d
zp = -z-x*y-r
assert expand(nodal.subs(z, zp)-nodal) == 0
assert expand(z*zp - nodal.subs(z, 0) + nodal) == 0
for c0 in range(3, 101):
    assert 3*(c0//2)*(c0-c0//2) <= c0*(c0-1)

# §18. The reflection for a degree-one row. Both variables are
# expressed over the polynomial ring, using cancellation before composition.
from sympy import Poly
for e in range(1, 7):
    B = z**e + sum((j+1)*z**j for j in range(1, e))
    u0 = x*z-1
    T = y*u0-B
    J = cancel(x**e*(T+B.subs(z,1/x)))
    up = cancel(J/u0)
    z1 = cancel((1+up)/x)
    y1 = cancel((T+B.subs(z,z1))/up)
    assert Poly(y1,x,y,z).as_expr() == y1
    assert expand(y1*(x*z1-1)-B.subs(z,z1)-T) == 0
    assert expand(z1.subs({y:0,z:0})+sum((j+1)*x**(e-j-1) for j in range(1,e))) == 0
E = symbols("E")
D, M = E**2-3*E+1, E*(E-1)*(E-3)
assert expand(D**2-(E-2)*M) == 1
assert cancel(D-(E-2)-M/E) == 0

# §§19-20. Truncated inverse and recovery of the polynomial coordinates.
for n in range(1, 11):
    Q = 1+sum((j+1)*y**j for j in range(1,n+1))
    def reverse_jet(poly):
        values = [1]
        for j in range(1,n+1):
            values.append(-int(j == 1)-sum(poly.coeff(y,k)*values[j-k] for k in range(1,j+1)))
        return sum(c0*y**j for j,c0 in enumerate(values))
    assert reverse_jet(reverse_jet(Q)) == Q
A, P, W = symbols("A P W")
T = P*(A*W-1)-W
B, Q = A*P-1, A*W-1
assert expand(B*Q-1-T*A) == expand(P*Q-T-W) == 0
print("Nodal cubic, reflection (degrees 1-6), jets and pentagon checked.")
# §21. The exceptional multiplicities at a double root of the cubic.
from sympy import rem
r, w = symbols("r w")
for i, result in [(0,(w+1)*(w**2-2*w-1)), (1,w*(w**2-w-1)), (4,(w-1)**2*(w+1))]:
    remainder = rem(r**i*(r-1)**(4-i), r**2+(w-1)*r+w**2-w, r)
    assert expand(remainder.coeff(r,1) - result) == 0
print("Cubic divided differences checked.")
# §22. Reduced weights and the two-branch mutation on the exceptional cubic.
from fractions import Fraction as Fr
from math import gcd
def remaining_poles(d, e, bound):
    return [(p,q) for p in range(2,bound+1) for q in range(p+1,e*p//2+1)
            if gcd(p,d)==gcd(q,e)==1 and
            Fr((q+e-1)//e,p) + Fr((p+d-1)//d,q) > 1]
assert remaining_poles(2,3,200) == [(3,4),(5,7)]
assert remaining_poles(3,3,200) == []
assert Fr(3,5)+Fr(3,8)<1 and Fr(4,9)+Fr(1,2)<1
for order in range(2,101):
    for alpha in [(order-1, order), (Fr(2*order-1,2),)*2]:
        beta = (order, order)
        for n in range(order,0,-1):
            beta = tuple(sum(alpha)-j for j in beta)
            assert beta == (n-1, n-1)
            if n > 1:
                alpha = tuple(sum(beta)-j for j in alpha)
                assert min(alpha)>=0 and sum(alpha)==2*n-3
print("Pole bounds and exceptional collisions checked.")

# §§23-24. Conic determinant and changes of coordinates.
s, p0, y0, L, H0, k, a, t0, A0, c = symbols("s p0 y0 L H0 k a t0 A0 c")
conic = Matrix([[1,s,0],[s,c,L/2],[0,L/2,H0]])
assert expand(conic.det()+(s**2-c)*H0+L**2/4) == 0
D = s**2-1
p1, y1 = s*p0+D*y0-L/2, p0+s*y0
assert expand(p1**2-D*y1**2+s*L*y1+H0-L**2/4
              -(p0**2-D*y0**2+L*y0+H0)) == 0
assert expand(D*(H0-L**2/4)+(s*L)**2/4-(D*H0+L**2/4)) == 0
v0 = t0-A0-D*y0/2
assert expand(p0**2-D*y0**2+2*(t0-A0)*y0-k*(s-a)
              -(p0**2+2*v0*y0-k*(s-a))) == 0
print("Conic determinant and changes of coordinates checked.")
# §§25-27. Coordinate change over C(t), discriminant and the toric refinement.
A,B,C,alpha,beta,g,gamma,x,y,z,H = symbols("A B C alpha beta g gamma x y z H")
F = 2*s*x*y+A*x**2+B*y**2+2*alpha*x+2*beta*y+H
assert expand(A*F-((A*x+s*y+alpha)**2-(s**2-A*B)*y**2
                    +2*(A*beta-s*alpha)*y+A*H-alpha**2)) == 0
P = A*x**2+B*y**2+2*alpha*x+2*beta*y+H
Z = -(C*z+2*x*y+2*gamma)/g
assert cancel(g*Z**2+2*(x*y+gamma)*Z+C*P/g
              -C*(P+2*(x*y+gamma)*z+C*z**2)/g) == 0
h,mu,D,J,p,q=symbols("h mu D J p q")
u,v=J*(p+mu*q),p-mu*q
assert cancel(u*v+(mu**2-D)*(u-J*v)**2/(4*mu**2*J)-J*(p**2-D*q**2))==0
Ns,Nx,Ny=[-Matrix.eye(3)[:,i] for i in range(3)]
a=Matrix([0,1,1])
# Determinants as polynomials in the half-degree. Both parities are symbolic.
l=symbols("l")
for odd in (False,True):
    d=2*l+int(odd)
    p=Matrix([2,d,d-2])/(1 if odd else 2)
    q=Matrix([2,d-2,d])/(1 if odd else 2)
    cones=[(Ns,Nx,Ny),(a,Ns,Ny),(a,Ns,Nx)]
    if not odd:
        m=(a+p+q)/2
        cones.extend([(a,p,Ny),(a,q,Nx),(p,q,Nx),(p,Nx,Ny),
                      (m,a,p),(m,a,q),(m,p,q)])
    else:
        m=(p+q)/4
        cones.extend([(m,Nx,Ny),(m,p,Ny),(m,q,Nx)])
        for e,n in ((p,Ny),(q,Nx)):
            w=(a+e)/2
            for j in (a,e):
                cones.extend([(w,j,n),(w,j,m)])
    for cone in cones:
        assert all(entry.is_polynomial(l) and entry.as_numer_denom()[1]==1
                   for vec in cone for entry in vec)
        assert expand(Matrix.hstack(*cone).det()) in [-1,1]
print("Conic scalings, flip, chart at infinity and all cone determinants checked.")
# Sections 23 and 29. These are independent checks of selected equalities,
# not a bound on the degrees in the proof.
from fractions import Fraction
from itertools import combinations
from math import gcd, lcm

for g in range(2, 21):
    J = ones(g, g)
    C = eye(g) - J/g
    assert C * C.T + J/g == eye(g)
    assert (C * ones(g, 1)).is_zero_matrix
    for r0 in range(1, g):
        if gcd(r0, g) == 1:
            assert all((r0 * j) % g != 0 for j in range(1, g))

# Check the chord estimate in Lemma 23.5 against discrete minimisation.
def square_bound(d, p):
    k = p // d
    return (2*k+1)*p - d*k*(k+1)

for d in range(1, 30):
    for p in range(60):
        k, rem = divmod(p, d)
        assert square_bound(d, p) == (d-rem)*k*k + rem*(k+1)**2
for p in range(2, 100):
    for d, q in ((1, 2*p+1), (2, p+1)):
        assert square_bound(d, p) + q*Fraction(p*p+p%2, 2*p) < p*q
print("Expanded Gram blocks through 20 and selected slope inequalities checked.")

# The Dynkin numbering is the one defined by the geometric basis, not
# necessarily that of other tables. Compute the simple roots in the plane
# blowup lattice and also enumerate the roots by successive reflections.
expected = {
    6: ([4,10,18,10,4,6], [12,9,7,9,12,11], 72),
    7: ([4,12,24,15,8,3,7], [17,11,8,10,13,18,14], 126),
    8: ([4,14,30,20,12,6,2,8], [23,13,9,11,14,19,29,17], 240),
}
for r, (cofactors, polar, size) in expected.items():
    d, p = 9-r, r-3
    U = eye(r+1)
    roots = [U[:, j]-U[:, j+1] for j in range(1, r)]
    roots.append(U[:, 0]-U[:, 1]-U[:, 2]-U[:, 3])
    R = Matrix.hstack(*roots)
    A = R.T * diag(-1, *([1]*r)) * R
    assert A.det() == d
    K = A.inv()
    coeff = A.tolist()
    todo = [tuple(map(int, v)) for v in eye(r).tolist()]
    orbit = set(todo)
    while todo:
        w = todo.pop()
        for i in range(r):
            new = list(w)
            new[i] -= int(sum(u*v for u,v in zip(coeff[i], w)))
            new = tuple(new)
            if new not in orbit:
                orbit.add(new)
                todo.append(new)
    assert len(orbit) == size
    assert [A.minor_submatrix(i,i).det() for i in range(r)] == cofactors
    assert [d*K[i,i] for i in range(r)] == cofactors
    assert [2*sum(K[i,:])/K[i,i] for i in range(r)] == polar
    assert [sum(max(0, w[i]) for w in orbit)/K[i,i] for i in range(r)] == polar
    assert [i+1 for i,n in enumerate(cofactors) if n == 6*p] == [3]
    assert [i+1 for i,n in enumerate(polar) if n == r+1] == [3]
    assert list(K[:,2]/K[2,2]) == [Fraction(1,3), Fraction(2,3), 1] + [
        Fraction(j,p) for j in reversed(range(1,p))] + [Fraction(1,2)]
    # For the two coordinate exponents and (1,1,1) the primitive
    # plane normal has constant term lcm(a,b), computed by a cross product.
    for a,b in combinations((p,3,2),2):
        P,Q,H = Matrix([a,0,0]),Matrix([0,b,0]),ones(3,1)
        normal = (Q-P).cross(H-P)
        volume = gcd(*map(int, normal))
        assert volume == gcd(a,b) and P.dot(normal)/volume == lcm(a,b)
    print("E%d, %d roots, cofactors %s, poles %s" % (r, size, cofactors, polar))
print("All identity checks passed.")
