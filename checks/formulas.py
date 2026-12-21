"""v0.4 (2026-12-22). Exact checks of selected identities. Run without -O."""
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
for cubic, vs in [(tail + x*x, (x, y, z)), (tail + x**3 + u*x*x, (y, z))]:
    for var in vs:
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
print("All identity checks passed.")
