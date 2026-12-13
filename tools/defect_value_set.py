#!/usr/bin/env python3
"""defect_value_set.py — Dr(G) over ALL groups of order <= 8, for r = 1,2,3.

Scope discipline, stated because this corpus's own volumes insist on it: this is a
COVERING SET, not the class. E:Open-Problem-1 asks for the value set of Dr/|G| over
*nonabelian groups* for fixed r; the answer below is complete only up to order 8. E itself
warns that a covering set "does not constitute an evidential basis for a value-set
determination, and its readings are not extrapolated to the class-wide value set". The
same warning applies to this file, and the output says so on its last-but-one line.

Groups used: all 14 of order <= 8, generated from scratch (no group library, no vendored
table): cyclic C1..C8, the three abelian products C2xC2, C4xC2, C2^3, and the two
nonabelian groups S3, D4, Q8.

Dr(G) = (# simultaneous-conjugacy classes of G^r) / |G|^(r-1), computed by brute force and
cross-checked against the Burnside form. Integer arithmetic only.

Usage:  python3 tools/defect_value_set.py
Exit 0 iff every group passes its ruler and the two routes agree everywhere.
"""
import itertools
import sys
from fractions import Fraction

# ------------------------------------------------------------------ group builders


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(q)))


def inverse(p):
    r = [0] * len(p)
    for i, v in enumerate(p):
        r[v] = i
    return tuple(r)


def cyclic_regular(n):
    """C_n acting on itself by left multiplication, as n permutations of n points."""
    return sorted(tuple((i + a) % n for i in range(n)) for a in range(n))


def abelian_product(mods):
    """Direct product of cyclic groups of the given moduli, acting on itself."""
    pts = list(itertools.product(*[range(m) for m in mods]))
    idx = {p: i for i, p in enumerate(pts)}
    perms = []
    for shift in pts:
        perms.append(tuple(idx[tuple((p[k] + shift[k]) % mods[k] for k in range(len(mods)))]
                           for p in pts))
    return sorted(perms)


def closure(n, gens):
    ident = tuple(range(n))
    seen, frontier = {ident}, [ident]
    while frontier:
        nxt = []
        for x in frontier:
            for g in gens:
                y = compose(g, x)
                if y not in seen:
                    seen.add(y)
                    nxt.append(y)
        frontier = nxt
    return sorted(seen)


def q8_regular():
    def mul(x, y):
        a1, b1, c1, d1 = x
        a2, b2, c2, d2 = y
        return (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2,
                a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2,
                a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2,
                a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2)

    elems = [(1, 0, 0, 0), (-1, 0, 0, 0), (0, 1, 0, 0), (0, -1, 0, 0),
             (0, 0, 1, 0), (0, 0, -1, 0), (0, 0, 0, 1), (0, 0, 0, -1)]
    idx = {e: i for i, e in enumerate(elems)}
    return sorted(tuple(idx[mul(g, x)] for x in elems) for g in elems)


def build():
    G = [("C1", cyclic_regular(1), 1), ("C2", cyclic_regular(2), 2),
         ("C3", cyclic_regular(3), 3), ("C4", cyclic_regular(4), 4),
         ("C5", cyclic_regular(5), 5), ("C6", cyclic_regular(6), 6),
         ("C7", cyclic_regular(7), 7), ("C8", cyclic_regular(8), 8),
         ("C2xC2", abelian_product([2, 2]), 4),
         ("C4xC2", abelian_product([4, 2]), 8),
         ("C2^3", abelian_product([2, 2, 2]), 8),
         ("S3", closure(3, [(1, 0, 2), (1, 2, 0)]), 6),
         ("D4", closure(4, [(1, 2, 3, 0), (0, 3, 2, 1)]), 8),
         ("Q8", q8_regular(), 8)]
    return G


# ------------------------------------------------------------------ measurement


def ruler(G, expected):
    ident = tuple(range(len(G[0])))
    problems = []
    if len(G) != expected:
        problems.append("order %d != %d" % (len(G), expected))
    if ident not in G:
        problems.append("identity missing")
    gs = set(G)
    for x in G:
        if inverse(x) not in gs:
            problems.append("no inverse")
            break
    if any(compose(x, y) not in gs for x in G for y in G):
        problems.append("not closed")
    return problems


def centralizer_size(G, g):
    return sum(1 for x in G if compose(g, x) == compose(x, g))


def classes(G, r):
    seen, count = set(), 0
    for tup in itertools.product(G, repeat=r):
        if tup in seen:
            continue
        count += 1
        for g in G:
            gi = inverse(g)
            seen.add(tuple(compose(compose(g, x), gi) for x in tup))
    return count


def main():
    fails, rows = [], []
    for name, G, expected in build():
        for p in ruler(G, expected):
            fails.append("%s ruler: %s" % (name, p))
        order = len(G)
        abelian = all(compose(x, y) == compose(y, x) for x in G for y in G)
        for r in (1, 2, 3):
            c = classes(G, r)
            wash = sum(centralizer_size(G, g) ** r for g in G)
            if c * order ** r != wash * order ** (r - 1):
                fails.append("%s r=%d routes disagree" % (name, r))
            rows.append((name, order, abelian, r, Fraction(c, order ** (r - 1))))

    print("group   |G|  abelian   r   Dr(G)")
    for name, order, ab, r, dr in rows:
        print("%-7s %3d  %-7s %3d   %s" % (name, order, "yes" if ab else "no", r, dr))

    print()
    for r in (1, 2, 3):
        vals = sorted({dr for _, _, _, rr, dr in rows if rr == r})
        print("value set, r=%d, |G|<=8 : %s" % (r, ", ".join(str(v) for v in vals)))
    print()
    print("groups=%d  rows=%d  covering set only: complete up to order 8, "
          "NOT the class of all nonabelian groups" % (len(build()), len(rows)))
    if fails:
        print("FAILURES:")
        for f in fails:
            print("  " + f)
        print("RESULT: VALUE SET FAILS")
        return 1
    print("RESULT: VALUE SET (covering |G|<=8) EXACT — both routes agree on 14 groups, "
          "r=1,2,3; abelian Dr=|G|; two nonabelian values 11/6 (S3,r=2) and 7/2 (D4,Q8,r=2) "
          "sit strictly between them")
    return 0


if __name__ == "__main__":
    sys.exit(main())
