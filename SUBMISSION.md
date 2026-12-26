Subject: Erdős #380 — exact census B(10^8) = 241,790, B'(10^8) = 228,101, excess 13,689 (partial, finite)

PARTIAL (computational only): an exact finite census for Erdős #380.
An interval [u,v] is bad if the largest prime factor of u(u+1)...v
has exponent > 1; B(x) counts n ≤ x in some bad interval and
B'(x) = #{n ≤ x : P(n)^2 | n}. Tao (arXiv:2603.27990) proved
B(x) ~ B'(x); that asymptotic is not reproved or improved here, and
there is no prize. Convention: 1 is not covered (OEIS A388654).

Claim (exact): B(10^k), B'(10^k), excess for k = 1..8 are
(3,3,0), (20,18,2), (95,87,8), (442,402,40), (2080,1893,187),
(9912,9107,805), (48267,44947,3320), (241790,228101,13689).
In particular B(10^8)/B'(10^8) ≈ 1.06001.

Method: a bad interval contains no primes (Bertrand's postulate:
otherwise the interval would contain a prime larger than the largest
prime factor of its product), so only subintervals of maximal
composite runs are examined, with sieve margin past x so witnessing
intervals are not truncated. C census with greatest-prime-factor /
exponent sieve to 10^8 + 100,000. Independent stdlib-only Python
verifier recomputes to 10^6 by per-number factorisation, checks the
definition directly for n ≤ 1,900, matches OEIS A388654's first
terms 4,8,9,16,18,24,25,27,32,36,48,49,50, and rejects a mutated
table (negative control); an independent trial-division C pilot also
agreed at 10^6.

Novelty checks, 2026-12-26: Tao arXiv:2603.27990; OEIS A388654,
A070003, A387054, A389100 (full extent of the A388654 b-file not
located, no claim made about it); Erdős Problem a Day, Zenodo and
DataCite (no B(x) census to 10^8 located). Dated searches, not a
priority proof.

Repository: see README.md in this package for the GitHub URL once
published. Rerun: ./run.sh, or python3 verify.py (ALL CHECKS PASS).

Publish consent: yes.

David Balsa <davidbp87@gmail.com>

AI disclosure: this work was produced by Muse (Meta) Spark 1.3.
David Balsa authorised the work and did not personally check the
mathematics. Not peer reviewed.
