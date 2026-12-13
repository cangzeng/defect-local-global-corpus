Local–Global Defects C: Fine Theory of the Defect
Factor——Spectral Characterization, Central Limit,
and Unboundedness
Zhou Changzheng, Zhou Ziqing
ziqing-zhou@outlook.com
November 11, 2026
Abstract
This paper systematically develops the fine structure of the defect factor
Dr(G) = ∥H1(Fr, G)∥ |G|r−1
of finite groups, where H1(Fr, G) is the set of conjugacy orbits of representations
of the free group of rank r. Six theorems are proved. First, the Burnside closed
form: ∥H1(Fr, G)∥ = (1/|G|) ∑︁ g |CG(g)|r. Second, the spectral characterization:
Dr(G) = ∑︁ g ρG(g)r (with ρG(g) = |CG(g)|/|G|), whence Dr is strictly monotone in
r (strictly decreasing for non-abelian groups, with equality characterizing abelian-
ity), D1 is the number of conjugacy classes, the limit is |Z(G)|, and Dr ≡ |G|
if and only if G is abelian. Third, the central limit sandwich: Dr converges to
|Z(G)| at a geometric rate governed by maxg /∈Z ρ(g) ≤ 1/2, with explicit rational
inequalities on both sides. Fourth, the duality inequality: the commuting proba-
bility cp(G) and D2 satisfy |G| · cp2 ≤ D2 ≤ |G| · cp, with equality characterizing
abelianity; combined with Gustafson’s theorem (cp ≤ 5/8) this yields D2 ≤ 5|G|/8,
but this paper simultaneously proves that no absolute constant upper bound of
Gustafson type exists on the defect side——the generalized dihedral family has D2
diverging linearly with D2/n → 1/4; and the projective special linear group fam-
ily gives a self-contained estimate showing that the infimum of D2 is 1 and is not
attained. Fifth, the exact formula for the generalized dihedral family: for odd n,
Dr(Dih(Cn)) = 1+(n−1)/2r+n(1/n)r, and for even n, Dr = 2+(n−2)/2r+n(2/n)r.
Sixth, the representation-theoretic reading:
D2(G) = 1 |G| ∑︂ χ,ψ ⟨|χ|2,|ψ|2⟩,
that is, the mean over all pairs of the inner products of squared character moduli.
Six groups of machine checks (two-path mutual verification, asymptotic sandwich,
dihedral family closed form, character inner products, duality inequality, asset veri-
fication) close exactly on ten families of finite groups and on the full dihedral family.
Negative asset registration: the naive extrapolation that “the minimum defect of
non-abelian groups is 11/6” is refuted by D2(A5) = 77/60 (the minimum within the
covering set; the global infimum is 1 and is not attained, see Section 5.3); semidirect
1
products do not preserve multiplicativity; the equality family is completely charac-
terized. Keywords: defect factor; non-abelian cohomology; commuting probabil-
ity; conjugacy classes; Gustafson’s theorem; finite group representations
1 Introduction
1.1 The Problem
The defect factor of the local–global passage
Dr(G) = ∥H1(Fr, G)∥ |G|r−1
measures the deviation of rough isomorphism class counting” from weighted counting”; its
basic existence-level properties (always at least 1, multiplicativity, abelianity detection)
are known. The question of this paper is: what is the fine structure of this factor?
Concretely, what controls the decay of Dr as r increases? What is the relation between
D2 and the classical commuting probability (the probability that two random elements
of a group commute)? Does a constant upper bound theorem of Gustafson type exist on
the defect side? These questions are not posed out of thin air. The spectral structure
of Dr unifies the three classical invariants——the number of conjugacy classes k(G),
the commuting probability cp(G), and the center |Z(G)|——as three sections of a single
spectrum ∑︁ ρr (the section r = 1, the dual quantity at r = 2, and the limit as r → ∞),
so that the inequalities among them become corollaries of spectral properties rather than
isolated combinatorial facts.
2
From centralizers to defect moments
Finite group G
Centralizer sizes |CG(g)|
ρ(g) = |CG(g)|/|G| spectrum
Moments Dr(G) = ∑︁ g ρ(g)r
r = 1: D1 = k(G) (conjugacy classes)
r = 2: D2 is dual to cp(G)
(commuting probability)
r → ∞: limr Dr = |Z(G)| (center size)
Legend: blue boxes are structural inputs;
green boxes are the three spectral sec-
tions emphasized in the main theorems.
Figure 1: Spectral pipeline linking centralizers, the ρ spectrum, and the defect moments
Dr.
1.2 Background
The study of commuting probability began with the statistical group theory series of
Erd˝os and Tur’an; Gustafson proved that cp ≤ 5/8 for non-abelian finite groups and
characterized the equality case (central index 4). Lescot established the isoclinism classi-
fication framework for commuting probability. Lower bounds for the number of conjugacy
classes were advanced by Gallagher and Pyber. Burnside’s orbit counting lemma is the
direct source of the closed forms in this paper. Standard tools of finite group repre-
sentation theory (column orthogonality relations) provide the representation-theoretic
reading of D2. In the direction of tuple counting, Kaur–Prajapati–Prasad established
generating-function invariants for simultaneous conjugacy classes, including the isoclinic
3
invariance of the normalized spectrum (cited in the open problems of this paper). On
the defect factor side, the existence theorems at the definitional level (weighted identity,
multiplicativity) have already been established.
1.3 Contributions
This paper has five contributions. (1) The spectral characterization theorem (Theorem
3.2 in Chapter 3): Dr(G) = ∑︁ g ρG(g)r, unifying the three classical invariants as spectral
sections, with the equality case of monotonicity completely characterizing abelianity. (2)
The central limit sandwich (Theorem 4.1 in Chapter 4): the geometric rate is explicit,
and the rate constant is the largest ρ value outside the center. (3) The duality inequality
and unboundedness (Theorems 5.1 and 5.2 in Chapter 5): the two-sided relation between
D2 and cp; no Gustafson-type theorem exists on the defect side, with the generalized
dihedral family as a witness of linear divergence, and the infimum structure of D2 closed
by the note in Section 5.3. (4) The exact formula for the generalized dihedral family
(Theorem 6.1 in Chapter 6): closed forms covering both the odd and even cases. (5) The
representation-theoretic reading (Theorem 7.1 in Chapter 7): D2 equals the mean over
all pairs of inner products of squared character moduli, including the algebraic-number
instance of A5.
1.4 Boundary Declaration
Five boundaries are explicitly stated throughout the paper. First, all theorems in this pa-
per are restricted to finite groups; measure-theoretic versions for infinite compact groups
do not belong to this layer. Second, the equality characterization of Dr is complete:
Dr+1 = Dr if and only if G is abelian (Theorem 3.2(ii) in Chapter 3, asset N-C4); the
remaining extremal structure questions are listed in Section 10.2. Third, the witnesses
for the no-go assets are concrete groups (A5, the dihedral family); no general structural
criterion is given. Fourth, the machine checks cover ten families of finite groups and the
dihedral family for n ≤ 16; families of larger order are covered only by the theorems;
extremal readings within the covering set must not be extrapolated to global extrema.
Fifth, in the representation-theoretic reading of D2, the combinatorial meaning of the
inner product matrix (its relation to tensor product multiplicities) is only stated; deeper
corollaries are not developed.
1.5 Structure
Chapter 2 is the machine-check ledger (a standalone chapter that discloses all numeri-
cal and structural verification in a centralized manner). Chapter 3 proves the Burnside
closed form and the spectral characterization. Chapter 4 proves the central limit sand-
wich. Chapter 5 treats the duality with commuting probability, unboundedness, and the
infimum note. Chapter 6 gives the dihedral family formula and its reading table. Chapter
7 gives the representation-theoretic reading. Chapter 8 summarizes the machine-check
readings. Chapter 9 registers the negative assets. Chapter 10 concludes and lists open
problems. Appendices A–D are placed at the very end; the Remark statement and Ref-
erences are placed immediately before Appendix A.
4
2 The Machine-Check Ledger
This chapter discloses all numerical and structural verification in a centralized manner
and stands as an independent chapter. Environment: Python 3.12 and sympy, with
exact integer, rational, and algebraic-number arithmetic; floating point is never used
as evidence and serves only for mutual-check reconciliation; all asymptotic and devia-
tion readings are registered as exact fractions, with floating point for display only. The
weighting convention of this paper is the groupoid cardinality summed over conjugacy
orbits (isomorphism classes); quantities summed object by object (object-weighted sums)
are recorded separately and are not used as the denominator of Dr. The correspondence
of items to the theorems and formulas of the main text is noted within each item. Finite
groups are implemented as abstract multiplication tables, and all computations are deter-
ministic exact arithmetic. MC-C1 (two-path verification of the Burnside closed
form). Content: consistency between the closed form of orbit counting under the conju-
gacy action and enumeration. Method: two-path mutual verification by exact centralizer
counting and full enumeration of Gr. Input: ten families of finite groups (cyclic groups of
order two, three, and six; the Klein four-group; the symmetric group on three letters; the
dihedral group of order eight; the dihedral group of order sixteen; the dihedral group of
order ten; the alternating group on four letters; the alternating group on five letters), with
r ∈ {1, 2, 3}. Output: (1/|G|) ∑︁ g |C(g)|r and the enumerated orbit count agree on all 30
items. Verdict: passed. Correspondence: Theorem 3.1 in Chapter 3. MC-C2 (spectral
characterization, monotonicity, and central limit). Content: the spectral formula
of the defect factor, strict monotonicity, and the asymptotic sandwich. Method: exact
rational values of ρ(g) = |C(g)|/|G|, computed pointwise for r = 1, . . . , 12. Input: the
same ten families as MC-C1. Output: ∑︁ g ρ(g)r agrees with the Burnside closed form
divided by |G|r−1; Dr is non-increasing in r, and all non-abelian samples satisfy strict
decrease Dr+1 < Dr (r = 1, . . . , 11); non-abelian families satisfy the sandwich
|Z(G)| + mr−1(|G| · cp − |Z(G)|) ≤ Dr ≤ |Z(G)| + M r−1(|G| · cp − |Z(G)|),
where m, M are the minimum and maximum of ρ outside the center; exact fractional
deviation readings at r = 12: S3 gives 179195/362797056 (about 4.9 × 10−4, upper-
bound deviation 1/1024 ≈ 9.8 × 10−4), D8 gives 3/2048 (about 1.5 × 10−3, equal to the
upper-bound deviation, tight), and A5 gives 102027701/36279705600000000000 (about
2.8 × 10−12, reflecting the rate M = 1/12); abelian families have Dr identically |G|. Ver-
dict: passed. Correspondence: Theorem 3.2 in Chapter 3, Theorem 4.1 in Chapter 4,
asset N-C4. MC-C3 (exact formula for the generalized dihedral family). Con-
tent: the closed form of the defect factor for Dih(Cn) and asymptotic readings. Method:
direct computation for n = 3, . . . , 16 compared with the formula. Input: n = 3, . . . , 16,
r ∈ {1, 2, 3, 8}. Output: all 56 items agree; for odd n, Dr = 1 + (n − 1)/2r + n(1/n)r,
and for even n, Dr = 2 + (n − 2)/2r + n(2/n)r; the D2 sequence for n = 3, . . . , 15
is 11/6, 7/2, 11/5, 11/3, 37/14, 4, 28/9, 22/5, 79/22, 29/6, 53/13, 37/7, 137/30; asymptotic
readings: D2/n → 1/4, and D2 − n/4 → 3/4 (odd n), → 3/2 (even n), with linear
divergence coefficient 1/4. Verdict: passed. Correspondence: Theorem 6.1 in Chap-
ter 6. MC-C4 (inner product formula for squared character moduli). Con-
tent: the representation-theoretic reading of D2. Method: exact (algebraic-number)
inner product computation of squared character moduli. Input: the rational tables of
S3 and A4, and the algebraic-number table of A5 containing the golden ratio. Output:
5
(1/|G|) ∑︁ χ,ψ⟨|χ|2,|ψ|2⟩ = 11/6, 11/6, 77/60, agreeing digit by digit with the Burnside
values; the intermediate expression for A5,
√
5
4
/600 +
√
5
2
/60 + 139/120, reduces via√
5
2
= 5 to exactly 77/60. Verdict: passed. Correspondence: Theorem 7.1 in Chapter 7.
MC-C5 (duality inequality and Gustafson shadow). Content: the inequality chain
between D2 and the commuting probability, and the unboundedness witness. Method:
exact rational comparison of cp and D2. Input: six families of non-abelian groups. Out-
put: |G| · cp2 < D2 < |G| · cp holds strictly in all cases; cp ≤ 5/8 (Gustafson’s bound)
holds in all cases, with D4 attaining equality 5/8——consistent with the classical clas-
sification of the Gustafson equality case (groups of central index 4); the no-go witness
D2(A5) = 77/60 < 11/6. Verdict: passed. Correspondence: Theorems 5.1 and 5.2 in
Chapter 5. MC-C6 (asset verification). Content: numerical witnesses for two asset-
level assertions. Input: ten families of non-abelian groups (pointwise for r = 1, . . . , 11)
and the entire covering set (ten families plus the dihedral family for n ≤ 16). Output: all
non-abelian samples satisfy Dr+1 < Dr (r = 1, . . . , 11), providing numerical witnesses for
the equality characterization (corresponding to asset N-C4); within the covering set the
minimum of D2 is 77/60 for A5 (corresponding to the covering-set convention of asset N-
C2); the assertion that the global infimum is 1 is borne by the analytic estimate of Section
5.3 and is not within the coverage of this item. Verdict: passed. Process record. Three
script defects were caught and eliminated in the same round during implementation: a
first-order assertion mistakenly equated ∥H 1∥ with Dr directly (omitting the division by
|G|r−1); a limit assertion mistakenly wrote the asymptotic limit as an equality at finite
r; and an intermediate symbolic expression in the character inner product was not re-
duced. All three were exposed by independent computational paths, in accordance with
the discipline of two-path mutual verification. The deviations and asymptotic readings
of this ledger are registered as exact fractions; floating point is for display only. Overall
verdict. All six items passed. All key values are exact integers, rationals, or algebraic
numbers; floating point appears only in the display of readings.
3 The Burnside Closed Form and the Spectral Char-
acterization
3.1 Closed Form of the Weighted Count
Theorem 3.1 (Burnside closed form). Let G be a finite group acting by conjugation
on Hom(Fr, G) ∼= Gr. Then the number of orbits is
∥H1(Fr, G)∥ = 1 |G| ∑︂ g∈G |CG(g)|r,
and the groupoid cardinality of the quotient groupoid [Gr//G] (summed over conjugacy
orbits, i.e., isomorphism classes) is identically |G|r−1:
∑︂
[ϕ]
1
|CG(im ϕ)| = |G|r |G| = |G|r−1.
Hence
6
Dr(G) = ∥H1(Fr, G)∥ |G|r−1 = 1 |G|r ∑︂ g |CG(g)|r.
Proof. Under the conjugacy action, the fixed-point set of ϕ ∈ Hom(Fr, G) is
{(x1, . . . , xr) : xi ∈ CG(g) ∀i},
of size |CG(g)|r. Burnside’s lemma gives the orbit-count formula. The weighted sum is
taken over orbits: each orbit contributes 1/|Stab| = |Orb|/|G|, and summing over all
orbits gives |G|r/|G| = |G|r−1. Q.E.D. Note (weighting convention). The above
identity is summed over conjugacy orbits; summing object by object gives the object-
weighted sum
V =
∑︂
ϕ∈Gr
1
|CG(im ϕ)|,
which in general is not equal to |G|r−1. The weighted counts in this paper always refer
to the former, and neither the definition of Dr nor any machine-check assertion uses V .
Machine-check ledger MC-C1 verifies this by two-path enumeration on the ten families
for r ∈ {1, 2, 3}.
3.2 Spectral Characterization
Theorem 3.2 (spectral characterization). Write ρG(g) = |CG(g)|/|G|. Then (i)
Dr(G) = ∑︁ g∈G ρG(g)r——the r-th moment of the ρ spectrum; (ii) Dr+1(G) ≤ Dr(G),
with equality if and only if ρ ≡ 1, i.e., G is abelian (strictly decreasing for non-abelian
groups); (iii) D1(G) = k(G) (the number of conjugacy classes); limr→∞ Dr(G) = |Z(G)|;
(iv) for some r ≥ 1, Dr(G) = |G| if and only if G is abelian (in which case Dr ≡ |G|).
Proof. (i) Substitute into Theorem 3.1. (ii) Dr+1 − Dr = ∑︁ ρr(ρ − 1) ≤ 0, since
ρ ≤ 1; equality requires every term ρr(ρ − 1) = 0. Note that ρ(g) > 0 always (the
centralizer contains g itself), so the equality condition is exactly ρ ≡ 1, i.e., G is abelian;
for non-abelian groups the decrease is strict. (iii) D1 = ∑︁ ρ = (1/|G|) ∑︁ |C(g)|: each
conjugacy class contributes |class| · |C|/|G| = 1, and the sum is the number of classes.
Limit: Dr = ∑︁ g ρr; ρ(g) = 1 if and only if g ∈ Z(G), and otherwise ρ ≤ M < 1 (the
maximum ρ outside the center), so the tail sum is ≤ |G|M r → 0. (iv) If Dr = |G|, then∑︁ ρr = |G| · 1 = ∑︁ 1, and ρ ≤ 1 forces ρ ≡ 1, i.e., abelianity; the converse is obvious.
Q.E.D. Machine-check ledger MC-C2 verifies the spectral formula, strict monotonicity,
and the limit on the ten families; MC-C6 witnesses strict decrease on six non-abelian
samples.
4 The Central Limit Theorem: Rate of Convergence
4.1 The Sandwich
Theorem 4.1 (central limit sandwich). Let G be a non-abelian finite group, n = |G|,
and write
7
m = min
g /∈Z(G)
ρ(g), M = max
g /∈Z(G)
ρ(g) ≤ 1 2
(the extrema are taken over elements outside the center, a non-empty set when G is
non-abelian), and cp = cp(G). Then for all r ≥ 1,
|Z(G)| + mr−1(n · cp − |Z(G)|) ≤ Dr(G) ≤ |Z(G)| + M r−1(n · cp − |Z(G)|).
In particular, the geometric rate of Dr(G) → |Z(G)| is governed by M; for groups with
trivial center, Dr → 1. At r = 1 both ends equal n · cp = D1 = k(G), and the sandwich
degenerates to the object it sandwiches. Proof. Dr = ∑︁ g∈Z 1+∑︁ g /∈Z ρr = |Z|+∑︁ g /∈Z ρr.
For g /∈ Z, m ≤ ρ ≤ M, so mr−1ρ ≤ ρr ≤ M r−1ρ; summing over g /∈ Z and using
∑︂
g /∈Z
ρ =
∑︂
g
ρ − |Z| = n · cp − |Z|
(where cp = (1/n) ∑︁ ρ is the standard spectral form of the commuting probability)
yields the sandwich. M ≤ 1/2: the centralizer of an element outside the center is a
proper subgroup, of index an integer ≥ 2. Q.E.D. Readings. Machine check MC-C2:
S3 has M = 1/2, giving the slowest rate (deviation 179195/362797056 ≈ 4.9 × 10−4 at
r = 12, upper-bound deviation 1/1024); A5 has M = 1/12, giving the fastest (deviation
≈ 2.8 × 10−12); the deviation of D8 equals the upper-bound reading exactly (tight). The
size” of the center and the maximal commuting mass” outside the center are respectively
the limit and the rate constant of the defect factor.
5 D2 and the Commuting Probability: Duality In-
equality, Unboundedness, and Infimum
5.1 The Duality Inequality
Theorem 5.1 (duality inequality). Let cp = cp(G). Then
n · cp2 ≤ D2(G) ≤ n · cp.
Both equalities hold if and only if G is abelian.
8
Duality and normalization map
Gustafson bound: for non-abelian G, cp(G) ≤ 5/8
Commuting probability cp(G)
Duality inequality: |G| cp(G)2 ≤
D2(G) ≤ |G| cp(G)
Defect moment D2(G)
Normalized consequence:
D2(G)/|G| ≤ 5/8 for non-abelian G
No absolute constant C can satisfy
D2(G) ≤ C for all non-abelian G
Legend: orange boxes are inequali-
ties or bounds; blue boxes are the two
main quantities compared in Chapter 5.
Figure 2: How the duality inequality links cp(G) to D2(G), why a normalized Gustafson-
type bound exists, and why an absolute bound on D2 cannot exist.
Proof. n · cp = ∑︁ g ρ(g) and D2 = ∑︁ g ρ(g)2. Cauchy–Schwarz: (∑︁ ρ)2 ≤ n · ∑︁ ρ2
gives the left end. Right end: ρ ≤ 1 gives ρ2 ≤ ρ, and summing yields it. Left equality
⇐⇒ ρ is constant ⇐⇒ all ρ = 1 (since ρ(e) = 1) ⇐⇒ abelian; right equality
⇐⇒ ρ ≡ 1 (ρ > 0, by the same argument as Theorem 3.2(ii)) ⇐⇒ abelian. Q.E.D.
Machine-check ledger MC-C5 verifies the strict inequality chain on six families of non-
abelian groups. Note 5.1.1 (Jensen lower bound for D2). By Cauchy–Schwarz
(equivalently, Jensen’s inequality),
D2(G) =
∑︂
g
ρ(g)2 ≥ 1 n (︂∑︂ g ρ(g) )︂2 = k(G)2 n .
On the covering set this lower bound gives machine-checkable readings: S3 gives 9/6 =
3/2 ≤ 11/6, A4 gives 16/12 = 4/3 ≤ 11/6, and A5 gives 25/60 = 5/12 ≤ 77/60. This
note registers only the lower bound itself and asserts no equality characterization; the
equality condition is not used in this paper.
9
5.2 No Gustafson-Type Constant Upper Bound on the Defect
Side: Spectral Computation for the Dihedral Family
The goal of this section is to prove that no absolute constant upper bound exists on
the defect side. Strategy: compute the ρ spectrum of the generalized dihedral family
directly, read off the exact expression for D2, and prove that it diverges linearly with the
order; then use Theorem 5.1 and Gustafson’s inequality to derive the correct normalized
form. All spectral computations are self-contained and do not cite Chapter 6 or any later
chapter. Convention for the dihedral family. For n ≥ 3, write
D2n = Dih(Cn) = ⟨r, t | rn = t2 = 1, trt = r−1⟩,
of order 2n. The elements split into rotations rk (0 ≤ k < n) and reflections rkt (0 ≤ k <
n). Conjugacy relations: trkt = r−k and t(rkt)t = r−kt. Hence rotations are conjugated
in pairs {rk, r−k}, and reflections are classified by the inversion action. Lemma 5.2 (ρ
spectrum of the dihedral family). For D2n: (a) when n is odd, the ρ spectrum is
1 × 1, (1/2) × (n − 1), (1/n) × n; the center is Z = {1} and k = 1. (b) when n is even,
the ρ spectrum is 1 × 2, (1/2) × (n − 2), (2/n) × n; the center is Z = {1, rn/2} and
k = 2. Proof. Write |D2n| = 2n. Case (a), n odd. The inversion r ↦→ r−1 has no fixed
point on a cyclic group of odd order (rk = r−k only if 2k ≡ 0 (mod n), which for odd
n gives k ≡ 0), so the center contains only the identity. For 1 ≤ k ≤ n − 1: reflection
conjugates rk to r−k ̸= rk, so the centralizer of rk contains no reflection, C(rk) = ⟨r⟩, of
order n, and ρ = n/(2n) = 1/2. There are n − 1 such rotations. For each reflection rkt:
its square is 1 (since (rkt)2 = rktrkt = rkr−kt2 = 1), its centralizer is {1, rkt}, of order 2,
and ρ = 2/(2n) = 1/n. There are n reflections. Summing the spectrum,
∑︂
ρ = 1 + (n − 1) · 1 2 + n · 1 n = 1 + n − 1 2 + 1 = n + 3 2 ;
this verifies D1 = k(D2n): for odd n the number of conjugacy classes of the dihedral
group is (n + 3)/2 (n reflections in 1 class + (n − 1)/2 conjugate pairs of rotations +
1 central class, totaling 1 + (n − 1)/2 + 1 = (n + 3)/2), consistent. Case (b), n even.
rn/2 is a central element of order two (it commutes with r obviously, and with t because
trn/2t = r−n/2 = rn/2), so the center is Z = {1, rn/2} and k = 2. For rotations rk
(k ̸= 0, n/2): reflection conjugation gives r−k ̸= rk (since 2k ̸≡ 0 (mod n)), so the
centralizer is ⟨r⟩, of order n, and ρ = 1/2; there are n − 2 such elements. For each
reflection rkt (0 ≤ k < n): the rotations commuting with it are exactly 1 and rn/2 (rj
commutes with rkt if and only if rj = r−j, i.e., j ∈ {0, n/2}); the reflections commuting
with it are exactly rkt itself and rk+n/2t (rjt commutes with rkt if and only if rk−j = rj−k,
i.e., 2(k − j) ≡ 0 (mod n)). Hence
C(rkt) = {1, rn/2, rkt, rk+n/2t},
a Klein four-group structure, of order 4, and ρ = 4/(2n) = 2/n; all n reflections have the
same ρ, with no further subdivision needed. Summing the spectrum,
∑︂
ρ = 2 + (n − 2) · 1 2 + n · 2 n = 2 + n − 2 2 + 2 = n + 6 2 .
The conjugacy class count is consistent: 2 central classes, (n − 2)/2 conjugate pairs of
rotations, and exactly 2 classes of reflections ({r2jt} and {r2j+1t}, each containing n/2
elements), totaling
10
2 + n − 2 2 + 2 = n 2 + 3 = n + 6 2 .
Q.E.D. Note 5.3 (self-containedness of the spectral computation). The proof
of Lemma 5.2 uses only the multiplication relations of the dihedral group and explicit
computation of the conjugacy action; it cites no external classification theorem or con-
clusion of any later chapter. The multiplicities of the spectral values follow directly from
element counting, and the ρ values follow from the centralizer order divided by the group
order. This lemma is the sole spectral input for the unboundedness proof of Section 5.2.
Theorem 5.2 (no Gustafson-type constant upper bound on the defect side).
There is no constant C such that every non-abelian finite group satisfies D2(G) ≤ C.
More precisely, the generalized dihedral family satisfies:
n odd : D2(D2n) = 1 + n − 1 4 + 1 n;
n even : D2(D2n) = 2 + n − 2 4 + 4 n.
Both branches diverge linearly, and uniformly D2(D2n)/n → 1/4. Proof. Compute term
by term from the spectrum of Lemma 5.2 and D2 = ∑︁ ρ2. n odd:
D2 = 12 · 1 +
(︃1
2
)︃2
(n − 1) +
(︃ 1
n
)︃2
n = 1 + n − 1 4 + 1 n = n 4 + 3 4 + 1 n.
n even:
D2 = 12 · 2 +
(︃1
2
)︃2
(n − 2) +
(︃ 2
n
)︃2
n = 2 + n − 2 4 + 4 n = n 4 + 3 2 + 4 n.
In both branches the n/4 term makes D2 > n/4, which diverges linearly as n → ∞; the
remainder is bounded. Hence D2(D2n) → ∞, and no constant C exists such that every
non-abelian finite group satisfies D2 ≤ C. Normalizing:
D2
n = 1 4 + 3 4n + 1 n2 (n odd),
or
D2
n = 1 4 + 3 2n + 4 n2 (n even),
and both branches tend to 1/4. Q.E.D. Corollary 5.2.1 (the correct normalized
form). Combining the right end D2 ≤ n · cp of Theorem 5.1 with Gustafson’s inequality
cp ≤ 5/8, every non-abelian finite group satisfies
D2
n ≤ 5 8.
This normalized bound is the correct analogue of Gustafson’s theorem on the defect side:
no constant upper bound exists for D2 itself (Theorem 5.2), but a constant upper bound
exists for the quotient D2/n (equivalently, for the central form D2 − |Z(G)| divided by
n). Proof. The right end of Theorem 5.1 gives D2 ≤ n · cp; Gustafson’s inequality gives
cp ≤ 5/8. Combining, D2 ≤ 5n/8, and dividing by n gives D2/n ≤ 5/8. Q.E.D. Note
5.4 (tightness at the two ends of the normalized bound). The bound D2/n ≤ 5/8
11
of Corollary 5.2.1 has readings at both ends, and no single family of groups makes both
sides tight simultaneously. First, the Gustafson equality end: D8 (the dihedral group
of order eight, classically denoted D4, of central index |G : Z(G)| = 8/2 = 4) satisfies
cp = 5/8, i.e., Gustafson’s inequality is an equality. But this group has D2 = 7/2 and
D2/n = 7/16 < 5/8, so the normalized bound is strictly non-tight at the D2 end. Reason:
equality in the right end D2 ≤ n · cp of Theorem 5.1 requires ρ ≡ 1 (G abelian), which
is strict for non-abelian groups; the ρ spectrum of D8 outside the center is the single
point 1/2, so that D2 = 2 + 6 · (1/4) = 7/2 is strictly less than n · cp = 5. Second, the
trivial-center end: A5 has trivial center, and D2/n = (77/60)/60 = 77/3600 ≈ 0.0214,
far below 5/8. For groups with trivial center, Dr → 1 (Theorem 3.2(iii) in Chapter 3), so
D2/n → 1/n → 0, and the normalized bound is extremely loose at this end. The sources
of non-tightness at the two ends differ: at the Gustafson end it comes from the strictness of
the right end of Theorem 5.1 (ρ not identically 1), while at the trivial-center end it comes
from the absence of a center, which makes D2 only of order O(1). Hence D2/n ≤ 5/8 is a
correct but non-tight normalized upper bound; its value lies in establishing the structural
fact that “the correct analogue on the defect side is a normalized quantity rather than
an absolute one”, not in providing a numerically optimal estimate. Note 5.5 (relation
between unboundedness and the formula of Chapter 6). The expression for D2
of the dihedral family in Theorem 5.2 agrees at r = 2 with the general r formula for
the same family in the later chapter. The derivation of this chapter takes the spectral
computation of Lemma 5.2 as an independent entry point and does not depend on the
closed form of the later chapter; the specialization of the later closed form at r = 2 may
serve as a cross-check but is not a premise of the proof in this chapter. This arrangement
ensures that the argument of Section 5.2 is self-sufficient in chapter order, with no forward
dependence. Machine-check reconciliation. The exact values of D2 for the dihedral
family, n = 3, . . . , 16,
11/6, 7/2, 11/5, 11/3, 37/14, 4, 28/9, 22/5, 79/22, 29/6, 53/13, 37/7, 137/30, 23/4
agree term by term with the two-branch formula of Theorem 5.2. D2/n decreases mono-
tonically along the odd and even subsequences toward 1/4; the odd subsequence of
D2 − n/4 has general term 3/4 + 1/n, and the even subsequence 3/2 + 4/n. Gustafson
readings: D8 has cp = 5/8 (equality) and D2/n = 7/16; A5 has cp = 1/12 and
D2/n = 77/3600. All readings are registered as exact fractions.
5.3 Note on the Infimum of D2
The infimum of D2 over non-abelian groups is 1 and is not attained: D2(G) = ∑︁ ρ2 >
ρ(e)2 = 1 (all other terms are strictly positive). An approximating family is given by
the projective special linear groups: PSL(2, q) (with q an odd prime power) has order
q(q2 − 1)/2, and the centralizer order of any non-identity element is at most q + 1 (split
torus centralizers are cyclic of order q − 1 or q + 1, and the centralizer of a unipotent
element has order q), so for non-identity elements
ρ ≤ 2(q + 1) q(q2 − 1) = O(q−2),
and hence
12
D2 − 1 =
∑︂
g̸=e
ρ(g)2 ≤ (|G| − 1) · O(q−4) = O(1/q) → 0.
Thus the infimum 1 is approached by the family as q → ∞ and is not attained. This
estimate is self-contained and uses only the classical facts about the order of PSL(2, q)
and the orders of its centralizers.
6 Exact Formula and Reading Table for the Gener-
alized Dihedral Family
6.1 Exact Formula
Theorem 6.1. Let Dih(Cn) = Cn ⋊ C2 (with C2 acting by inversion), of order 2n. n
odd:
Dr(Dih(Cn)) = 1 + n − 1 2r + n (︃ 1 n )︃r .
n even:
Dr(Dih(Cn)) = 2 + n − 2 2r + n (︃ 2 n )︃r .
Proof. n odd: Z = {1}; rotations rk (k ̸= 0): the centralizer is Cn, ρ = 1/2, and there
are n − 1 such elements; the n reflections: each centralizer is {1, t}, ρ = 2/(2n) = 1/n.
Summing the spectrum gives the formula. n even: Z = {1, rn/2}, with ρ = 1 for each;
rotations rk (k ̸= 0, n/2): ρ = 1/2, and there are n − 2 such elements; the n reflections:
each centralizer is {1, rn/2, t, rn/2t} of order 4, so ρ = 4/(2n) = 2/n. Summing gives the
formula. Q.E.D.
6.2 Machine-Check Ledger MC-C3
Machine-check ledger MC-C3 compares with direct computation for n = 3, . . . , 16 and
r ∈ {1, 2, 3, 8}, 56 items in total. The D2 sequence:
11/6, 7/2, 11/5, 11/3, 37/14, 4, 28/9, 22/5, 79/22, 29/6, 53/13, 37/7, 137/30
(n = 3, . . . , 15); asymptotic readings: D2/n → 1/4, and D2 − n/4 → 3/4 (odd n), → 3/2
(even n), with linear divergence and coefficient 1/4.
6.3 Reading Table
Reading table. The closed form of Theorem 6.1 agrees term by term, on n = 3, . . . , 16 and
r ∈ {1, 2, 3, 8} (56 items in total), with the direct computation of centralizers enumerated
from the multiplication table. Key readings (exact fractions): n = 3 (odd): D1 = 3, D2 =
11/6, D3 = 49/36, D8 = 282251/279936; n = 4 (even): D1 = 5, D2 = 7/2, D3 = 11/4,
13
D8 = 259/128; n = 5 (odd): D1 = 4, D2 = 11/5, D3 = 77/50, D8 = 5078189/5000000;
n = 6 (even): D1 = 6, D2 = 11/3, D3 = 49/18, D8 = 282251/139968; n = 8 (even):
D1 = 7, D2 = 4, D3 = 23/8, D8 = 16577/8192; n = 16 (even): D1 = 11, D2 = 23/4,
D3 = 121/32, D8 = 2154497/1048576. The D2 sequence (n = 3, . . . , 15):
11/6, 7/2, 11/5, 11/3, 37/14, 4, 28/9, 22/5, 79/22, 29/6, 53/13, 37/7, 137/30;
the n = 16 term is completed as 23/4. The asymptotic readings D2/n along the odd
subsequence
11/18, 11/25, 37/98, 28/81, 79/242, 53/169, 137/450
and the even subsequence
7/8, 11/18, 1/2, 11/25, 29/72, 37/98, 23/64
decrease monotonically toward 1/4; the odd subsequence of D2 − n/4 has general term
3/4 + 1/n,
13/12, 19/20, 25/28, 31/36, 37/44, 43/52, 49/60,
and the even subsequence has general term 3/2 + 4/n,
5/2, 13/6, 2, 19/10, 11/6, 25/14, 7/4.
Method of machine-check reconciliation. Direct path: implement D2n as an ab-
stract multiplication table, compare products for each pair of elements, count the cen-
tralizer order of each element to obtain the ρ spectrum, and compute Dr = ∑︁ ρr as
exact rationals. Formula path: compute directly according to the odd/even branches of
Theorem 6.1. The two paths are compared term by term on all 56 items, and all agree.
In addition, the element totals are checked against the spectral multiplicities of Lemma
5.2 (n odd: (n − 1) + n + 1 = 2n; n even: (n − 2) + n + 2 = 2n), and all pass.
6.4 Multiplicativity Boundary and Non-Multiplicativity of Semidi-
rect Products
Note 6.10 (semidirect products do not preserve multiplicativity). The multi-
plicativity of the defect factor is a direct-product property:
Dr(G × H) = Dr(G) · Dr(H)
(obtained directly from the centralizer decomposition in a direct product
CG×H(g, h) = CG(g) × CH(h)
and the multiplicativity of ρ). This property generally fails for semidirect products.
Witness: A4 = V4 ⋊ C3 (with V4 acted on by the 3-cycle of C3 permuting the three
non-identity elements). Direct computation gives D2(A4) = 11/6; whereas misapplying
multiplicativity would give
D2(V4) · D2(C3) = 4 · 3 = 12.
14
The two differ by 12 − 11/6 = 61/6. Reason: the centralizers in A4 of the elements of V4
are changed by the action of C3. A non-identity element of V4 has centralizer V4 (order
4) within V4, so ρ = 4/4 = 1; after embedding in A4 its centralizer is still V4 (order 4),
but the group order changes from 4 to 12, so ρ = 4/12 = 1/3. The spectrum of A4: the 3
non-identity elements of V4 (double transpositions) have ρ = 1/3; the 8 three-cycles have
centralizer ⟨3-cycle⟩ (order 3), so ρ = 3/12 = 1/4; the identity has ρ = 1. Spectrum:
1 × 1, (1/3) × 3, (1/4) × 8.
Thus
D2 = 1 + 3 9 + 8 16 = 1 + 1 3 + 1 2 = 11 6 .
The defect of a semidirect product is determined by the fixed structure of the conjugacy
action and cannot be obtained by multiplying the defects of the factors. Note 6.11
(applicability boundary of multiplicativity). Proof of multiplicativity
Dr(G × H) = Dr(G) · Dr(H) :
since CG×H((g, h)) = CG(g) × CH(h),
|CG×H((g, h))| = |CG(g)| · |CH(h)|,
ρG×H((g, h)) = ρG(g) · ρH(h),
Dr(G × H) =
∑︂
(g,h)
(ρG(g)ρH(h))r =
(︄∑︂
g
ρG(g)r
)︄(︄∑︂
h
ρH(h)r
)︄
= Dr(G) · Dr(H).
This proof uses only the centralizer decomposition in a direct product and does not
involve semidirect products. In a semidirect product the structure of CG is distorted by
the action, and multiplicativity fails. Therefore any statement applying multiplicativity
to semidirect products is invalid; multiplicativity holds only for direct products.
7 Representation-Theoretic Reading: Inner Products
of Squared Character Moduli
7.1 Setting, Standard Facts, and the Inner Product Matrix
Setting and notation. Let G be a finite group and n = |G|. Let Irr(G) denote the set
of all irreducible complex characters of G, with |Irr(G)| = k(G) (the number of conjugacy
classes). For class functions f, h : G → C, define the standard inner product
⟨f, h⟩ = 1 n ∑︂ g∈G f(g)h(g),
15
where · denotes complex conjugation. This inner product makes the space of class func-
tions a Hermitian inner product space, with Irr(G) as an orthonormal basis. Standard
fact F1 (column orthogonality relation). For any g ∈ G,
|CG(g)| =
∑︂
χ∈Irr(G)
|χ(g)|2.
Standard fact F2 (first orthogonality relation). For χ, ψ ∈ Irr(G),
⟨χ, ψ⟩ = 1 n ∑︂ g χ(g)ψ(g) = δχψ.
Standard fact F3 (inner product interpretation of squared moduli). For χ ∈
Irr(G), |χ|2 = χ·χ is a class function. Its inner product ⟨|χ|2,|ψ|2⟩ is defined and is a non-
negative real number. Note 7.1 (citation boundary of the standard facts). F1 is a
basic conclusion of character theory and can be deduced from F2 and the decomposition
of the regular character. This chapter uses only the statements of F1 and F2 and does
not repeat their proofs; the two facts do not depend on the definition of D2 in this
chapter or on any later conclusion. Definition 7.1 (inner product matrix). Define
the k(G) × k(G) matrix M by
Mχψ = ⟨|χ|2,|ψ|2⟩ = 1 n ∑︂ g∈G |χ(g)|2|ψ(g)|2,
where χ, ψ ∈ Irr(G). M is a real non-negative symmetric matrix. Notation isolation:
the matrix M defined in this section appears only in this chapter and in Appendix B,
Appendix C item MC-C4, and open problem (iv) of Chapter 10; the M of Chapter 4
and Chapter 8 is the rate constant maxg /∈Z ρG(g). The two ranges of use are disjoint and
can be distinguished by chapter context. Note 7.2 (structure of the inner product
matrix). The diagonal entries of M,
Mχχ = 1 n ∑︂ g |χ(g)|4,
are 4-norm-type invariants of the character χ; the off-diagonal entries measure the co-
herence between squared moduli. The sum of all entries of M, S = ∑︁ χ,ψ Mχψ, will be
equated with D2 in Theorem 7.1.
7.2 The Representation-Theoretic Reading Theorem
Theorem 7.1. Let G be a finite group and Irr(G) its set of irreducible complex charac-
ters. Then
D2(G) = 1 |G| ∑︂ χ,ψ∈Irr(G) ⟨|χ|2,|ψ|2⟩,
where
⟨f, h⟩ = 1 |G| ∑︂ g f(g)h(g)
16
is the standard inner product. Proof. Column orthogonality relation: |CG(g)| =∑︁
χ |χ(g)|2. Substituting into the spectral formula:
D2 =
∑︂
g
ρ(g)2 = 1 n2 ∑︂ g
(︄∑︂
χ
|χ(g)|2
)︄2
= 1 n2 ∑︂ χ,ψ ∑︂ g |χ(g)|2|ψ(g)|2 = 1 n ∑︂ χ,ψ ⟨|χ|2,|ψ|2⟩.
Q.E.D. Readings. Machine-check ledger MC-C4: S3 and A4 give 11/6; A5 gives total
inner product sum 77, i.e., D2 = 77/60.
8 Summary of Machine-Check Readings
The combined readings of the six machine checks are threefold. First, the spectral char-
acterization is consistent across the ten families: on the D1 = k(G) section, S3, A4, A5
give 3, 4, 5 respectively; on the D2 section, the minimum within the covering set is 77/60
for A5 (the global infimum is 1, see Section 5.3; readings within the covering set must not
be extrapolated to global extrema); on the limit section, the center sizes 1, 2, 2, 1, 1 each
fall into place. Second, the tightness of the sandwich upper bound is borne by groups
with M = 1/2——that is, there exist non-central elements whose centralizer has index
2; the 3-cycles of S3 and the rotations and reflections of D8 give readings of ρ = 1/2, and
the r = 12 deviation of D8 in MC-C2 equals the upper-bound reading exactly. Third,
D4 attains equality in Gustafson’s bound while the normalized bound of D2 is not tight,
showing that cp and D2 have different sensitivities to group structure: cp detects the
central index (the Gustafson equality case is central index 4) and the distribution of
centralizers, while D2 detects the overall distribution of centralizers.
9 Negative Assets and Boundary Declaration
Asset N-C1 (unboundedness). No Gustafson-type absolute constant upper bound
exists on the defect side; the generalized dihedral family diverges linearly, with D2/n →
1/4 (Theorem 5.2). Any statement seeking “D2 ≤ C” is invalid. Asset N-C2 (two-
level reading of the minimum defect). First (covering-set convention): the naive
extrapolation that the minimum D2 over non-abelian groups is 11/6, attained at S3 and
A4” is refuted by the reading D2(A5) = 77/60 within the covering set (MC-C6: the
minimum within the covering set is 77/60); extrema within the covering set are not
extrapolated. Second (global convention): the infimum of D2 over non-abelian groups is
1 and is not attained; the self-contained estimate is in Section 5.3. This asset closes the
naive form of the classification of the minimum defect” direction; the correct open form is
“a lower bound for D2 − 1 given a structural parameter (such as the minimal centralizer
index)”. Proved. Asset N-C3 (non-multiplicativity of semidirect products).
Multiplicativity is only a direct-product property; A4 = V4 ⋊ C3 is a witness (Note 6.10
in Chapter 6). Any statement applying multiplicativity to semidirect products is invalid.
17
Asset N-C4 (complete equality characterization). Dr+1 = Dr if and only if G is
abelian (Theorem 3.2(ii) in Chapter 3); for non-abelian groups the decrease is strict, and
there is no non-abelian intermediate equality family (numerical witnesses in MC-C6).
This asset closes all questions in the “intermediate equality family” direction.
10 Conclusion and Open Problems
10.1 Conclusion (within the claimed scope)
This paper establishes a fine theory of the defect factor: the spectral characterization
(Theorem 3.2 in Chapter 3) unifies the number of conjugacy classes, the commuting
probability, and the center as three sections of the ρ spectrum, with a complete equality
characterization; the central limit sandwich (Theorem 4.1 in Chapter 4) gives the geo-
metric convergence rate; the duality inequality (Theorem 5.1 in Chapter 5) and unbound-
edness (Theorem 5.2 in Chapter 5) determine that the correct analogue of Gustafson’s
theorem on the defect side is the normalized form D2/n ≤ 5/8, with the infimum struc-
ture closed by Section 5.3; the closed form for the generalized dihedral family (Theorem
6.1 in Chapter 6) gives the exact coefficient of linear divergence, 1/4; the representation-
theoretic reading (Theorem 7.1 in Chapter 7) expresses D2 as the mean of the inner
product matrix of squared character moduli. The six machine checks close exactly, and
the four negative assets close four classes of overly strong statements.
10.2 Open Problems
First (realization of the ρ spectrum). Given a ρ spectrum (with multiplicities) or a
sequence of spectral moments (Dr), characterize the necessary and sufficient conditions
for it to come from a finite group; spectral data do not determine the isomorphism type,
and the internal constraints (the complete monotonicity structure of the moment prob-
lem) are not developed. Restart condition: exhibit a family of non-realizable spectral
data and prove non-realizability. Second (structural parameterization of the tail).
The decay coefficient (n·cp−|Z|) of Dr −|Z| is determined by the overall moments of the
centralizer distribution; a lower bound theorem parameterized by the minimal central-
izer index has not been established. Restart condition: complete the parameterization
and machine-check it. Third (spectral reading of isoclinism). The raw Dr is not an
isoclinic invariant (direct-product scaling readings); the isoclinic invariance of the normal-
ized Dr/|G| has already been established in the literature (the simultaneous conjugacy
class generating-function invariants of Kaur–Prajapati–Prasad, no longer registered as an
open problem in this paper); what remains open is the structure of the value set within a
fixed-order slice and the fine form of the spectral distribution within an isoclinism class.
Restart condition: complete an explicit spectral table for at least one isoclinism class.
Fourth (combinatorics of the inner product matrix). The relation between the
inner product matrix of Theorem 7.1 and character tensor product multiplicities,
⟨|χ|2,|ψ|2⟩ = ⟨χ ⊗ χ, ψ ⊗ ψ⟩ = ∑︂
η
⟨χ ⊗ χ, η⟩⟨ψ ⊗ ψ, η⟩,
18
has deeper corollaries that are not developed. Restart condition: complete an explicit
computation for at least one family of groups. The long-term direction (measure-
theoretic defect spectra on compact and profinite groups) is not defined within
this framework.
Remark
The translation of this article was done by DeepSeek, and the mathematical modeling
and the literature review of this article were assisted by DeepSeek.
References
[1] Burnside W. Theory of Groups of Finite Order. 2nd ed. Cambridge: Cambridge
University Press, 1911.
[2] Erd˝os P, Tur’an P. On some problems of a statistical group theory. IV. Acta Math-
ematica Academiae Scientiarum Hungaricae, 1968, 19: 413–435.
[3] Gustafson W H. What is the probability that two group elements commute? Amer-
ican Mathematical Monthly, 1973, 80(9): 1031–1034.
[4] Lescot P. Isoclinism classes and commutativity degrees of finite groups. Journal of
Algebra, 1995, 177(3): 847–869.
[5] Gallagher P X. The number of conjugacy classes in a finite group. Mathematische
Zeitschrift, 1970, 118: 175–179.
[6] Pyber L. Finite groups have many conjugacy classes. Journal of the London Mathe-
matical Society (2), 1992, 46(2): 239–249.
[7] Isaacs I M. Character Theory of Finite Groups. Corrected reprint. Providence: Amer-
ican Mathematical Society, 2006.
[8] Serre J-P. Linear Representations of Finite Groups. Graduate Texts in Mathematics
42. New York: Springer-Verlag, 1977.
[9] Hall P. The classification of prime-power groups. Journal f¨ur die reine und ange-
wandte Mathematik, 1940, 182: 130–141.
[10] Kaur J, Prajapati S K, Prasad A. Simultaneous conjugacy classes as combinatorial
invariants of finite groups. arXiv:1905.07957, 2019.
[11] Zhou Changzheng, Zhou Ziqing. Defect Local–Global A: Gluing Obstruc-
tions and Weighted Dictionaries in the Local–Global Passage. Zenodo, 2026.
https://doi.org/10.5281/zenodo.24111065
19
[12] Zhou Changzheng, Zhou Ziqing. Local–Global Defects B, Tamagawa Numbers, and
Norm-One Tori: Local–Global Identities for Norm-One Tori of Rank One. Zenodo,
2026. https://doi.org/10.5281/zenodo.24123665
Appendix A: Constructions and Spectral Data Tables
for the Ten Families
This appendix collects all raw data on which machine-check ledgers MC-C1 to MC-C6
depend, so that propositional verdicts can be traced to concrete spectral data. All values
are exact fractions; no floating point appears.
A1 Constructions and Conventions for the Ten Families
The ten families of groups used in the machine checks and their notation are as follows.
Cn is the cyclic group of order n; the Klein four-group V4 = C2 × C2; Sn and An are
the symmetric group and the alternating group on n letters, respectively. The dihedral
groups are labeled by their order: D8 is the dihedral group of order eight (the symmetry
group of the square), D16 is the dihedral group of order sixteen, and D10 is the dihedral
group of order ten. Uniformly, D2n = Dih(Cn) = Cn ⋊ C2 (with C2 acting by inversion),
of order 2n. Under this convention, the three dihedral samples are exactly the slices
n = 4, 8, 5 of the family of Theorem 6.1 in Chapter 6, and they are cross-consistent with
the reading table of A4. Finite groups are implemented as abstract multiplication tables;
conjugacy classes and centralizers are derived deterministically from the multiplication
tables, without any floating-point operations.
A2 ρ Spectrum of Each Family
The ρ spectrum is the map g ↦→ ρ(g) = |CG(g)|/|G| together with its multiplicities. The
ρ spectra of the ten families are registered below (spectral value × multiplicity). Table
A1. ρ spectra of the ten families
Group Order ρ spectrum (value × multiplicity) Center size
C2 2 1 × 2 2
C3 3 1 × 3 3
C6 6 1 × 6 6
V4 4 1 × 4 4
S3 6 1 × 1, 1 3 × 3, 1 2 × 2 1
D8 8 1 × 2, 1 2 × 6 2
D16 16 1 × 2, 1 2 × 6, 1 4 × 8 2
D10 10 1 × 1, 1 2 × 4, 1 5 × 5 1
A4 12 1 × 1, 1 3 × 3, 1 4 × 8 1
A5 60 1 × 1, 1 15 × 15, 1 20 × 20, 1 12 × 24 1
The maximum spectral values outside the center, M, are: 1/2 for S3, 1/2 for D8, 1/2
for D16, 1/2 for D10, 1/3 for A4, and 1/12 for A5. This column gives the rate constants
of Theorem 4.1 in Chapter 4.
20
A3 Full Table of the Defect Factor (r = 1, . . . , 12)
Table A2. Dr of the ten families (r = 1, . . . , 6)
Group D1 D2 D3 D4 D5 D6
C2 2 2 2 2 2 2
C3 3 3 3 3 3 3
C6 6 6 6 6 6 6
V4 4 4 4 4 4 4
S3 3 11/6 49/36 251/216 1393/1296 8051/7776
D8 5 7/2 11/4 19/8 35/16 67/32
D16 7 4 23/8 77/32 281/128 1073/512
D10 4 11/5 77/50 629/500 5633/5000 53141/50000
A4 4 11/6 89/72 923/864 10577/10368 125171/124416
A5 5 77/60 49/48 216341/216000 4320529/4320000 777607517/777600000
Table A3. Dr of the ten families (r = 7, . . . , 12)
Group D7 D8 D9 D10 D11 D12
C2 2 2 2 2 2 2
C3 3 3 3 3 3 3
C6 6 6 6 6 6 6
V4 4 4 4 4 4 4
S3 1.016 997 1.008 270 1.004 059 1.002 004 1.000 993 1.000 494
D8 2.046 875 2.023 438 2.011 719 2.005 859 2.002 930 2.001 465
D16 2.047 363 2.023 560 2.011 749 2.005 867 2.002 932 2.001 465
D10 1.031 314 1.015 638 1.007 815 1.003 907 1.001 953 1.000 977
A4 1.001 860 1.000 579 1.000 183 1.000 058 1.000 019 1.000 006
A5 1.000 001 1.000 000 1.000 000 1.000 000 1.000 000 1.000 000
The readings of Tables A2 and A3 support three assertions of the main text: first,
the six non-abelian families decrease strictly column by column (numerical witnesses for
asset N-C4); second, the D1 column is the conjugacy class number section (S3, A4, A5
give 3, 4, 5); third, the limit behavior in each column is consistent with the center-size
column. The numerator and denominator of D12 for A5 differ only by 102027701, a direct
manifestation of the rate M = 1/12.
A4 Reading Table for the Generalized Dihedral Family (n =
3, . . . , 16)
The table below registers the exact values of the closed form of Theorem 6.1 in Chapter
6 at r ∈ {1, 2, 3, 8}, 56 items in total, agreeing term by term with the direct-computation
readings of MC-C3. The last two columns are the asymptotic readings D2/n and D2−n/4.
Table A4. Closed-form readings for the dihedral family Dih(Cn)
21
n Parity D1 D2 D3 D8 D2/n D2 − n/4
3 odd 3 11/6 49/36 282251/279936 11/18 13/12
4 even 5 7/2 11/4 259/128 7/8 5/2
5 odd 4 11/5 77/50 5078189/5000000 11/25 19/20
6 even 6 11/3 49/18 282251/139968 11/18 13/6
7 odd 5 37/14 347/196 107884261/105413504 37/98 25/28
8 even 7 4 23/8 16577/8192 1/2 2
9 odd 6 28/9 163/81 157838009/153055008 28/81 31/36
10 even 8 22/5 77/25 5078189/2500000 11/25 19/10
11 odd 7 79/22 1093/484 2591793871/2494357888 79/242 37/44
12 even 9 29/6 119/36 570809/279936 29/72 11/6
13 odd 8 53/13 847/338 4204150703/4015905088 53/169 43/52
14 even 10 37/7 347/98 107884261/52706752 37/98 25/14
15 odd 9 137/30 2479/900 23066015753/21870000000 137/450 49/60
16 even 11 23/4 121/32 2154497/1048576 23/64 7/4
The asymptotic readings are read directly from the last two columns: D2/n along the
odd subsequence
11/18, 11/25, 37/98, 28/81, 79/242, 53/169, 137/450
and the even subsequence
7/8, 11/18, 1/2, 11/25, 29/72, 37/98, 23/64
decreases monotonically toward 1/4; the odd subsequence of D2 − n/4 is
13/12, 19/20, 25/28, 31/36, 37/44, 43/52, 49/60,
with general term 3/4 + 1/n, and the even subsequence has general term 3/2 + 4/n,
consistent with the limits 3/4, 3/2 registered in Section 6.2 (machine-check ledger MC-
C3) of Chapter 6. Note that the D2 sequence (n = 3, . . . , 15) is
11/6, 7/2, 11/5, 11/3, 37/14, 4, 28/9, 22/5, 79/22, 29/6, 53/13, 37/7, 137/30,
consistent with Chapter 6; the n = 16 term 23/4 is completed by this table.
A5 Location of Key Machine-Check Readings
Table A5. r = 12 deviation readings for the sandwich of Chapter 4
Group Deviation D12 − |Z| Upper-bound reading
M11(n · cp − |Z|)
Remarks
S3 179195/362797056 1/1024 M = 1/2, slowest-rate family
D8 3/2048 3/2048 Upper bound attained, tightest sandwich
A5 102027701/36279705600000000000 (1/12)11 · 4 M = 1/12, fastest-rate family
In the D8 row the deviation equals the upper-bound reading exactly, an explicit
witness that the inequality of Theorem 4.1 in Chapter 4 is attained for this family. In
the S3 row the deviation is about half the upper-bound reading, a reading showing that
even the slowest-rate family is still strictly better than the trivial estimate. Table A6.
Duality inequality and Gustafson readings (Chapter 5)
22
Group n · cp D2 n · cp2 cp Gustafson bound reading
S3 3 11/6 3/2 1/2 strict
D8 5 7/2 25/8 5/8 equality attained
D16 7 4 49/16 7/16 strict
D10 4 11/5 8/5 2/5 strict
A4 4 11/6 4/3 1/3 strict
A5 5 77/60 5/12 1/12 strict
The entire table satisfies the strict chain n · cp2 < D2 < n · cp; only D8 (that is,
D4, the classical representative of the Gustafson equality case) attains equality on the
cp side. Within the covering set the minimum of D2 is 77/60 for A5, and all other non-
abelian samples are no less than 11/6; this minimum reading does not constitute a global
extremum, since the global infimum is 1 and is not attained (Section 5.3 of Chapter 5).
Appendix B: Location of Key Manual Computations
This appendix expands the two places in Chapter 5 and Chapter 7 that were compressed
as “obtained by substitution”: the centralizer classification of Lemma 5.2 and the A5
instance of Theorem 7.1.
B1 Centralizer Classification for the Dihedral Family (Expansion
of Lemma 5.2 and Theorem 6.1)
Write D2n = ⟨r, t | rn = t2 = 1, trt = r−1⟩, with elements the rotations rk (0 ≤ k <
n) and the reflections rkt (0 ≤ k < n). The conjugacy relations are trkt = r−k and
t(rkt)t = r−kt, so rotations are conjugated in pairs {rk, r−k}, and reflections are classified
by whether they are fixed by the inversion. n odd. Here rk = r−k only when k = 0,
and the center is trivial. For 1 ≤ k ≤ n − 1: the centralizer of rk contains no reflection
(reflection conjugates rk to r−k ̸= rk), so C(rk) = ⟨r⟩, of order n, and ρ = n/(2n) = 1/2,
with n − 1 such elements. The inversion has no fixed point on a cyclic group of odd
order, and each reflection rkt satisfies (rkt)2 = 1; its centralizer is {1, rkt}, of order 2,
and ρ = 2/(2n) = 1/n, with n such elements. Summing the spectrum gives
Dr = 1 + n − 1 2r + n (︃ 1 n )︃r .
n even. Here rn/2 is a central element of order two, and the center is Z = {1, rn/2}.
For rotations rk (k ̸= 0, n/2): the centralizer is still ⟨r⟩, ρ = 1/2, with n − 2 such
elements. The inversion has fixed points, and the reflections split into two classes: the
centralizers of t and rn/2t are each {1, rn/2, t, rn/2t} (Klein four-group structure), of order
4, so ρ = 4/(2n) = 2/n; the remaining n − 2 reflections are pairwise conjugate, with
isomorphic centralizers, each of order 4. Hence all n reflections have ρ = 2/n. Summing
the spectrum gives
Dr = 2 + n − 2 2r + n (︃ 2 n )︃r .
23
Cross-checks of the three samples with Appendix A: n = 4 gives the spectrum of D8,
1× 2, 1 2 × 6; n = 8 gives the spectrum of D16, 1× 2, 1 2 × 6, 1 4 × 8; n = 5 gives the spectrum
of D10, 1 × 1, 1 2 × 4, 1 5 × 5. All three agree with Table A1.
B2 Character Table and Inner Product Matrix of A5 (Expansion
of Theorem 7.1)
A5 has five conjugacy classes: 1A (identity, 1 element), 2A (double transpositions, 15 ele-
ments), 3A (three-cycles, 20 elements), 5A and 5B (two classes of five-cycles, 12 elements
each). There are five irreducible complex characters, of degrees 1, 3, 3, 4, 5. Let φ = 1+
√
5
2
and φ′ = 1−
√
5
2 ; the character table is as follows. Table B1. Irreducible character
table of A5
Class 1A 2A 3A 5A 5B
Class size 1 15 20 12 12
χ1 1 1 1 1 1
χ2 3 −1 0 φ φ′
χ3 3 −1 0 φ′ φ
χ4 4 0 1 −1 −1
χ5 5 1 −1 0 0
The values of the squared character moduli |χi|2 on the five classes are registered
below (with φ2 = φ + 1 = 3+
√
5
2 , φ′2 = 3−
√
5
2 , φ2 + φ′2 = 3, and φφ′ = −1). Table B2.
Class function values of |χi|2
Class 1A 2A 3A 5A 5B
|χ1|2 1 1 1 1 1
|χ2|2 9 1 0 φ2 φ′2
|χ3|2 9 1 0 φ′2 φ2
|χ4|2 16 0 1 1 1
|χ5|2 25 1 1 0 0
Computing pair by pair according to the inner product definition ⟨f, h⟩ = 1 60 ∑︁ g f(g)h(g)
gives the following inner product matrix. Table B3. Inner product matrix ⟨|χi|2,|χj|2⟩
j = 1 j = 2 j = 3 j = 4 j = 5
i = 1 1 1 1 1 1
i = 2 1 3 2 3 4
i = 3 1 2 3 3 4
i = 4 1 3 3 5 7
i = 5 1 4 4 7 11
The total sum over all pairs is 77, i.e., D2(A5) = 77 60. The intermediate form of the
reduction is registered as (
√
5)4
600 + (
√
5)2
60 + 139 120, which reduces via ( √ 5)2 = 5 to
25
600 + 5 60 + 139 120 = 1 24 + 1 12 + 139 120 = 5 + 10 + 139 120 = 154 120 = 77 60,
consistent with the spectral-formula reading. The diagonal entries 1 60 ∑︁ g |χi(g)|4 of the
matrix are 1, 3, 3, 5, 11 respectively (4-norm-type invariants of the characters), and the
off-diagonal entries measure the coherence between squared moduli; the total 77 is 23
(diagonal) +54 (off-diagonal). Two rational examples are registered in the same way. S3:
24
the squared-modulus rows are (1, 1, 1), (1, 1, 1), (4, 0, 1); the inner product matrix is all
ones except the lower-right corner 3, the total sum is 11, and D2 = 11/6. A4: the squared
moduli of the three linear characters are identically 1, the squared-modulus row of the
three-dimensional character is (9, 1, 0, 0), the inner product matrix is a 3 × 3 all-ones
block plus one row/column of ones and lower-right corner 7, the total sum is 22, and
D2 = 11/6. All three examples agree digit by digit with the readings of Chapter 7.
Appendix C: Reproducible Implementation Notes
This appendix is the reproducible-specification layer of the machine checks; functions
correspond one-to-one with the notation of the main text, and inputs and outputs are
specified as exact numbers.
C1 Environment and Discipline
Runtime environment: Python 3.12, sympy exact arithmetic library (rationals and alge-
braic numbers). The default number system is exact integers, rationals, and algebraic
numbers; floating point is allowed only in the display of readings and must not enter
any decision path. Source of randomness: none; all computations are deterministic exact
arithmetic. Three discipline clauses: first, if an expected value does not match the out-
put, the whole item is withdrawn and rechecked, and local patches or modifications of
the expected value to accommodate the output are forbidden; second, asymptotic read-
ings are registered only in limit form, and finite-item readings must not be written as
limit equalities; third, deviations and asymptotic readings are always registered as exact
fractions.
C2 Function Specifications
Item MC-C1 (two-path comparison of the Burnside closed form). Function
centralizer table(G) -> dict[element, frozenset]: input a finite group imple-
mented as an abstract multiplication table, output the centralizer of each element. Func-
tion orbit count enum(G, r) -> int: enumerate the orbits of Gr under componentwise
conjugation, merging by frozenset. Function burnside closed(G, r) -> Rational:
compute (1/|G|) ∑︁ g |C(g)|r. Assertion: orbit count enum(G, r) == burnside closed(G,
r) holds for the ten families and r ∈ {1, 2, 3}, 30 items in total. The weighted sum
is output on a separate path: summing orbits with weight 1/|stabilizer| should equal
|G|r−1; the object-by-object sum V is output on yet another path and does not enter
any Dr decision. Item MC-C2 (spectral characterization, monotonicity, and
sandwich). Function rho spectrum(G) -> list[Rational]: output the full list of
ρ(g) = |C(g)|/|G|. Function D(G,r) -> Rational: the r-th spectral moment. Func-
tion sandwich bounds(G,r) -> (Rational,Rational): compute the two ends accord-
ing to Theorem 4.1 in Chapter 4. Assertion one: D(G, r) = burnside closed(G, r)/|G|r−1.
Assertion two: for non-abelian groups Dr+1 < Dr (r = 1, . . . , 11). Assertion three:
mr−1(n · cp − |Z|) ≤ Dr − |Z| ≤ M r−1(n · cp − |Z|). Deviation readings are output as
exact fractions up to r = 12. Item MC-C3 (comparison with the dihedral family
25
closed form). Function dihedral(n) -> Group: construct the multiplication table ac-
cording to ⟨r, t | rn = t2 = 1, trt = r−1⟩. Function dih formula(n, r) -> Rational:
compute according to the odd/even branches of the closed form of Theorem 6.1 in Chap-
ter 6. Assertion: D(dihedral(n), r) == dih formula(n, r) holds for n = 3, . . . , 16
and r ∈ {1, 2, 3, 8}, 56 items in total. Asymptotic readings register the exact fractional
sequences D2/n and D2 − n/4. Item MC-C4 (character inner products). Func-
tion char table(G) -> list[list[AlgebraicNumber]]: built-in rational tables for S3
and A4 and the algebraic-number table for A5 containing
√
5 (Table B1). Function
inner product(f, g, cls sizes) -> AlgebraicNumber: inner product weighted by
class sizes. Function mod sq inner total(G) -> AlgebraicNumber: total sum over all
pairs. Assertion: mod sq inner total(G)/|G| == D(G, 2) holds digit by digit for the
three groups; the modulus-squared operation is independently rechecked. Item MC-C5
(duality inequality). Function commute prob(G) -> Rational: cp = (1/|G|) ∑︁ g ρ(g).
Assertions: n·cp2 < D2 < n·cp (strict for non-abelian groups), cp ≤ 5/8, with cp attaining
equality 5/8 at D8 (classically denoted D4, central index 4), and D2(A5) = 77/60 < 11/6.
Item MC-C6 (asset verification). Reuses the monotonicity assertion of MC-C2 to
cover all non-abelian samples (pointwise for r = 1, . . . , 11), and asserts that the minimum
of D2 within the covering set (ten families plus the dihedral family for n ≤ 16) is 77/60.
The assertion that the global infimum is 1 is borne by the analytic estimate of Section
5.3 of Chapter 5 and is not within the coverage of this item.
C3 Reproduction Workflow
Step one: implement the routines for the six items according to the function specifications
of C2, keeping function signatures with the same names and meanings as the notation
of the main text. Step two: read the item numbers and input group families, run the
corresponding routines, and record exact outputs. Step three: compare digit by digit
with the expected values registered in Appendices A and B, and record pass/fail status.
Step four: any inconsistency triggers withdrawal of the whole item and rechecking by
an independent computational path; historical records show three typical defects——
confusing ∥H1∥ with Dr (omitting the division by |G|r−1), writing asymptotic assertions
as finite-item equalities, and failing to reduce algebraic symbolic expressions——all of
which should be exposed by independent paths rather than by self-consistency of the
same path.
Appendix D: Reconciliation of External Facts
This appendix gives, item by item, precise statements of the external conclusions cited
in the main text as “classical facts”, delineating the boundary of self-containedness.
D1 Gustafson’s Theorem and Its Equality Classification
Gustafson’s theorem: the commuting probability of a non-abelian finite group G satisfies
cp(G) ≤ 5/8. Classical classification of the equality case: cp(G) = 5/8 if and only if the
26
central index of G is |G : Z(G)| = 4 (in which case G/Z(G) ∼= V4, i.e., the minimal non-
abelian class in the isoclinism classification). In Chapter 5, D8 (D4, with |G : Z(G)| = 4)
is a representative attaining equality, and the readings of Chapter 8 are consistent with
this classification. This paper uses only the statements of the inequality and the equality
classification, not the details of their proofs; the unboundedness conclusion of Theorem
5.2 in Chapter 5 does not depend on this item.
D2 Order and Centralizer Orders of PSL(2, q)
The estimate in Section 5.3 of Chapter 5 depends on two classical facts. First, for an
odd prime power q, |PSL(2, q)| = q(q2 − 1)/2. Second, the centralizer order of any non-
identity element of PSL(2, q) is at most q + 1: the centralizer of a split torus element is a
cyclic group of order q − 1, that of a non-split torus element is cyclic of order q + 1, and
the centralizer of a unipotent element has order q. From ρ(g) = |C(g)|/|G| we obtain,
for non-identity elements,
ρ ≤ 2(q + 1) q(q2 − 1) = O(q−2),
and hence
D2 − 1 =
∑︂
g̸=e
ρ(g)2 ≤ (|G| − 1) · O(q−4) = O(q−1).
The argument that the infimum 1 is not attained (ρ(e) = 1 and all other terms are strictly
positive) is completely self-contained and depends on no external conclusion.
D3 Normalized Isoclinic Invariance
Kaur, Prajapati, and Prasad, using generating functions of simultaneous conjugacy class
numbers as a tool, established the generating-function invariance of the normalized si-
multaneous conjugacy class count among isoclinic groups; applied to the context of this
paper, this says that the normalized quantity Dr/|G| is an isoclinic invariant. The raw
Dr is not an isoclinic invariant (this can be verified directly from the direct-product scal-
ing reading: Dr(G × H) = Dr(G) · Dr(H), while the order scales by the product). This
paper uses only the statement of this result to close the corresponding open-problem
registration of Chapter 10 and does not depend on its proof; the remaining open problem
of Chapter 10 concerning spectral distributions within an isoclinism class is not covered
by it.
27