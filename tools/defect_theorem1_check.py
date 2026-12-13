# -*- coding: utf-8 -*-
"""defect_theorem1_check.py — 独立复算 E:Theorem-1 的锐常数读数。

不算证明，只做两件事：
  1) 用轨道计数（同时共轭）精确算 D_r(G) = |H^1(F_r,G)| / |G|^(r-1)，全程 fractions，无浮点；
  2) 把每个读数与两个候选常数逐一对照：
        pow : D_r(G) <= (2^r + 3)|G| / (4*2^r)   <- PDF 第 2、3 页原文
        lin : D_r(G) <= (2r + 3)|G| / (4*2^r)    <- 抽取文本退化后的误读
  两个读法在 r=1,2 同值（5/8、7/16），r=3 起分叉（11/4 vs 9/4）。

用法：
    python3 tools/defect_theorem1_check.py
    python3 tools/defect_theorem1_check.py --poison     # 人为把 pow 改成 9/4，必须报 VIOL

退出码：0 全部符合 pow 读法；1 出现违反（含 --poison 命中）。
"""
import argparse
import sys
from fractions import Fraction
from itertools import permutations, product


class Grp(object):
    def __init__(self, name, els, mul, inv):
        self.name, self.els, self.mul, self.inv = name, els, mul, inv
        self.n = len(els)

    def conj(self, g, h):
        return self.mul(self.mul(g, h), self.inv(g))


def dihedral(n):
    """D_{2n}：元素 (a, i)，a in Z_n 为旋转，i in {0,1} 为反射位。"""
    els = [(a, i) for a in range(n) for i in range(2)]

    def mul(x, y):
        a, i = x
        b, j = y
        return ((a + (b if i == 0 else -b)) % n, (i + j) % 2)

    def inv(x):
        a, i = x
        return ((-a) % n, 0) if i == 0 else (a, 1)

    return Grp('D%d' % (2 * n), els, mul, inv)


def quaternion():
    els = [(s, a) for s in (1, -1) for a in range(4)]

    def basis_prod(a, b):
        if a == 0:
            return (1, b)
        if b == 0:
            return (1, a)
        if a == b:
            return (-1, 0)
        neg = (a, b) in ((2, 1), (3, 2), (1, 3))
        return (-1 if neg else 1, a ^ b)

    def mul(x, y):
        s1, a = x
        s2, b = y
        s, c = basis_prod(a, b)
        return (s1 * s2 * s, c)

    def inv(x):
        s, a = x
        return (s, 0) if a == 0 else (-s, a)

    return Grp('Q8', els, mul, inv)


def symmetric(n):
    els = list(permutations(range(n)))

    def mul(p, q):
        return tuple(p[q[i]] for i in range(n))

    def inv(p):
        r = [0] * n
        for i, v in enumerate(p):
            r[v] = i
        return tuple(r)

    return Grp('S%d' % n, els, mul, inv)


def alternating(n):
    def sign(p):
        s, p = 1, list(p)
        for i in range(len(p)):
            while p[i] != i:
                j = p[i]
                p[i], p[j] = p[j], p[i]
                s = -s
        return s

    els = [p for p in permutations(range(n)) if sign(p) == 1]

    def mul(p, q):
        return tuple(p[q[i]] for i in range(n))

    def inv(p):
        r = [0] * n
        for i, v in enumerate(p):
            r[v] = i
        return tuple(r)

    return Grp('A%d' % n, els, mul, inv)


def direct(G, H):
    els = [(g, h) for g in G.els for h in H.els]

    def mul(x, y):
        return (G.mul(x[0], y[0]), H.mul(x[1], y[1]))

    def inv(x):
        return (G.inv(x[0]), H.inv(x[1]))

    return Grp('%sxC2' % G.name, els, mul, inv)


def h1_count(G, r):
    """#(G^r 在同时共轭下的轨道数) = |H^1(F_r, G)|。"""
    if r == 1:
        seen, k = set(), 0
        for g in G.els:
            if g in seen:
                continue
            k += 1
            for h in G.els:
                seen.add(G.conj(h, g))
        return k
    seen, k = set(), 0
    for t in product(G.els, repeat=r):
        if t in seen:
            continue
        k += 1
        for g in G.els:
            seen.add(tuple(G.conj(g, x) for x in t))
    return k


def defect(G, r):
    return Fraction(h1_count(G, r), G.n ** (r - 1))


def bound_pow(G, r):
    return Fraction((2 ** r + 3) * G.n, 4 * (2 ** r))


def bound_lin(G, r):
    return Fraction((2 * r + 3) * G.n, 4 * (2 ** r))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--poison', action='store_true',
                    help='把 pow 读法的分子换成 2r+3，预期每一行 EQUALITY 变 VIOL')
    a = ap.parse_args()

    C2 = Grp('C2', [0, 1], lambda x, y: (x + y) % 2, lambda x: x)
    D4 = dihedral(4)
    cases = [(D4, 4), (quaternion(), 3), (symmetric(3), 3),
             (alternating(4), 3), (direct(D4, C2), 3)]

    def bpow(G, r):
        if a.poison:
            return bound_lin(G, r)
        return bound_pow(G, r)

    print('group   r  |H1(F_r)|  D_r(G)   |G|   bound(pow)  bound(lin)  verdict')
    bad = 0
    for G, rmax in cases:
        for r in range(1, rmax + 1):
            v, b1, b2 = defect(G, r), bpow(G, r), bound_lin(G, r)
            tag = 'EQUALITY' if v == b1 else ('ok' if v < b1 else 'VIOL')
            if tag == 'VIOL':
                bad += 1
            print('%-7s %-2d %-9d %-8s %-5d %-11s %-11s %s'
                  % (G.name, r, h1_count(G, r), str(v), G.n, str(b1), str(b2), tag))

    print()
    print('RATIO-CHECK: (2^r+3) vs (2r+3) agree at r=1,2 and split at r>=3')
    print('D3(D4) = %s ; pow bound = %s ; lin bound = %s'
          % (defect(D4, 3), bound_pow(D4, 3), bound_lin(D4, 3)))
    if bad:
        print('RESULT: THEOREM-1 CONSTANT MISMATCH (%d violations)' % bad)
        return 1
    print('RESULT: THEOREM-1 CONSTANT CONSISTENT ((2^r+3)|G|/(4*2^r), equality at |G:Z(G)|=4)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
