#!/usr/bin/env python3
"""Independent verification that a(4451211)=0 for OEIS A263107.
Different implementation from search: odd-only plain sieve up to 90M,
primes list + bisect for pi, direct pair counting via Counter lookup.
Also checks neighbours and known pi values."""
import bisect, json, math
from collections import Counter

N0 = 4451211
LIM = 90_000_000
# odd-only sieve: index i <-> number 2i+1
size = LIM // 2
sieve = bytearray(b"\x01") * size
sieve[0] = 0  # 1
for i in range(3, int(LIM**0.5) + 1, 2):
    if sieve[i // 2]:
        start = i * i // 2
        sieve[start::i] = b"\x00" * ((size - 1 - start)//i + 1)
primes = [2] + [2*i+1 for i in range(1, size) if sieve[i]]
del sieve
pi = lambda x: bisect.bisect_right(primes, x)
# sanity: known pi values
assert pi(10) == 4 and pi(100) == 25 and pi(1000) == 168
assert pi(10**6) == 78498 and pi(10**7) == 664579
print(f"primes to {LIM:,}: {len(primes):,}, pi(90M)={pi(LIM):,}")

def values(coef_num, coef_den, nmax):
    vals, k = [], 1
    while True:
        x = coef_num * k * k // coef_den
        if x > LIM:
            break
        v = pi(x)
        if v > nmax:
            # pi(coef k^2) is nondecreasing in k; once > nmax and x large,
            # further k only larger. But confirm monotonic: x increases.
            break
        vals.append((k, v))
        k += 1
    return vals

for n in [N0 - 1, N0, N0 + 1]:
    A = values(1, 2, n)
    B = values(3, 2, n)
    cntB = Counter(v for _, v in B)
    total = sum(cntB[n - v] for _, v in A)
    sols = [(k, m) for k, av in A for m, bv in B if av + bv == n] if total else []
    print(f"a({n}) = {total}  (|A|={len(A)}, kmax={A[-1][0]}, |B|={len(B)}, mmax={B[-1][0]}) sols={sols[:5]}")
    if n == N0:
        result = {"n": n, "a_n": total, "lenA": len(A), "kmax": A[-1][0],
                  "lenB": len(B), "mmax": B[-1][0],
                  "Amax": A[-1][1], "Bmax": B[-1][1]}
# also re-derive a(n)=1 examples from OEIS
for n, (k, m) in [(19, (6, 5)), (100407, (392, 894))]:
    print(n, pi(k*k//2), pi(3*m*m//2), pi(k*k//2) + pi(3*m*m//2))
with open("verify_4451211.json", "w") as f:
    json.dump(result, f, indent=1)
print(result)
