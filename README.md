# Perfect squares that are sums of two Fibonacci numbers with indices of opposite parity

Scripts accompanying the paper by **Pascal Kande Pandi** (AIMS Ghana), which studies

$$F_n + F_{n+d} = x^2, \qquad d \text{ odd},$$

the case of the Luca–Patel problem left open in *On perfect powers that are sums of two Fibonacci numbers* (2018).

## Results

- **Congruence obstruction.** No solution with $n \in \mathbb{Z}$ unless $d$ lies in one of 40 explicit residue classes modulo 302400.
- **Elliptic curves.** Complete list of solutions for $d \in \{1,3,5,7,11,13,17,19,21\}$.
- **Corollary.** For every odd $d \le 30237$, the only solutions with $n \ge 0$ are $(0,1,1)$, $(10,11,12)$, $(1,4,2)$, $(4,7,4)$, $(1,6,3)$, $(4,17,40)$.
- **Search.** $F_n + F_m = x^2$ has exactly 15 solutions with $0 \le n \le m \le 10^4$.

## Contents

| File | Paper | Language | Expected output |
|---|---|---|---|
| `scripts/congruence_obstructions.py` | Appendix A | Python 3 + numpy | 40 classes of $d$ mod 302400 (about 3 min) |
| `scripts/integral_points.sage` | Appendix B | SageMath (tested with 10.9) | Table 1 of the paper |
| `scripts/exhaustive_search.py` | Appendix C | Python 3 + numpy | the 15 solutions with $m \le 10^4$ |

## Usage

```bash
pip install numpy
python3 scripts/congruence_obstructions.py
python3 scripts/exhaustive_search.py
sage scripts/integral_points.sage
```

## Licence

Code released under the MIT licence (see `LICENSE`).
