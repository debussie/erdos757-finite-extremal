"""
structs.py -- exact handling of "midpoint structures" printed by enum_gadgets.

A structure for r interior points is a list [(a_1,c_1),...,(a_r,c_r)], meaning the 3-AP
(x_{a_i}, x_i, x_{c_i}) for every interior index i (indices 0..r+1 in sorted order).
solve_structure returns the unique solution with x_0 = 0, x_{r+1} = 1 as Fractions and
the primitive integer set.
"""
from fractions import Fraction
from math import gcd, lcm
from core import *


def solve_linear(rows, rhs):
    """Exact Gauss-Jordan over Q.  rows: list of lists of Fractions.  Returns (solution or None, rank)."""
    m = len(rows)
    n = len(rows[0]) if m else 0
    M = [list(map(Fraction, rows[i])) + [Fraction(rhs[i])] for i in range(m)]
    piv = []
    rnk = 0
    for col in range(n):
        pr = None
        for i in range(rnk, m):
            if M[i][col] != 0:
                pr = i
                break
        if pr is None:
            continue
        M[rnk], M[pr] = M[pr], M[rnk]
        inv = 1 / M[rnk][col]
        M[rnk] = [v * inv for v in M[rnk]]
        for i in range(m):
            if i != rnk and M[i][col] != 0:
                f = M[i][col]
                M[i] = [a - f * b for a, b in zip(M[i], M[rnk])]
        piv.append(col)
        rnk += 1
    for i in range(rnk, m):
        if M[i][n] != 0:
            return None, rnk
    if rnk < n:
        return None, rnk
    sol = [None] * n
    for i, c in enumerate(piv):
        sol[c] = M[i][n]
    return sol, rnk


def solve_structure(struct):
    r = len(struct)
    rows, rhs = [], []
    for i, (a, c) in enumerate(struct, start=1):
        row = [Fraction(0)] * r
        b = Fraction(0)
        row[i - 1] -= 2
        for z in (a, c):
            if z == 0:
                pass
            elif z == r + 1:
                b -= 1
            else:
                row[z - 1] += 1
        rows.append(row)
        rhs.append(b)
    sol, rnk = solve_linear(rows, rhs)
    if sol is None:
        return None
    x = [Fraction(0)] + sol + [Fraction(1)]
    return x


def to_int_set(x):
    den = 1
    for v in x:
        den = lcm(den, v.denominator)
    A = [int(v * den) for v in x]
    g = 0
    for v in A:
        g = gcd(g, v - A[0])
    A = [(v - A[0]) // g for v in A]
    return A


def canon(A):
    """Canonical form of an integer set up to affine maps (translate, scale, reflect)."""
    A = sorted(A)
    g = 0
    for v in A:
        g = gcd(g, v - A[0])
    B = [(v - A[0]) // g for v in A]
    Cm = sorted(B[-1] - v for v in B)
    return tuple(min(B, Cm))


def parse_line(line):
    """'G alpha=7 : 0,3 1,5 ... | pairs (1,2) (2,1)' -> (struct, pairs)"""
    head, _, tail = line.partition("|")
    toks = head.split(":")[1].split()
    struct = [tuple(int(t) for t in tok.split(",")) for tok in toks]
    pairs = []
    if "pairs" in tail:
        for tok in tail.replace("pairs", "").split():
            p, q = tok.strip("()").split(",")
            pairs.append((int(p), int(q)))
    return struct, pairs
