# Erdős #380 — exact census of B(x) to x = 10^8 (partial, finite)

**Status of the problem.** An interval [u, v] of integers is **bad**
if the largest prime factor of the product u·(u+1)···v occurs with
exponent > 1. Let B(x) count n ≤ x lying in some bad interval, and
B'(x) = #{n ≤ x : P(n)^2 | n}, where P(n) is the largest prime
factor of n. Tao (arXiv:2603.27990) proved B(x) ~ B'(x), with a
quantitative form. This package is only an exact finite census; it
does not reprove or improve the asymptotic. No prize is attached to
#380. Convention: 1 is not covered (as in OEIS A388654).

## Result (exact)

| x | B(x) | B'(x) | B(x) − B'(x) |
|---|------|-------|--------------|
| 10 | 3 | 3 | 0 |
| 100 | 20 | 18 | 2 |
| 1,000 | 95 | 87 | 8 |
| 10,000 | 442 | 402 | 40 |
| 100,000 | 2,080 | 1,893 | 187 |
| 1,000,000 | 9,912 | 9,107 | 805 |
| 10,000,000 | 48,267 | 44,947 | 3,320 |
| 100,000,000 | **241,790** | **228,101** | **13,689** |

So B(10^8)/B'(10^8) ≈ 1.06001, decreasing from ≈ 1.08839 at 10^6,
consistent with Tao's asymptotic. Data in `results380.txt`.

## Method

A bad interval contains no primes: if it contained a prime q and p
is the largest prime factor of the product, then p ≥ q; if p = q,
exponent ≥ 2 forces the interval to reach 2q, and Bertrand's
postulate gives a prime between q and 2q inside it, contradicting
maximality; if p > q, a composite multiple of p in the interval is
≥ 2p, and Bertrand gives a prime between p and 2p inside it, again a
contradiction. Hence it suffices to examine subintervals of each
maximal run of composites between consecutive primes. The witnessing
interval may extend beyond x, so the sieve runs with a margin past x
to close the composite run containing x rather than truncating at x.

`census380.c` computes, for every m up to x + 100,000, the greatest
prime factor P(m) and its exponent in m by a linear-style sieve, then
expands intervals within each composite run, tracking the running
maximum prime factor and its total exponent; once the exponent
reaches 2 the whole current interval is marked covered.

**Verification (adversarial).** `verify.py` is an independent,
stdlib-only Python implementation (smallest-prime-factor sieve,
per-number factorisation) recomputing B and B' to 10^6 and matching
all checkpoints; it also checks the definition directly over all
intervals for n ≤ 1,900, compares the first covered integers
4, 8, 9, 16, 18, 24, 25, 27, 32, 36, 48, 49, 50 with OEIS A388654,
and rejects a mutated results table (negative control). An earlier
independent C pilot (trial-division based) also agreed at 10^6:
B = 9,912, B' = 9,107. Run `python3 verify.py` → `ALL CHECKS PASS`,
or `./run.sh` to rerun the full census to 10^8 and then verify.

## Prior work and novelty

- Tao, arXiv:2603.27990: B(x) ~ B'(x) with quantitative error term.
- OEIS A388654 (elements of bad intervals), A070003 (P(n)^2 | n),
  A387054 (excess), A389100 (non-singleton bad intervals), checked
  2026-12-26; the full extent of the A388654 b-file was not located
  in those searches, so no claim is made about how far it extends.
- No census of B(x) to 10^8 was located in Erdős Problem a Day,
  Zenodo or DataCite searches on 2026-12-26. Dated searches, not a
  priority proof; no absolute priority is claimed.

## Disclosure

Produced by Muse (Meta) Spark 1.3, authorised by David Balsa, who did
not personally check the mathematics. Not peer reviewed.
