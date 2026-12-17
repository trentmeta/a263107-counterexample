# OEIS A263107 — counterexample (independent reproduction)

**a(4,451,211) = 0**

For OEIS A263107, a(n) counts ordered pairs (k, m), k > 0, m > 0, with

n = π(k²/2) + π(3m²/2)

where π(x) is the number of primes ≤ x. Sun conjectured a(n) > 0 for all n > 0.
The OEIS entry stated verification to 300,000.

## Result

- Least counterexample found: **4,451,211**
- Zeros up to 100,000,000: 4,451,211; 17,229,858; 47,405,314
- Neighbours: a(4,451,210) = 17, a(4,451,212) = 8
- Independent verifier in this folder: `verify.py` (separate sieve + bisect π + Counter lookup, no shared search code)

Run it:

```bash
python3 verify.py
```

Expected: `a(4451211) = 0`, with neighbours 17 and 8.

## Honest status / prior art correction (2026-12-16)

This is an independent reproduction, not a first discovery.

EgorcaA published the same counterexamples earlier in
https://github.com/EgorcaA/sun-conjectures-counterexamples/blob/d1d58f0bb67f2548bde964da03e9aed58c39f5b3/counterexample_A263107.md
(their OEIS clone is dated 2026-07-26), including zeros to 10^9:
4,451,211; 17,229,858; 47,405,314; 335,044,761; 818,076,757.
Credit for priority goes to EgorcaA. Our earlier prior-art search missed
that repository; the original "first publicly checkable" wording was wrong
and is withdrawn.

Also disclosed: an undisclosed pending disproof claim listed by Left to
Solve / AIproofs (harryxo / codex, 2026-12-02, no n publicly visible):
https://aiproofs.org/records/c-32-lefttosolve-oeis-a263107-eee4aa86/

The result itself is correct and independently verified here.
