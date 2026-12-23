"""Exact identities used in the Ricci-flat manuscript. Run with Python 3 and SymPy."""
import sympy as s

if not __debug__:
    raise RuntimeError("Do not disable assertions.")


def check(relations, variables, *identities):
    gb = s.groebner(relations, *variables, domain=s.QQ)
    for expr in identities:
        assert gb.reduce(s.expand(expr))[1] == 0, expr


x, y, z, w, q, t, a, b, c, d, e, f = s.symbols("x y z w q t a b c d e f")
B = lambda m: s.Matrix([[0, -1], [1, -m]])
M = B(-e)*B(-d)*B(0)**2
assert M == s.Matrix([[1, d], [-e, 1-d*e]])
assert M.det() == 1

# Pentagon and hexagon
v1, v2 = s.eye(2).columnspace()
v = [v1, v2]
for coeff in (a, b, c):
    v.append(s.expand(coeff*v[-1] - v[-2]))
assert v[-1] == s.Matrix([1-b*c, a*b*c-a-c])
assert s.expand((x*(y*z-1)-y-1).subs({x:-a, y:-c, z:-b}) + a*b*c-a-c+1) == 0
h = [b*c*d+b+d, a, b, c, d, a*b*c+a+c]
product = s.eye(2)
for i, entry in enumerate(h):
    S = s.eye(2)
    S[i%2, 1-i%2] = entry
    product = S*product
X, Y, Z = 1+c*d, 1+a*b, 1+b*c
check([a*b*c*d+a*b+a*d+c*d+2], [a,b,c,d],
      *list(product + s.eye(2)), X*Y*Z-X-Y+Z,
      *(2+h[i]*h[i+1]+h[i+3]*h[(i+4)%6] for i in range(3)))
u = s.Symbol("u")
check([u*y*z-u-y-z], [u,y,z], (u*y-1)*(y*z-1)-y**2-1, (u*y-1)*z-y-u)
check([x*(y*z-1)-y**2-1], [x,y,z], (x*z-y)*y-1-x, (x*z-y)*y*z-(x*z-y)-y-z)

# Cubic column: both principal minors and the inverse in the cyclotomic field
U = s.Matrix([[1,a,b],[0,1,c],[0,0,1]])
L = s.Matrix([[1,0,0],[d,1,0],[e,f,1]])
X, Y, Z, W, V = a*d, c*f, b*e, a*c*e, b*d*f
minor = (U*L)[:2,:2].det()
assert s.expand(minor-(1+Z+Y+X*Y-W-V)) == 0
assert s.expand((U*L)[0,0]-1-X-Z) == 0 and W*V == X*Y*Z
example = {a:1, c:1, b:0, e:0, d:q-1, f:(q*q-1)/q}
assert s.cancel(minor.subs(example)-q**2) == 0
assert ((U*L)[0,0]-q).subs(example) == 0
cyc = q*q+q+1
R = (q*y+z-q**2)*(q*y+q**2)
T = -z
W = q*y+z-q**2
src = q*(1-y*z)*w-R
dst = x*(y*z-1)-1-y**3
xx = -1-q**2*y*(w+1)
ww = q*(y**2-z*x)-1
check([cyc,src], [w,y,z,q],
      w*(T*W-(T-1)*(q-T))-W*(W+2*q**2+T),
      dst.subs(x,xx), ww.subs(x,xx)-w)
check([cyc,dst], [x,y,z,q], src.subs(w,ww), xx.subs(w,ww)-x)

# Quartic column and two quadratic columns
src = w*(y*z-1)-y**2-z**2
dst = x*(y*z-1)-1-y**4
xx = y**2*w-(y*z+1)
ww = z**2*x-(y*z+1)*y**2
check([src], [w,y,z], dst.subs(x,xx), ww.subs(x,xx)-w)
check([dst], [x,y,z], src.subs(w,ww), xx.subs(w,ww)-x)
x1, x4 = x*y-z, x*z-y
check([x*y*z-1-y**2-z**2], [x,y,z], x1*z-1-y**2, x4*y-1-z**2, x1*x4-y*z-x)
check([a*z-1-y**2, d*y-1-z**2], [a,d,y,z],
      (a*d-y*z)*y-z-a, (a*d-y*z)*z-y-d, (a*d-y*z)*y*z-1-y**2-z**2)

# Threefold positive vertex: the six ordered chambers and the endpoint equations.
rays = [s.Matrix(v) for v in [(1, 0), (0, 1), (-1, -1)]]
collapsing = [s.Matrix(v) for v in [(0, 1), (1, 0), (1, -1)]]
A, B0, N, j = s.symbols("A B0 N j", positive=True)
for i, vi in enumerate(rays):
    assert vi.dot(collapsing[i]) == 0
    for k, vk in enumerate(rays):
        if k == i:
            continue
        assert abs(s.Matrix.hstack(collapsing[i], collapsing[k]).det()) == 1
        alpha = A*vi - B0*vk
        p = N*A*vi
        assert (p-j*alpha - ((N-j)*A*vi+j*B0*vk)).applyfunc(s.expand).is_zero_matrix
        assert s.simplify(s.Matrix.hstack(p, alpha).det()**2-(A*B0*N)**2) == 0
