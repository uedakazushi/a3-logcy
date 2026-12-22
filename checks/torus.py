"""2026-12-22 v0.14. Identities and finite checks for the open-torus section."""
from sympy import Matrix, cancel, symbols, expand

if not __debug__:
    raise RuntimeError("Run without -O")


def conic_coordinates():
    # Arbitrary s-dependent coefficients, computed relative to ds.
    s, m, l, p0, r, w, x, v, h = symbols("s M L p0 r w X V W")
    d = s**2-1
    y0 = (m+l/2)/d
    H = (m*m-d*p0*p0-l*l/4)/d
    f = (p0+r*w)**2-d*(y0+w)**2+l*(y0+w)+H
    X, V = r-s, r**2-d
    W = w*V + 2*p0*r-2*m
    assert cancel(f-w*W) == 0
    jac = Matrix([X, V, W]).jacobian([s, r, w]).det()
    assert expand(jac + 2*X*V) == 0
    S, R = ((v-1)/x-x)/2, ((v-1)/x+x)/2
    T = (h-2*p0*R+2*m)/v
    for expr, target in zip([X, V, W], [x, v, h]):
        assert cancel(expr.xreplace({s:S, r:R, w:T})-target) == 0


def classes():
    L, n = symbols("L n")
    t = L-1
    # (unit rank, compactly supported Euler characteristic, direct count)
    for rank, chi, direct in [
        (3, 0, t**3), (2, -n, t**3+L*(t-n)),
        (1, 1-n, L**3-t*t-n*L),
        (1, -n, L**3-(L**2-t)-n*L),
    ]:
        assert expand(direct-(t**3+(3-rank)*L*t+chi*L)) == 0


def chart_orders():
    for n, length in [(1,5), (2,6), (3,8)]:
        seq = [-11, -7]
        for i in range(1, length+1):
            deg = 1 if i % 2 else n
            assert seq[-1] != 0
            seq.append(min(0, deg*seq[-1])-seq[-2])
        assert seq[:2] == seq[-2:]
        assert len({tuple(sorted(seq[i:i+2])) for i in range(length)}) == length
        print(n, seq)
    for r in range(1,21):
        for s in range(1,21):
            if r*s < 4:
                continue
            seq = [1,0,-1]
            for i in range(2,100):
                seq.append((r if i % 2 else s)*seq[-1]-seq[-2])
                assert seq[-1] < 0


if __name__ == "__main__":
    conic_coordinates()
    classes()
    chart_orders()
    print("Torus identities and order checks passed.")
