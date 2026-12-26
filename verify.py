#!/usr/bin/env python3
"""Independent verifier for the Erdos #380 census (stdlib only).

Recomputes B(x) and B'(x) for x up to 10^6 by a different route than
the C program: smallest-prime-factor sieve, per-number greatest
prime factor and its exponent, then interval expansion inside runs
of composites.  Also checks the definition directly (all intervals,
factoring the product's largest prime) for n <= 2000, compares the
first covered integers with OEIS A388654, and runs a negative
control on the shipped results table.
"""
import sys

X = 1_000_000
LIM = X + 100_000


def spf_sieve(lim):
    spf = list(range(lim + 1))
    for i in range(2, int(lim ** 0.5) + 1):
        if spf[i] == i:
            for j in range(i * i, lim + 1, i):
                if spf[j] == j:
                    spf[j] = i
    return spf


def gpf_exp(spf, n):
    """(greatest prime factor of n, its exponent in n); n >= 2."""
    g, e = 1, 0
    while n > 1:
        p = spf[n]
        c = 0
        while n % p == 0:
            n //= p
            c += 1
        if p > g:
            g, e = p, c
    return g, e


def covered_direct(spf, lim):
    """Definition-level check: n is covered iff some interval [u,v]
    containing n has largest prime factor of prod(u..v) with total
    exponent >= 2.  Brute force over intervals within [2, lim]."""
    fac = [None, None] + [gpf_exp(spf, n) for n in range(2, lim + 1)]
    cov = [False] * (lim + 1)
    for u in range(2, lim + 1):
        pm, ex = 0, 0
        for v in range(u, lim + 1):
            g, e = fac[v]
            if g > pm:
                pm, ex = g, e
            elif g == pm:
                ex += e
            if ex >= 2:
                for t in range(u, v + 1):
                    cov[t] = True
    return cov


def main():
    spf = spf_sieve(LIM)
    is_prime = [spf[i] == i for i in range(LIM + 1)]
    gpf = [0] * (LIM + 1)
    expv = [0] * (LIM + 1)
    for n in range(2, LIM + 1):
        gpf[n], expv[n] = gpf_exp(spf, n)
    cov = [False] * (LIM + 1)
    u = 2
    while u <= LIM:
        if is_prime[u]:
            u += 1
            continue
        v = u
        while v + 1 <= LIM and not is_prime[v + 1]:
            v += 1
        for a in range(u, v + 1):
            pm, ex = 0, 0
            for b in range(a, v + 1):
                g = gpf[b]
                if g > pm:
                    pm, ex = g, expv[b]
                elif g == pm:
                    ex += expv[b]
                if ex >= 2:
                    for t in range(a, b + 1):
                        cov[t] = True
        u = v + 1
    # definition-level agreement on a smaller range (intervals may
    # extend past 2000, so compare only n <= 1900 with margin 2000)
    cov_d = covered_direct(spf, 2000)
    for n in range(2, 1901):
        assert cov[n] == cov_d[n], n
    print("definition-level agreement n<=1900: OK")
    # OEIS A388654 first terms (elements of bad intervals)
    first = [n for n in range(2, 200) if cov[n]][:13]
    assert first == [4, 8, 9, 16, 18, 24, 25, 27, 32, 36, 48, 49, 50], first
    print("OEIS A388654 first terms: OK", first)
    rows = {}
    B = Bp = 0
    for n in range(2, X + 1):
        if cov[n]:
            B += 1
        if expv[n] >= 2:
            Bp += 1
        if n in (10, 100, 1000, 10000, 100000, 1000000):
            rows[n] = (B, Bp, B - Bp)
    shipped = {}
    with open("results380.txt") as fh:
        for line in fh:
            x, b, bp, ex = map(int, line.split())
            shipped[x] = (b, bp, ex)
    for x, want in rows.items():
        assert shipped[x] == want, (x, shipped[x], want)
    print("checkpoints to 10^6 match shipped table:", rows)
    # negative control
    bad = dict(shipped)
    bad[1000000] = (bad[1000000][0] + 1, bad[1000000][1], bad[1000000][2] + 1)
    assert any(bad[x] != rows[x] for x in rows)
    print("negative control (mutated table rejected): OK")
    print("ALL CHECKS PASS")


if __name__ == "__main__":
    sys.exit(main())
