# Congruence obstructions for F_n + F_{n+d} = x^2, d odd (Appendix A).
# Expected output: 40 residue classes of d modulo 302400.
# Runtime: about 3 minutes. Requires numpy.

import numpy as np
from math import lcm

def fib_pair(k, m):                    # (F_k, F_{k+1}) mod m
    a, b = 0, 1
    for bit in bin(k)[2:]:
        c = (a * ((2*b - a) % m)) % m
        d = (a*a + b*b) % m
        a, b = (c, d) if bit == '0' else (d, (c + d) % m)
    return a, b

def primes_upto(N):
    s = np.ones(N + 1, bool); s[:2] = False
    for i in range(2, int(N**.5) + 1):
        if s[i]: s[i*i::i] = False
    return [int(p) for p in np.nonzero(s)[0]]

def moduli(P, N=200000, Qmax=10**6):   # largest p^e <= Qmax with pi(p^e) | P
    ms = []
    for p in primes_upto(N):
        q, best = p, None
        while q <= Qmax and fib_pair(P, q) == (0, 1):
            best, q = q, q * p
        if best: ms.append(best)
    return ms

def surviving(P, block=512):
    tabs = []
    for q in moduli(P):
        Fq = np.zeros(P, np.int64); Fq[1] = 1
        for i in range(2, P): Fq[i] = (Fq[i-1] + Fq[i-2]) % q
        qr = np.zeros(q, bool); qr[(np.arange(q, dtype=np.int64)**2) % q] = True
        tabs.append((q, Fq, qr))
    n, S = np.arange(P), set()
    odd = np.arange(1, P, 2)
    for s in range(0, len(odd), block):
        rs = odd[s:s+block]
        alive = np.ones((P, len(rs)), bool)
        for q, Fq, qr in tabs:
            keep = alive.any(axis=0)
            rs, alive = rs[keep], alive[:, keep]
            if len(rs) == 0: break
            alive &= qr[(Fq[:, None] + Fq[(n[:, None] + rs[None, :]) % P]) % q]
        S |= {int(r) for r in rs[alive.any(axis=0)]}
    return S

Ps = [20160, 30240, 50400]
SP = {P: surviving(P) for P in Ps}
Lam = lcm(*Ps)
S = sorted({r + 50400*t for r in SP[50400] for t in range(Lam // 50400)
            if all((r + 50400*t) % P in SP[P] for P in Ps)})
print(len(S), [r if r <= Lam//2 else r - Lam for r in S])
