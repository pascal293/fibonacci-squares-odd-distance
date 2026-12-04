# Exhaustive search of F_n + F_m = x^2 for 0 <= n <= m <= 10^4 (Appendix C).
# Expected output: the 15 known solutions. Runtime: a few seconds. Requires numpy.

import numpy as np
from math import isqrt

def search(M):
    F = [0, 1]
    while len(F) <= M:
        F.append(F[-1] + F[-2])
    mods = [64, 63, 65, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43,
            47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
    tabs = []
    for q in mods:
        qr = np.zeros(q, bool)
        qr[[(i * i) % q for i in range(q)]] = True
        Fq = np.array([f % q for f in F], dtype=np.int64)
        tabs.append((qr, Fq, q))
    sols = []
    for m in range(M + 1):
        ok = np.ones(m + 1, bool)
        for qr, Fq, q in tabs:
            ok &= qr[(Fq[:m + 1] + Fq[m]) % q]
        for n in np.nonzero(ok)[0]:
            s = F[n] + F[m]
            r = isqrt(s)
            if r * r == s:
                sols.append((int(n), m, r))
    return sols

print(search(10**4))
