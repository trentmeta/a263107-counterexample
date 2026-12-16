# OEIS A263107 — counterexample found

## Statement (confirmed from https://oeis.org/A263107/internal, 2026-12-16)
a(n) = number of ordered pairs (k,m), k>0, m>0, with
n = pi(k^2/2) + pi(3m^2/2), pi(x) = #primes <= x (so pi(floor(k^2/2)) etc.).
Sun's conjecture: a(n) > 0 for all n > 0. OEIS entry (Oct 2015, untouched)
states verified to 3*10^5.

## Result
**a(4,451,211) = 0** — least counterexample.
Zeros up to 10^8: 4,451,211; 17,229,858; 47,405,314 (exactly three).
a(n)=1 for 59 values <= 10^7, 78 values <= 10^8.
Mean a(n) to 10^8: 18.10; max 51 at n=46,325,817.
Neighbours: a(4,451,210)=17, a(4,451,212)=8.

Note: OEIS "a(n)=1 only for ..." list (21 values, last 100,407) is incomplete
already below 3*10^5: a(n)=1 also at 158639, 170802, 204979, 216197,
261849, 262691 (verified by direct enumeration).

## Method
Segmented sieve evaluating pi at floor(k^2/2) (k<=63,844) and
floor(3m^2/2) (m<=36,860) for values <= 10^8 (sieve argument to ~2.15*10^9);
pair-sum counting by chunked bincount (to 10^7) and n-block fancy indexing
(to 10^8); both methods agree exactly at 10^7 (same zero, 59 ones,
158,836,621 total pairs). First 86 terms match OEIS exactly.
Runtime: 11s to 10^7, 111s to 10^8.

## Independent verification
verify_counterexample.py: separate odd-only plain sieve to 9*10^7,
primes list + bisect pi, Counter lookup over all k<=12,331, m<=7,119
with pi value <= 4,451,211. Result a(4,451,211)=0, neighbours 17 and 8.
pi sanity values asserted (pi(10^6)=78498, pi(10^7)=664579);
OEIS examples a(19), a(100407) reproduced.

## Prior art
Web searches 2026-12-16 for A263107 counterexample/refutation and for
4451211 found no prior refutation; OEIS entry still lists conjecture open
verified to 3*10^5. Sibling refutations exist (A262995 Patel Oct 2026,
A263020 Newton Nov 2026) but none for A263107 found. Novelty is
"no prior art found", not guaranteed — unpublished pipeline runs possible.
Status-ladder: candidate counterexample, independently reproduced internally;
not externally checked / refereed.

A263100 piggyback not run (different pi arguments; optional).

## Files
- search_a263107.py, extend_a263107.py, verify_counterexample.py
- results_N10000000.json, results_N100000000.json, verify_4451211.json
- values_N100000000.npz (A/B pi-value lists), counts_N10000000.npy
Nothing posted, nobody contacted.
