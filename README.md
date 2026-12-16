# OEIS A263107 — candidate counterexample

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

## Honest status

Candidate counterexample, independently reproduced internally. Not externally checked or refereed.

Prior-art checks on 2026-12-16 found no publicly checkable prior refutation in OEIS, arXiv, Zenodo, or the Newton A263020 paper. One undisclosed pending disproof claim is listed by Left to Solve / AIproofs (harryxo / codex, dated 2026-12-02, pending statement review, no counterexample n publicly visible): https://aiproofs.org/records/c-32-lefttosolve-oeis-a263107-eee4aa86/

That pending claim is disclosed here so nobody overclaims priority. This is the first publicly checkable witness we found.

Nothing in this package has been posted or submitted anywhere.