# lambda = l + i h, |u|^2 = tau. Nonzero Jacobian of the two real endpoint equations.
l, h0, tau = s.symbols("l h0 tau", real=True)
system = s.Matrix([A-B0*(l**2+h0**2), 2*l-tau*(l**2+h0**2)])
for sign in [1, -1]:
    pt = {tau: 0, l: 0, h0: sign*s.sqrt(A/B0)}
    assert system.subs(pt).is_zero_matrix
    assert s.simplify(system.jacobian([l, h0]).det().subs(pt)**2 - 16*A*B0) == 0

# Legendre reduction: Schur complement and determinant for two circle directions.
g11, g12, g22, u1, u2, v1, v2, W0 = s.symbols("g11 g12 g22 u1 u2 v1 v2 W0")
G = s.Matrix([[g11,g12],[g12,g22]])
D = s.diag(G,G)
U1, U2 = s.Matrix([u1,u2]), s.Matrix([v1,v2])
Bmix = U1.row_join(U2).col_join((-U2).row_join(U1))
schur = W0*s.eye(2)-Bmix.T*D.inv()*Bmix
assert s.simplify(schur-schur[0,0]*s.eye(2)).is_zero_matrix
assert s.factor(D.det()*schur.det()-(G.det()*schur[0,0])**2) == 0
# Two moment directions.  Whitening is triangular in the source equation.
p11, p22, bb, cc = s.symbols("p11 p22 bb cc", positive=True)
p21 = s.Symbol("p21", real=True)
S = s.Matrix([[p11,0],[p21,p22]])
Ghat = S.inv()*G*S.inv().T
Vhat = S.T*G.inv()*S
What = bb*cc/G.det()
factor = S.det()**2/(bb*cc)
assert s.simplify(Vhat*Ghat-s.eye(2)).is_zero_matrix
assert s.factor(What*factor*Ghat.det()-1) == 0
assert s.factor(Vhat[0,0]-1-factor*What*(
    (1-Ghat[0,0])*Ghat[1,1]+Ghat[0,1]**2)) == 0
# In the local slab the shear has determinant one. Compare area scaling.
a1, b1, d1, eta, radius = s.symbols("a1 b1 d1 eta radius", positive=True)
Tlocal = s.diag(a1,b1,d1,d1)
Tlocal[1,0] = p21*a1
assert s.factor(Tlocal.det()*eta/(a1*radius)*radius**4-eta*b1*d1**2*radius**3) == 0
# Section 14: jump of each radial Fourier coefficient of the angular kernel.
k = s.symbols("k", positive=True, integer=True)
time = s.symbols("time", real=True)
hp, hm = s.exp(-k*time), s.exp(k*time)
assert all(s.diff(f, time, 2) == k**2*f for f in [hp, hm])
assert (s.diff(hp-hm, time)).subs(time, 0) == -2*k

# Section 15: the angular derivative at fixed p and the sheared second derivative.
kap, theta, rr = s.symbols("kap theta rr", real=True)
trial = s.Function("trial")
pulled = trial(rr-kap*theta)
assert s.simplify(s.diff(pulled, theta, 2)-kap**2*s.diff(pulled, rr, 2)) == 0

# Section 16: cometric and logarithmic cutoffs. Q is the Hermitian trace.
H, L, h, j0 = s.symbols("H L h j0", real=True)
metric = s.Matrix([[H,0,h,-j0],[0,H,j0,h],[h,j0,L,0],[-j0,h,0,L]])
det_c = H*L-h*h-j0*j0
assert s.factor(metric.det()-det_c**2) == 0
assert [s.factor(det_c*x) for x in metric.inv().diagonal()] == [L,L,H,H]
m = s.Symbol("m", positive=True)
for slope, aspect, bound in [(0, 1/s.sqrt(m), 3), (kap, 1, 4)]:
    cost = (1+slope**2*m)/aspect+aspect*m
    mass = (m**2+slope**2*m**3)/aspect+aspect*m**3
    ratio = s.factor(cost*mass/m**bound)
    target = 4 if slope == 0 else (1+kap**2+1/m)**2
    assert s.simplify(ratio-target) == 0
# The bounded countermodel in the research notes solves only the averaged PDE.
X, Y, angle = s.symbols("X Y angle", real=True)
C2 = (X**2-Y**2)/(X**2+Y**2)
C4 = 2*C2**2-1
B1, B2 = -C2-C4/4, C2-C4/4
assert s.factor(s.diff(B1,X,2)+s.diff(B2,Y,2)) == 0
flux = (-2*s.cos(2*angle))*s.cos(2*angle)
assert s.integrate(flux, (angle,0,2*s.pi)) == -2*s.pi
print("Surface, vertex, Gram, cylinder, shear, cometric, scales and averaged PDE verified.")
