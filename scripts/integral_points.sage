# Integral points on E_{d,eps}: Y^2 = X^3 + 20*eps*L_d*X (Appendix B).
# Run in SageMath (tested with 10.9): load("integral_points.sage")

def integral_pts(E):
    try:
        return E.integral_points(), "mwrank"
    except Exception:
        r, R, s, L = pari(E).ellrank(20)
        if r != R:
            return None, "rank not certified"
        base = E.saturation([E(list(p)) for p in L])[0] if r > 0 else []
        return E.integral_points(mw_base=base), "pari ellrank"

def solve_d(d):
    Ld = fibonacci(d-1) + fibonacci(d+1)
    sols = set()
    for eps in [1, -1]:
        E = EllipticCurve([0, 0, 0, 20*eps*Ld, 0])
        pts, method = integral_pts(E)
        if pts is None:
            print(f"d={d} eps={eps} : FAILED ({method})")
            continue
        for P in pts:
            X = ZZ(P[0])
            if X >= 0 and X % 5 == 0 and (X//5).is_square():
                x = (X//5).isqrt()
                N = d + 5 + ceil(2*log(max(x, 1))/log(golden_ratio))
                sols |= {(n, n+d, x) for n in range(-N, N+1)
                         if fibonacci(n) + fibonacci(n+d) == x^2}
    return sorted(sols)

for d in [1, 3, 5, 7, 11, 13, 17, 19, 21]:
    print(d, solve_d(d))

# Check of the ranks obtained with PARI (Gross-Zagier-Kolyvagin)
for d, eps in [(11, 1), (13, -1)]:
    Ld = fibonacci(d-1) + fibonacci(d+1)
    E = EllipticCurve([0, 0, 0, 20*eps*Ld, 0])
    print(d, eps, E.root_number(), E.analytic_rank())
