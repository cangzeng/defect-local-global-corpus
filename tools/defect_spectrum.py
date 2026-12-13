#!/usr/bin/env python3
"""defect_spectrum.py — exact census of the defect factor Dr(G) on small finite groups.

Why this file: three of the five volumes in this corpus rest on one quantity,

    Dr(G) = ||H1(Fr, G)|| / |G|^(r-1),

the number of simultaneous-conjugacy classes of r-tuples divided by |G|^(r-1). C:§3.1
and E:§3.1 give a Burnside closed form for it. A closed form can be checked exactly, on
small groups, with integer arithmetic only — no floating point, no vendored data, no
network.

Scope discipline (learned on the first draft of this file): this script checks the
IDENTITY only, not the volume's sharp constant. The extracted text of E:Theorem-1 is lossy
exactly at the exponent, and a checker built on a guessed exponent manufactures violations:
the first draft guessed (2r+3) and printed a false "violation of the theorem" for D4 at r=3.

That constant has since been resolved from a RENDERED page rather than from extracted text:
it is (2^r+3)|G|/(4*2^r), with equality iff |G:Z(G)| = 4. See
docs/V-P1-E-THEOREM1-2026-12-13.md; the bound is checked there by
tools/defect_theorem1_check.py, which fails when the misread constant is substituted.

This file still does not check the bound, on purpose: one script, one claim. Mixing an
identity census with a bound check is how the first draft produced a false violation.

What is checked, per group and per r:
  1. the group itself: closure, identity, inverses, order          (the ruler first)
  2. r = 1 conjugacy class counts against the textbook values      (the ruler again)
  3. brute-force count of simultaneous-conjugacy classes of G^r
  4. Burnside closed form (1/|G|^r) * sum_g |C_G(g)|^r
  5. equality of 3 and 4 as an exact rational (cross-multiplied, integers only)
  6. rho-spectrum: multiplicity of the value 1 equals |Z(G)|

Usage:  python3 tools/defect_spectrum.py
Exit 0 iff every check holds on every group. Deterministic: no RNG, ordered output.
"""
import itertools
import sys
from fractions import Fraction

# ---------------------------------------------------------------- groups as perms


def compose(p, q):
    """(p*q)(i) = p[q[i]]."""
    return tuple(p[q[i]] for i in range(len(q)))


def inverse(p):
    r = [0] * len(p)
    for i, v in enumerate(p):
        r[v] = i
    return tuple(r)


def closure(n, gens):
    ident = tuple(range(n))
    seen = {ident}
    frontier = [ident]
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


def all_even_perms(n):
    out = []
    for p in itertools.permutations(range(n)):
        seen = [False] * n
        cycles = 0
        for i in range(n):
            if not seen[i]:
                cycles += 1
                j = i
                while not seen[j]:
                    seen[j] = True
                    j = p[j]
        if (n - cycles) % 2 == 0:
            out.append(tuple(p))
    return sorted(out)


def q8_regular_action():
    """Q8 = {±1, ±i, ±j, ±k} as unit quaternions; act on itself by left multiplication."""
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


# ---------------------------------------------------------------- the checks


def ruler(name, G, expected_order):
    problems = []
    ident = tuple(range(len(G[0])))
    if ident not in G:
        problems.append("identity missing")
    if len(G) != expected_order:
        problems.append("order %d != expected %d" % (len(G), expected_order))
    gs = set(G)
    for x in G:
        if inverse(x) not in gs:
            problems.append("no inverse for %r" % (x,))
            break
    closed = True
    for x in G:
        for y in G:
            if compose(x, y) not in gs:
                closed = False
                break
        if not closed:
            break
    if not closed:
        problems.append("not closed under composition")
    return problems


def center(G):
    return [g for g in G if all(compose(g, x) == compose(x, g) for x in G)]


def centralizer_size(G, g):
    return sum(1 for x in G if compose(g, x) == compose(x, g))


def count_classes(G, r):
    seen = set()
    count = 0
    for tup in itertools.product(G, repeat=r):
        if tup in seen:
            continue
        count += 1
        for g in G:
            gi = inverse(g)
            seen.add(tuple(compose(compose(g, x), gi) for x in tup))
    return count


def rho_spectrum(G):
    vals = {}
    for g in G:
        v = Fraction(centralizer_size(G, g), len(G))
        vals[v] = vals.get(v, 0) + 1
    return vals


def main():
    groups = [
        ("S3", closure(3, [(1, 0, 2), (1, 2, 0)]), 6, 3),
        ("Q8", q8_regular_action(), 8, 5),
        ("D4", closure(4, [(1, 2, 3, 0), (0, 3, 2, 1)]), 8, 5),
        ("A4", all_even_perms(4), 12, 4),
        ("C6", closure(6, [(1, 2, 3, 4, 5, 0)]), 6, 6),
        ("C2", sorted({(0, 1), (1, 0)}), 2, 2),
    ]
    fails, rows = [], []
    for name, G, exp_order, exp_classes in groups:
        for p in ruler(name, G, exp_order):
            fails.append("%s ruler: %s" % (name, p))
        order, Z = len(G), len(center(G))
        c1 = count_classes(G, 1)
        if c1 != exp_classes:
            fails.append("%s r=1 class count %d != textbook %d" % (name, c1, exp_classes))
        for r in (1, 2, 3):
            classes = count_classes(G, r)
            wash = sum(centralizer_size(G, g) ** r for g in G)
            if classes * order ** r != wash * order ** (r - 1):
                fails.append("%s r=%d identity fails: %d/%d vs %d/%d"
                             % (name, r, classes, order ** (r - 1), wash, order ** r))
            rows.append((name, order, Z, r, classes, wash))
        spec = rho_spectrum(G)
        if spec.get(Fraction(1, 1), 0) != Z:
            fails.append("%s rho: multiplicity of 1 is %d, |Z(G)|=%d"
                         % (name, spec.get(Fraction(1, 1), 0), Z))

    print("group |G| |Z|   r  brute_classes  burnside_sum   Dr = classes/|G|^(r-1)")
    for name, order, Z, r, classes, wash in rows:
        print("%-5s %3d %3d %3d %14d %14d   %s"
              % (name, order, Z, r, classes, wash, Fraction(classes, order ** (r - 1))))
    print()
    print("groups=%d  r=1..3  identities_checked=%d  rulers=%d"
          % (len(groups), len(rows), len(groups)))
    if fails:
        print("FAILURES:")
        for f in fails:
            print("  " + f)
        print("RESULT: DEFECT CENSUS FAILS")
        return 1
    print("RESULT: DEFECT IDENTITY EXACT — brute-force simultaneous-conjugacy count equals "
          "the Burnside closed form on every group and r; rho(1)=|Z(G)| everywhere")
    return 0


if __name__ == "__main__":
    sys.exit(main())
