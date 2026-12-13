Local–Global Defect E: The Spectral Gustafson
Theorem and the η Channel Decomposition of the
Defect Factor
Zhou Changzheng, Zhou Ziqing
Email: ziqing-zhou@outlook.com
November 12, 2026
Abstract
This paper studies two structural theorems for the defect factor Dr(G) =
∥H1(Fr, G)∥/∥G∥r−1 of finite groups. The first is the spectral Gustafson the-
orem: for every nonabelian finite group G and every integer r ≥ 1, Dr(G) ≤
(2r +3)∥G∥/(4· 2r); the case r = 1 is the conjugacy-class-count form of Gustafson’s
theorem, and r ≥ 2 yields the sharp bound for the entire spectral family on the de-
fect side; equality holds if and only if ∥G : Z(G)∥ = 4. Such groups are completely
parametrized by standard building blocks (A, τ, [w]), the building blocks being in
bijection with isomorphism classes of “an equality group together with an index-
2 abelian subgroup”, and every equality group has exactly three such subgroups.
The second is the η channel decomposition: writing cη = ∑︁ χ⟨χ ⊗ ¯χ, η⟩, one has
∥H1(F2, G)∥ = ∑︁ η c2 η; the genus decomposition exhibits the Cauchy–Schwarz lower
bound as the contribution of the principal channel and yields a new lower bound
parametrized by the number t of nonprincipal participating channels; iterating the
same Parseval mechanism over the whole spectral family gives the higher channel
identity ∥H1(Fr, G)∥ = ∑︁ η cη · c(r) η and its corollary, the degree-weighted identity∑︁
η η(1)cη = ∥G∥. Machine checks close on about seven hundred nonabelian group
constructions: zero violations of the spectral bound, zero inconsistencies in the
equality characterization, bitwise verification of the character tables of five groups,
and bitwise agreement of the higher channel identity at the r = 3 section. Three
negative assets close off the three overstrong statements “the raw spectrum is an
isoclinism invariant”, “the constant can be improved”, and “the spectrum is a com-
plete classification invariant”.
Keywords: defect factor; number of conjugacy classes; commuting probability; char-
acters; Gustafson’s theorem; Cauchy–Schwarz genus; isoclinism; channel decomposition
1 Introduction
The defect factor of the local–global passage, Dr(G) = ∥H1(Fr, G)∥/∥G∥r−1, measures the
deviation of the rough isomorphy-class count from the weighted count. Here H 1(Fr, G)
1
is the orbit set of Hom(Fr, G) ∼= Gr under conjugation; its quotient groupoid, weighted
by “one representative per orbit, with weight 1/∥stabilizer∥”, has generalized cardinal-
ity exactly ∥G∥r−1, while the total weight obtained by assigning weight 1/∥stabilizer∥
pointwise to objects is exactly the orbit count ∥H 1(Fr, G)∥ (the two counting conven-
tions are stated separately in Proposition 3.1(ii) of Chapter 3). The spectral description
Dr(G) = ∑︁ g ρG(g)r (with ρG(g) = ∥CG(g)∥/∥G∥) unifies three classical invariants as sec-
tions of one and the same spectrum: r = 1 gives the number of conjugacy classes k(G),
whose normalized value is the commuting probability cp(G), and the limit as r → ∞ is
the order of the center ∥Z(G)∥.
The study of the commuting probability began with the statistical group theory series
of Erd˝os and Tur´an; Gustafson proved that cp ≤ 5/8 for nonabelian finite groups and
characterized the equality case as center of index 4. Rusin gave structural readings of the
distribution of commuting probability values. Hall established the isoclinism framework,
and Lescot proved that the commuting probability is an isoclinism invariant. Gallagher
and Pyber gave lower bounds for the number of conjugacy classes. Isaacs’ character
theory of finite groups provides standard tools such as the column orthogonality relations.
Guralnick and Robinson gave modern characterizations of the commuting probability and
group structure. In the direction of tuple counting, Kaur–Prajapati–Prasad established
generating-function invariants for simultaneous conjugacy classes, including the isoclinism
invariance of the normalized spectrum.
This paper answers two questions. First: what is the spectral upper bound for the
defect factor—for each fixed r, what is the supremum over nonabelian groups, which
groups attain it, and can the equality groups be completely classified? Second: does
the genus of the Cauchy–Schwarz lower bound n · cp2 ≤ D2 have structure—what is
it, what controls it, and can it conversely yield new lower bounds? The answer to the
first question constitutes the spectral Gustafson theorem (Theorem 1), and the answer to
the second constitutes the η channel decomposition theorem (Theorem 2) together with
its higher-order expansion (Proposition 5.3). The two main lines connect with classical
results at the two sections r = 1 and r = 2, and the channel form for r ≥ 3 is carried by
the same Parseval mechanism, leaving no gap.
This paper makes three contributions. First, the spectral Gustafson theorem: the
explicit sharp constant (2r + 3)/(4 · 2r) for the entire spectral family, with the equal-
ity characterization ∥G : Z(G)∥ = 4 coinciding with the equality characterization of
Gustafson’s theorem, and the standard building blocks (A, τ, [w]) completing the full
classification of equality groups together with an index-2 abelian subgroup. Second, the
η channel decomposition and its higher-order expansion: the coefficients cη of the irre-
ducible decomposition of the tensor square of a character rewrite ∥H 1(F2, G)∥ as a sum of
squares, the Cauchy–Schwarz lower bound is exhibited as the contribution of the principal
channel, the genus acquires quantitative structure and produces new lower bounds; the
Parseval mechanism is iterated to r ≥ 2, and the higher channel identity and the degree-
weighted identity hold simultaneously. Third, three negative assets close off overstrong
statements: the raw spectrum is not isoclinism invariant (D4 and D4 × C2 are isoclinic
while D2 = 7/2 versus 7), the spectral constant cannot be improved (D4 attains equality
and refutes any smaller constant), and the spectrum does not determine the isomorphism
type (Q8 × C2 and C4 ⋊ C4 have the same spectrum but are nonisomorphic).
The boundaries of this paper must be declared as we proceed. All theorems are re-
stricted to finite groups; the case r = 1 of Theorem 1 is a restatement of Gustafson’s
theorem, whose proof is not contained in this paper; the machine checks cover all non-
2
abelian groups of order at most 20 and several structural families, with larger orders
covered by the theorems, the machine checks serving a witnessing rather than a deciding
function; the general form of the η channel identity is carried by the column orthogonality
relations and the Parseval identity, with the machine checks at the witnessing level; the
spectrum does not determine the isomorphism type, and asset N-3 of Chapter 7 gives an
explicit counterexample.
The structure of the paper is as follows. Chapter 2 discloses the machine-check ledger
before the main text. Chapter 3 gives the Burnside closed form, the spectral description,
and the isoclinism background. Chapter 4 proves the spectral Gustafson theorem and the
classification of standard building blocks. Chapter 5 proves the η channel decomposition
theorem, registers the higher channel expansion and the D2 infimum remark. Chapter
6 summarizes the machine-check readings. Chapter 7 places the negative assets and the
boundary. Chapter 8 registers the level syntax of the machine-check items, the on-the-
spot correction procedure, and the family attribution of the spectral-family limit readings,
closing the logical circuit between the ledger and the main text. Chapter 9 summarizes
and lists open problems. Appendix A registers the character tables of five groups and the
cη data, Appendix B gives the reproducible implementation description, and Appendix
C registers the equality building blocks of order ≤ 16.
2 The Machine-Check Ledger (Disclosed Before the
Main Text)
This chapter discloses the environment, items, and readings of all numerical and structural
verifications. The environment is Python 3.12 with sympy, exact rational and algebraic
number arithmetic; floating point is never used as evidence, only for display. Finite
groups are implemented as abstract multiplication tables: abelian groups as coordinate
additive groups, semidirect products and twisted products as element pairs (a, i) (i =
0, . . . , d− 1) with multiplication (a, i)(b, j) = (a· τ i(b)· w⌊(i+j)/d⌋, i + j mod d), where τ is
an automorphism of the abelian base group A with τ d = id and w ∈ Fix(τ) is the twist
element; associativity is guaranteed by τ d = id and the fixedness of w. Character table
verification uses hand-computed standard tables (S3, A4, Q8, D4 as rational tables, A5 as
an algebraic number table containing the golden ratio) entered directly. All computations
are deterministic exact arithmetic with zero randomness. The correspondence of items
to the theorems and remarks of the main text is noted within each item. Item numbering
follows the engineering record; the three items MC-1, MC-4, MC-3 are presented under
their existing numbers, and the extended item MC-5 is labeled as the r = 3 extension of
MC-4. The ledger implements an on-the-spot correction procedure: whenever a reading is
exposed as erroneous by an independent verification path, it is corrected on the spot, the
initial reading is registered for the record, and the correction is entered into the overall
verdict; the procedural clauses are given in Chapter 8, Section 8.1.
MC-1 (spectral bound census). Content: per-group verification of the bound Dr(G) ≤
(2r +3)∥G∥/(4·2r) (r = 1, . . . , 6) for nonabelian finite groups and consistency verification
of the equality characterization D2 = 7∥G∥/16 ⇐⇒ ∥G : Z(G)∥ = 4. Input: 700
nonabelian group constructions, covering all nonabelian groups of order at most 20 (2 of
3
order 8, 3 of order 12, 9 of order 16, 3 of order 18, 3 of order 20 isomorphism classes, with
orders 16 and 18 deduplicated by multiplication-table isomorphism tests; one semidirect-
product branch of type C2 3⋊C2 of order 18 was added in a correction round, after which the
coverage was restored to completeness and the count agrees with the known group census);
structural families: dihedral family (order up to 64), generalized quaternion family (order
up to 64), generalized dihedral family (base group order up to 9), Frobenius samples, the
two types of nonabelian groups of order p3 (p = 3, 5, 7); 504 equality building blocks of
order 32 (abelian base groups ranging over five classes, involutions ranging over index-2
fixed subgroups, twist elements ranging over the fixed subgroup, deduplicated by normal-
subgroup orbits). Output: (1) zero violations for all constructions for r = 1, . . . , 6; (2)
zero inconsistencies between equality and the criterion ∥G : Z(G)∥ = 4; (3) exactly 6 of
the 9 isomorphism classes of order 16 attain equality; (4) presentation verification: for
45 sampled equality groups (all of order at most 16 and a stratified sample of order-32
building blocks), every index-2 abelian subgroup presentation passes six assertions with
zero failures: involutivity, fixed subgroup equal to the center, fixed subgroup of index
2, placement of the twist element, exhaustion of the twist-element coset by variants of
h, and isomorphism of the reconstructed group; the number of presentations per tested
group is always 3. Verdict: passed. Correspondence: Theorem 1.
MC-4 (η channel verification). Content: exact verification of the η channel identity,
the genus decomposition, and the new lower bound. Input: (a) complete conjugacy class
data and all irreducible character values of five hand-computed character-table groups
(S3, A4, Q8, D4, A5); (b) table-independent corollaries on the whole covering set (700
constructions, same convention as MC-1). Output: (a) the cη vectors of the five groups—
S3 : (3, 1, 1), ∑︁ c2 = 11 = ∥H1(F2, S3)∥; A4 : (4, 1, 1, 2), ∑︁ c2 = 22; Q8 and D4 :
(5, 1, 1, 1, 0), ∑︁ c2 = 28; A5 : (5, 3, 3, 3, 5), ∑︁ c2 = 77—the identity ∥H1(F2, G)∥ =∑︁
η c2 η, the genus decomposition D2 = k2/∥G∥ + (1/∥G∥) ∑︁ η̸=1 c2 η, the new bound D2 ≥
(k2 + t)/∥G∥ (t the number of nonprincipal participating channels), and the nonnegative
integrality of cη pass bitwise as four sub-assertions; S3, Q8, D4 attain equality in the
new bound. (b) Zero violations of D2 · ∥G∥ ≥ k(G)2 on the covering set, and zero
inconsistencies between equality and abelianness. Verdict: passed. Correspondence:
Theorem 2.
MC-3 (in-text worked examples and mechanism demonstration). Input: S3, A4, A5
(realized as permutations on five elements), D4, D4 × C2; four Frobenius family ex-
amples Cp ⋊ Cq with (p, q) = (7, 3), (23, 11), (47, 23), (167, 83). Output: the D2 values
11/6, 11/6, 77/60, 7/2, 7 of the five in-text examples, exact bitwise. The initial readings of
the four Frobenius examples (D2 − 1 = 0.71, 0.20, 0.097, 0.027) were exposed by an inde-
pendent verification path as suffering one systematic undercount: the centralizer orders
of elements in cosets outside the kernel were mistakenly merged into the complement
count. After on-the-spot correction, the exact values of D2 − 1 for the four examples
are 20/21, 156/253, 600/1081, 7140/13861 (decimals 0.952, 0.617, 0.555, 0.515), the initial
readings being registered for the record and not used as evidence. After correction the
readings decrease monotonically, but the limit of this family (the subfamily q = (p−1)/2)
is 1/2 rather than 0: the first term (p−1)/q2 = 2/q → 0, the second term (q−1)/p → 1/2.
Hence this family does not constitute a sequence approaching the infimum, and its func-
tion is limited to mechanism demonstration; the statement of approaching the infimum
is independently carried by the analytic estimate for PSL(2, q) in Chapter 5, Section 5.4,
and the complete reading of the family attribution is given in Chapter 8, Section 8.2.
Verdict: passed after correction; this item is at the mechanism-demonstration level and
4
does not constitute a deciding procedure.
MC-5 (the r = 3 extension of MC-4: higher channel verification of the spectral family).
Content: bitwise verification of the higher channel identity ∥H 1(Fr, G)∥ = ∑︁ η cη · c(r) η
(with c(r) η := ⟨η, f (r−1)⟩, f(g) := ∥CG(g)∥) for r = 3 on the five groups. Input: the
five character tables of Appendix A (same convention as MC-4). Output: the Burnside
readings of ∥H1(F3, G)∥ are 49, 178, 176, 176, 3675 (in the order S3, A4, Q8, D4, A5), in
bitwise agreement with the channel readings ∑︁ η cη · c(3) η ; the c(3) vectors—S3 : (11, 7, 9),
A4 : (22, 13, 13, 32), Q8 and D4 : (28, 12, 12, 12, 0), A5 : (77, 181, 181, 233, 301)—pass
bitwise for nonnegative integrality. Verdict: passed. Correspondence: Chapter 5, Section
5.3 (higher channel expansion of the spectral family).
External reconciliation. The isoclinism direction (the normalized spectrum is an iso-
clinism invariant) has been established by Kaur–Prajapati–Prasad via generating func-
tions of simultaneous conjugacy classes; this paper treats it by citation and does not list
machine-check items; the ledger independently reproduced this result in the engineer-
ing record (explicit verification of eight isoclinic pairs) as reconciliation evidence, which
does not constitute theorem content of this paper. The original statement and equal-
ity characterization of Gustafson’s theorem (cp(G) ≤ 5/8, with equality if and only if
∥G : Z(G)∥ = 4) agree with the standard literature, and this paper cites the theorem for
the case r = 1 without reproving it.
Process record. During implementation several script defects were caught and elimi-
nated in the same round: late binding of loop variables in the lambdas of two structural
family constructions (27 objects with failed automorphisms, exposed by the group-axiom
self-check); misuse of arbitrary label positions in the compatibility constraints of the
multiplication-table isomorphism test (exposed by the trivial pair that should be an
automorphism of the same object); misuse of integer division in the equality criterion
(exposed by the boundary value of a group of order 6); and the squared modulus of com-
plex characters written as a square (exposed by the failure of the genus decomposition
assertion for A4, with the four real-valued table groups unaffected). In addition the envi-
ronment was restarted once, and all items were rerun and passed after the census library
was completely rebuilt. All defects were exposed by independent verification paths, in
accordance with the discipline of two-path mutual verification.
Correction register. The ledger contains three on-the-spot correction events, all ex-
posed by independent verification paths, corrected on the spot, and with initial readings
kept for the record. First, the initial reading of MC-3 undercounted outside-kernel cosets:
the trigger was the mismatch between the substitution of the exact identity and the orig-
inal reading; the path was the recomputation of the centralizer orders of outside-kernel
coset elements and the rechecking of the Burnside readings; the registration kept the
initial reading for the record and entered the corrected value into the item. Second, the
order-18 construction family of MC-1 omitted one semidirect-product branch (of type
C2 3 ⋊ C2): the trigger was the mismatch between the coverage count and the known
group census; the path was the construction of the omitted branch and isomorphism
deduplication; the registration restored the coverage to completeness and corrected the
total. Third, the general table of equality building blocks of Appendix C (a derived
register of the MC-1 census) exposed, in a routine mutual-nonisomorphism check, one
duplicated row: the central-product presentation of C4 ◦D4 and the Pauli presentation of
Q8 ◦ C4 were verified relation by relation, via the explicit map (C4 generator ↦→ c, r ↦→ i,
s ↦→ jc), to be isomorphic, the two presentations recording the same group; according to
the census convention “exactly six groups of order 16”, the general table also omitted one
5
group of type (C4 × C2)⋊ C2, which has been added according to the building-block data
(see Appendix C). All three corrections are registered under the on-the-spot correction
procedure, and the deciding-level readings (zero violations of the spectral bound, zero
inconsistencies of the equality characterization, the five-group channel verification, and
the r = 3 section witness) are unaffected upon review. The four clauses of the correction
procedure and the level syntax are registered in Chapter 8, Section 8.1.
Overall verdict. The three items (MC-1, MC-4, MC-3) all pass; the extended item MC-
5 (the r = 3 extension of MC-4) passes verification in the same round. Item numbering
follows the engineering record, without renumbering or reordering, so as to preserve the
consistency of the existing citation chain. All key values are exact rational or algebraic
numbers; the coverage gaps (nonabelian groups of orders 24, 27, 30 and the full census
of order 32 are not in the coverage) are carried by the theorem proofs, with the machine
checks serving a witnessing function. Coverage convention: all items share the same
covering set, with the input list of MC-1 as the unique convention.
3 Preliminaries: The Spectral Description
This chapter establishes the notation used throughout and three basic facts: the Burnside
closed form and the spectral formula for the defect factor (Propositions 3.1 and 3.2), the
statement of Gustafson’s theorem and its equality characterization (3.2), and the isoclin-
ism background with the kernel formula remark (3.3). Of the three facts, Propositions
3.1 and 3.2 are given complete proofs within this chapter; Gustafson’s theorem is cited
as a classical result and is not reproved here, its proof not being within the scope of
this paper; the kernel formula of 3.3 is a one-line restatement of a mechanism from the
existing literature, with attribution clearly marked, and this paper does not use further
content in that direction. All discussion is restricted to finite groups.
Notation. G is always a finite group, n = ∥G∥; Z(G) is the center, CG(g) the
centralizer of g, k(G) the number of conjugacy classes; Fr is the free group of rank
r, and Hom(Fr, G) is canonically isomorphic to Gr under a chosen set of generators;
H1(Fr, G) denotes the orbit set of Hom(Fr, G) under the conjugation action of G;
Dr(G) = ∥H1(Fr, G)∥/nr−1 is the defect factor; ρG(g) = ∥CG(g)∥/n is the normalized
centralizer spectrum; cp(G) = k(G)/n is the commuting probability. Irr(G) is the set
of irreducible complex characters, and ⟨·,·⟩ the standard inner product on the space of
class functions, (1/n) ∑︁ g f(g) · h(g).
3.1 Burnside Closed Form and Spectral Formula
Proposition 1. Let G be a finite group and r ≥ 1. Then G acts on Hom(Fr, G) ∼= Gr
by conjugation, and:
(i) (orbit formula) ∥H1(Fr, G)∥ = (1/n) ∑︁ g∈G ∥CG(g)∥r;
(ii) (weighted counting identity) the generalized cardinality of the quotient groupoid
of the conjugation action, counted by “one representative φ per orbit with weight
1/∥CG(φ)∥”, equals nr−1; equivalently, the total weight obtained by assigning weight
1/∥CG(φ)∥ directly to each object φ of Hom(Fr, G) equals the orbit count ∥H1(Fr, G)∥;
(iii) Dr(G) = (1/nr) ∑︁ g∈G ∥CG(g)∥r.
Proof. (i) For g ∈ G, φ = (x1, . . . , xr) ∈ Gr is fixed by the conjugation action of g if
and only if gxig−1 = xi for each i, i.e. each xi ∈ CG(g). The coordinate conditions are
6
independent, so the fixed point set is CG(g)r of size ∥CG(g)∥r. Since G is finite, Burnside’s
lemma applies: the number of orbits equals the reciprocal of the group order times the
total number of fixed points, which gives (i).
(ii) The two formulas are verified separately. Generalized cardinality: summing over
representatives, ∑︁ [φ] 1/∥CG(φ)∥ = ∑︁ [φ] ∥Oφ∥/n = (1/n) · ∑︁ orbits ∥O∥ = ∥Gr∥/n =
nr/n = nr−1, where the second equality uses the orbit–stabilizer theorem ∥Oφ∥ =
n/∥CG(φ)∥ and the last uses ∑︁ orbits ∥O∥ = ∥Gr∥ = nr. Object-weighted sum: summing
directly over objects, ∑︁ φ∈Gr 1/∥CG(φ)∥ = ∑︁ orbits ∥O∥ · (1/∥stabilizer∥) = ∑︁ orbits 1 =
∥H1(Fr, G)∥, where the contribution of a single orbit ∥O∥/∥stabilizer∥ = 1 is again given
by the orbit–stabilizer theorem. The two formulas have the same source in the orbit–
stabilizer theorem but point to two different quantities: the former is the generalized
cardinality of the quotient groupoid, the latter is the orbit count, and they are in gen-
eral not equal. In citing them, the two-part statement of this item is authoritative; one
must not slide between the two conventions, nor extract a third identity beyond the two
formulas.
(iii) Substituting (i) directly into the definition of Dr: Dr(G) = ∥H1(Fr, G)∥/nr−1 =
[(1/n) ∑︁ g ∥CG(g)∥r]/nr−1 = (1/nr) ∑︁ g ∥CG(g)∥r. This completes the proof.
Boundary and condition check. For r = 1, ∥H1(F1, G)∥ = k(G), and the formula
degenerates to k(G) = (1/n) ∑︁ g ∥CG(g)∥, i.e. the conjugacy-class–centralizer summation
identity, which holds; in this case the generalized cardinality formula of (ii) degenerates to∑︁
conjugacy classes 1/∥CG(g)∥ = ∑︁ conjugacy classes ∥C∥/n = 1 = n0, which holds for any finite
group. When G is abelian, CG(g) = G for all g, so Dr = (1/nr)·n·nr = n, consistent with
“the orbit count of an abelian group is nr, Dr = nr/nr−1 = n”. The values of r need only
be positive integers; there are no other hidden conditions. The proof of Proposition 3.1
uses only the finiteness of G (the applicability premise of Burnside’s lemma and the orbit–
stabilizer theorem), and does not hold for infinite groups; this is the common boundary
of all theorems in this paper.
Proposition 2 (Spectral description). Write ρG(g) = ∥CG(g)∥/n. Then:
(i) Dr(G) = ∑︁ g∈G ρG(g)r (the r-th moment of the ρ spectrum);
(ii) Dr+1(G) ≤ Dr(G), with equality if and only if G is abelian (in which case Dr ≡ n
for all r);
(iii) D1(G) = k(G), limr→∞ Dr(G) = ∥Z(G)∥;
(iv) cp(G) = D1(G)/n.
Proof. (i) By Proposition 3.1(iii): Dr = (1/nr) ∑︁ g ∥CG(g)∥r = ∑︁ g(∥CG(g)∥/n)r =∑︁
g ρG(g)r.
(ii) Taking differences term by term: Dr+1 − Dr = ∑︁ g ρG(g)r(ρG(g) − 1). Since
ρG(g) ≤ 1 for all g (the centralizer order does not exceed the group order), each term is
nonpositive, so Dr+1 ≤ Dr. Equality holds if and only if every nonzero term is zero, i.e.
ρG(g) = 1 for all g with ρG(g) > 0. Since ρG(g) > 0 always holds (∥CG(g)∥ ≥ 1), equality
requires ρG(g) = 1 for all g, i.e. CG(g) = G for all g, i.e. G abelian. Conversely, if G is
abelian then ρ ≡ 1 and Dr = ∑︁ g 1 = n for all r, so equality holds. Note that “equality
if and only if G is abelian” here must be freed from dependence on r: for a fixed r ≥ 1,
Dr+1 = Dr still forces ρ ≡ 1, the argument being unchanged, so the conclusion holds
independently for each r.
(iii) D1 = ∑︁ g ρG(g) = ∑︁ g ∥CG(g)∥/n = (1/n) ∑︁ g ∥CG(g)∥ = k(G), the last step
being the conjugacy-class–centralizer summation identity (each conjugacy class C con-
tributes ∥C∥ · ∥CG(g)∥/n = 1, over k(G) classes). Limit: ρG(g) = 1 if and only if
7
CG(g) = G if and only if g ∈ Z(G). For g /∈ Z(G), CG(g) is a proper subgroup of G
with index an integer ≥ 2, so ρG(g) ≤ 1/2. Writing Dr = ∥Z(G)∥ + ∑︁ g /∈Z(G) ρG(g)r ≤
∥Z(G)∥+(n−∥Z(G)∥)·(1/2)r. As r → ∞ the second term tends to 0, so lim Dr = ∥Z(G)∥.
The key bound used here, “ρ ≤ 1/2 for noncentral elements”, is the same fact as in the
upper bound proof of Chapter 4, Section 4.2; it is registered here in advance, and its
proof depends only on the index of a proper subgroup being ≥ 2, not on any subsequent
result.
(iv) cp(G) = k(G)/n is the classical identity for the commuting probability (the
probability that two random elements commute equals the number of conjugacy classes
divided by the group order, equivalently (1/n2) ∑︁ g ∥CG(g)∥ = k(G)/n). By (iii), D1 =
k(G), so cp(G) = D1(G)/n. This completes the proof.
Condition check and commentary. The inequality “ρG(g) ≤ 1” in Proposition 3.2(ii)
is the key to the equality characterization: for infinite groups, the centralizer could be a
subgroup of infinite index, the normalization of ρ would lose meaning, and the conclusion
would fail. The limit statement of Proposition 3.2(iii) gives ∥Z(G)∥ for nonabelian groups
and n for abelian groups, unifying the two cases. All four items of Proposition 3.2
are rigorous proofs with no conjectural component. The relation between the complete
monotonicity of Dr with respect to r (i.e. the monotone decrease of (ii)) and the structure
of the moment problem is left to the second open problem of Chapter 9 and is not
developed here.
3.2 Gustafson’s Theorem
Theorem 1 (Gustafson, 1973). Let G be a nonabelian finite group. Then cp(G) ≤ 5/8,
with equality if and only if ∥G : Z(G)∥ = 4.
This paper cites this theorem for the case r = 1 without reproving it. It is used in
three ways: first, the upper bound proof of Chapter 4, Section 4.2, reads off the center-
order bound ∥Z(G)∥ ≤ n/4 for nonabelian groups from this theorem; the derivation of
this reading is: cp(G) = (1/n2) ∑︁ g ∥CG(g)∥ = (1/n2)(∥Z(G)∥ · n + ∑︁ g /∈Z(G) ∥CG(g)∥) ≤
(1/n2)(∥Z(G)∥ · n + (n − ∥Z(G)∥) · n/2) = (n + ∥Z(G)∥)/(2n), and setting this ≤ 5/8
gives 4(n + ∥Z(G)∥) ≤ 5n, i.e. ∥Z(G)∥ ≤ n/4. Second, the endpoint of the equality
characterization of Chapter 4, Section 4.3, coincides with the equality characterization
of this theorem; the two characterizations corroborate each other but are not premises
of each other: the equality characterization of 4.3 is directly deduced from the last step
of the Dr estimate chain taking equality, giving ∥Z(G)∥ = n/4, and is then completed
by structural analysis of G/Z(G), not depending on the equality direction of Gustafson’s
theorem. Third, the statements of assets N-1 and N-2 of Chapter 7 use this theorem as
background reference.
Boundary declaration. This theorem is stated only for nonabelian finite groups; for
abelian groups cp = 1, and the discussion of 5/8 does not apply. The equality character-
ization “∥G : Z(G)∥ = 4” of the theorem has the same form as the equality characteriza-
tion of Theorem 1(ii) of Chapter 4; this is the necessary connection between the spectral
generalization and the classical result at the r = 1 section, and does not constitute cir-
cularity: the r ≥ 2 part of Theorem 1 is proved by an independent estimate chain, and
the r = 1 part is the present theorem itself.
8
3.3 Isoclinism Background and Kernel Formula Remark
Two finite groups G and H are isoclinic in Hall’s sense if there exist a quotient group
isomorphism G/Z(G) ∼= H/Z(H) and a commutator subgroup isomorphism [G, G] ∼=
[H, H] such that under these two isomorphisms the commutator form γ(gZ(G), xZ(G)) =
[g, x] is preserved. Isoclinism is an equivalence relation, and its invariants are called
isoclinism invariants.
Kaur–Prajapati–Prasad proved that isoclinic groups have the same normalized tuple
orbit counts, i.e. Dr(G)/∥G∥ is an invariant of the isoclinism class; equivalently, the gener-
ating function of simultaneous conjugacy classes AG(t) satisfies AG(t) = AH(∥G∥/∥H∥·t).
The key point in the proof of this conclusion, a quotient bijection preserving central-
izer orders, can be stated as the following kernel formula (a one-line restatement; the
mechanism is attributed to the above literature, and this paper does not reprove it):
ρG(g) = ∥ ker γ(gZ(G),·)∥/∥G : Z(G)∥, where γ(gZ(G),·) : G/Z(G) → [G, G] is de-
fined by xZ(G) ↦→ [g, x], with kernel CG(g)/Z(G). Verification of the kernel state-
ment: xZ(G) ∈ ker γ(gZ(G),·) if and only if [g, x] = 1 if and only if x ∈ CG(g), so
the kernel is CG(g)/Z(G), of order ∥CG(g)∥/∥Z(G)∥. Hence the right-hand side equals
(∥CG(g)∥/∥Z(G)∥)/(n/∥Z(G)∥) = ∥CG(g)∥/n = ρG(g), and the kernel formula holds.
This formula interprets ρG(g) as the kernel density of the commutator map on the quo-
tient group G/Z(G), and is the source of the mechanism of isoclinism invariance: an
isoclinism preserves G/Z(G), [G, G], and the commutator form, hence preserves the ker-
nel order corresponding to each gZ(G), and therefore preserves the entire ρ spectrum.
This paper does not use further content in this direction. Asset N-1 of Chapter 7
records that the raw spectrum Dr is not an isoclinism invariant (the legitimate form
being the normalized Dr/∥G∥ or a fixed-order section), which complements the positive
statement of this section: the invariance of the normalized form is attributed to the above
literature, while the non-invariance of the raw form is carried by the explicit counterex-
ample of asset N-1. The two point to different sections of the same isoclinism framework,
and the terminology and notation, once unified in this chapter, are not redefined.
Chapter summary and boundary. Propositions 3.1 and 3.2 are rigorous self-contained
proofs of this paper and constitute the algebraic foundation of the entire subsequent esti-
mate chain; Gustafson’s theorem is a cited classical result, whose r = 1 section connects
with Theorem 1; the kernel formula of 3.3 is a restatement of a mechanism with clear
attribution. All conclusions are restricted to finite groups; the measure-theoretic versions
for infinite compact groups and profinite groups are not defined in this framework for
the time being, and this boundary is consistent with the boundary declarations of Chap-
ter 7. There are two potential limitations: first, the statement “the weighted quotient
groupoid cardinality = nr−1” of Proposition 3.1(ii) and (i)(iii) are equivalent formulations
and do not constitute independent information, and in citing them later we shall always
use (i) and (iii) as authoritative, to avoid misreading an equivalent formulation as two
independent identities; second, the convergence rate of the limit in Proposition 3.2(iii)
(tail ≤ (n − ∥Z(G)∥)(1/2)r) is a crude bound, the precise rate depending on the second
largest value of the ρ spectrum, and this paper does not use its quantitative form.
9
4 The Spectral Gustafson Theorem
This chapter proves the explicit sharp bound for the defect factor spectral family Dr (r ≥
1) over nonabelian finite groups, and completes the full classification of equality groups
together with an index-2 abelian subgroup. The chapter is divided into four sections: 4.1
states the three layers of the main theorem (spectral bound, equality characterization,
standard building blocks); 4.2 gives the upper bound proof for r ≥ 2, the case r = 1
being Gustafson’s theorem itself, cited and not reproved; 4.3 completes the one-way chain
of the equality characterization (equality =⇒ ∥G : Z(G)∥ = 4) and the reverse chain
(∥G : Z(G)∥ = 4 =⇒ equality); 4.4 establishes the classification of standard building
blocks and gives the complete two-step counting argument for “every equality group has
exactly three index-2 abelian subgroups”. All arguments are restricted to finite groups,
with notation as in Chapter 3: n = ∥G∥, ρG(g) = ∥CG(g)∥/n, Dr(G) = ∑︁ g ρG(g)r.
4.1 Main Theorem
Theorem 2. Let G be a nonabelian finite group and n = ∥G∥.
(i) (spectral bound) For every integer r ≥ 1, Dr(G) ≤ (2r + 3) · n/(4 · 2r). For r = 1
the right-hand side is 5n/8, i.e. the conjugacy-class-count form of Gustafson’s theorem
k(G) ≤ 5n/8.
(ii) (equality characterization) For each fixed r ≥ 1, Dr(G) attains equality in the
right-hand side of (i) if and only if ∥G : Z(G)∥ = 4.
(iii) (standard building blocks) Every equality group is isomorphic to the construction
of the following building block: an abelian group A, an involutive automorphism τ of A
satisfying [A : Fix(τ)] = 2, and a twist class [w] ∈ Fix(τ)/(1 + τ)A, where (1 + τ)A =
{a·τ(a) : a ∈ A}; the corresponding group is A⋊C2, with the generator b of C2 satisfying
that b2 is any representative of [w] and bab−1 = τ(a). Conversely every building-block
construction gives an equality group. The building blocks (A, τ, [w]) are in bijection with
isomorphism classes of “an equality group G together with an index-2 abelian subgroup
A”; an isomorphism between building blocks is a base-group isomorphism preserving τ
and sending [w] to [w′].
The logical relation of the three layers must be clarified first: (i) is an inequality for
the whole spectral family, (ii) unifies the equality condition of (i) as center of index 4, and
(iii) completely parametrizes the groups satisfying (ii). Among the three, the direction
“equality =⇒ center of index 4” of (i) and (ii) is carried by the estimate chains of 4.2 and
4.3; the reverse direction of (ii) and (iii) are carried by the latter half of 4.3 and by 4.4.
The case r = 1 is Gustafson’s theorem, which this paper does not reprove, and its equality
characterization coincides with (ii) at r = 1, the two being independent of each other: the
r ≥ 2 estimate chain of 4.2 does not use the equality direction of Gustafson’s theorem,
only the center-order bound ∥Z(G)∥ ≤ n/4 read off from its inequality direction.
10
Finite group G (non-
abelian)
Centralizer spectrum
ρG(g) = ∥CG(g)∥/∥G∥
Moments Dr(G) =∑︁
g ρG(g)r
Sharp bound: Dr(G) ≤
(2r+3)∥G∥
4·2r ; equality ⇔ ∥G : Z(G)∥ = 4
Roadmap for Theorem 1 (spectral bound and equality case)
Legend: blue = group input; green = spectrum; yellow = spec-
tral moments; red = global inequality and equality characterization.
Figure 1: How the centralizer spectrum controls the defect-factor moments and the sharp
spectral bound.
4.2 Upper Bound Proof
Let G be nonabelian and n = ∥G∥. First step, bound for centralizers of noncentral ele-
ments. For g /∈ Z(G), CG(g) is a proper subgroup of G. The index of a proper subgroup
of a finite group is an integer ≥ 2, so ∥CG(g)∥ ≤ n/2, i.e. ρG(g) = ∥CG(g)∥/n ≤
1/2 for all g /∈ Z(G). The condition “g /∈ Z(G)” is indispensable: for g ∈ Z(G),
CG(g) = G and ρ = 1. Weakeneability of the bound 1/2: if G has a centralizer of
index exactly 2, then ρ = 1/2 is attained; otherwise the bound can be tightened, but the
uniform estimate only needs 1/2.
Second step, splitting off the central term. By Proposition 3.2(i), Dr = ∑︁ g∈Z(G) ρG(g)r+∑︁
g /∈Z(G) ρG(g)r = ∥Z(G)∥ + ∑︁ g /∈Z(G) ρG(g)r ≤ ∥Z(G)∥ + (n − ∥Z(G)∥) · (1/2)r. Rear-
ranging the right-hand side: ∥Z(G)∥ + (n − ∥Z(G)∥)/2r = ((2r − 1)∥Z(G)∥ + n)/2r.
Third step, center-order bound. From the inequality direction of Gustafson’s theorem
cp(G) ≤ 5/8, together with the expansion cp(G) = (1/n2) ∑︁ g ∥CG(g)∥: central elements
contribute ∥Z(G)∥·n, noncentral elements contribute ≤ (n−∥Z(G)∥)·(n/2), so cp(G) ≤
(∥Z(G)∥·n+(n−∥Z(G)∥)·n/2)/n2 = (n+∥Z(G)∥)/(2n). Setting (n+∥Z(G)∥)/(2n) ≤ 5/8
gives 4(n + ∥Z(G)∥) ≤ 5n, i.e. ∥Z(G)∥ ≤ n/4. The center-order bound for nonabelian
groups is thus read off, and this step uses only the inequality direction of Gustafson’s
theorem, not its equality characterization.
Fourth step, substitution. Since ∥Z(G)∥ ≤ n/4 makes ((2r − 1)∥Z(G)∥ + n)/2r
monotonically increasing in ∥Z(G)∥ (coefficient (2r − 1)/2r > 0), Dr ≤ ((2r − 1)· (n/4) +
n)/2r = ((2r − 1 + 4) · n)/(4 · 2r) = (2r + 3) · n/(4 · 2r). The argument for r ≥ 2 is
thus complete. For r = 1 the right-hand side is (2 + 3)n/(4 · 2) = 5n/8, i.e. Gustafson’s
theorem itself, not reproved here. This completes the proof.
Commentary and boundary. First, every step of the estimate chain is a strict inequal-
ity or a monotone substitution, with no conjectural component; the bound (2r +3)/(4·2r)
decreases monotonically in r and tends to 1/4 as r → ∞, consistent with the pointwise
behavior Dr/n → ∥Z(G)∥/n ≤ 1/4, although this chapter does not use the quantitative
form of that limit. Second, the bound 1/2 of the first step and the center-order bound
n/4 of the third step are two independent inputs, the former an argument on the index of
a proper subgroup, the latter Gustafson’s inequality; both attain equality simultaneously
11
in the equality case, which is the source of the mechanism of the equality characterization
of 4.3. Third, the bound k(G) ≤ 5n/8 for r = 1 and the bound for r ≥ 2 are unified
in form, but the proof paths differ: for r = 1 there is no room for splitting off a central
term (the first moment of ρ is the number of conjugacy classes), so the classical theorem
must be cited.
4.3 Equality Characterization
One-way chain (equality =⇒ ∥G : Z(G)∥ = 4). Suppose Dr attains equality in the
right-hand side of 4.2 for some fixed r ≥ 1. Tracing the estimate chain: the fourth step
is a monotone substitution, and equality requires ∥Z(G)∥ = n/4; the third step is an
inequality, and equality likewise requires ∥Z(G)∥ = n/4 (since the monotonicity of the
fourth step is strict, ∥Z(G)∥ < n/4 would make the fourth step strictly less than the right-
hand side). Hence ∥G : Z(G)∥ = n/(n/4) = 4. The same conclusion in the case r = 1 is
the equality direction of Gustafson’s theorem, cited here. Note that for r ≥ 2 the central-
term splitting of the second step taking equality also requires all noncentral elements to
have ρ equal to 1/2; this condition is automatically satisfied when ∥G : Z(G)∥ = 4 (see
the reverse chain), so the sufficiency of the one-way chain is borne by ∥Z(G)∥ = n/4
alone, with no additional hypothesis needed.
Reverse chain (∥G : Z(G)∥ = 4 =⇒ equality). Suppose ∥G : Z(G)∥ = 4. Then
G/Z(G) is a group of order 4. If G/Z(G) were cyclic, there would exist g with G =
Z(G)⟨g⟩, making G abelian, contradicting the nonabelian hypothesis; hence G/Z(G) ∼= V4
(the Klein four-group), and every nontrivial element has order 2. Thus for g /∈ Z(G),
(gZ(G))2 = Z(G), i.e. g2 ∈ Z(G).
Take g /∈ Z(G) and consider Z(G)⟨g⟩ = {z · gk : z ∈ Z(G), k ∈ {0, 1}} = Z(G) ∪
Z(G)g. This set is a subgroup (g2 ∈ Z(G) guarantees closure under multiplication), of
order 2∥Z(G)∥ = n/2, and it is abelian: the commutator of z1gk1 and z2gk2 is the ratio
of gk1z1z2gk2 and gk2z2z1gk1, equal to gk1gk2g−k2g−k1 = 1 (z central, powers of g commute
with each other). Hence Z(G)⟨g⟩ ⊆ CG(g). On the other hand, since g /∈ Z(G) we have
CG(g) ̸= G, and since Z(G)⟨g⟩ has order n/2, is contained in CG(g), and CG(g) is a proper
subgroup of G whose order does not exceed n/2, we get CG(g) = Z(G)⟨g⟩, ∥CG(g)∥ = n/2,
and ρG(g) = 1/2 holds exactly. This argument is uniform for every g /∈ Z(G), so all
noncentral elements have ρ equal to 1/2. Substituting into Dr: Dr = ∥Z(G)∥ · 1 + (n −
∥Z(G)∥) · (1/2)r = (n/4) + (3n/4) · (1/2)r = (n/4)(1 + 3/2r) = (2r + 3) · n/(4 · 2r), which
equals the right-hand side of 4.2. This completes the proof.
Commentary. The reverse chain also proves that “for a group with center of index 4,
all noncentral elements have ρ constantly 1/2”, a fact used repeatedly in the building-
block construction of 4.4. The “if and only if” of the equality characterization holds
independently for each fixed r ≥ 1 and does not vary with r, because the equality
condition involves only the center order and the value of ρ, independently of the power
of r. Potential boundary: if G is abelian, then ∥G : Z(G)∥ = 1, ρ ≡ 1, and Dr = n
is strictly greater than the right-hand side (2r + 3)n/(4 · 2r) (which for r ≥ 1 is < n),
so abelian groups do not enter the equality discussion, and the nonabelian hypothesis of
Theorem 1 is indispensable.
12
4.4 Classification of Standard Building Blocks
Construction side (equality group =⇒ building block). Suppose ∥G : Z(G)∥ = 4 and
n = ∥G∥. Choose g /∈ Z(G) and set A = Z(G)⟨g⟩. By the argument of the reverse chain
of 4.3, A is an abelian subgroup of order n/2; a subgroup of index 2 is necessarily normal
(the left and right cosets of a subgroup of index 2 coincide), so A ◁ G. Take h /∈ A; then
G = A ∪ Ah and h2 ∈ A.
Let τ := Ad(h)|A be the automorphism of A given by restricting conjugation. Since
h2 ∈ A and A is abelian, τ 2 = Ad(h2)|A = id, i.e. τ is an involution. The fixed subgroup
Fix(τ) = CA(h): Z(G) ⊆ Fix(τ) (central elements commute with h); conversely, if
a ∈ Fix(τ), then a commutes with the elements of Z(G), with h, and with the elements
of A (A abelian), and since every element is of the form a′ or a′h (a′ ∈ A), we get
a ∈ Z(G). Hence Fix(τ) = Z(G) and [A : Fix(τ)] = ∥A∥/∥Z(G)∥ = (n/2)/(n/4) = 2,
consistent with the building-block condition [A : Fix(τ)] = 2.
The twist element w := h2 commutes with h and with the elements of A (A abelian),
so w ∈ Z(G) = Fix(τ). The element w depends on the choice of h: replacing h by
ah (a ∈ A) gives w′ = (ah)2 = a · τ(a) · w, so w is determined in Fix(τ) only up
to the coset of (1 + τ)A = {a · τ(a) : a ∈ A}. Verification that (1 + τ)A ⊆ Fix(τ):
τ(a · τ(a)) = τ(a) · a = a · τ(a), so elements of (1 + τ)A are fixed by τ. This coset
[w] makes the construction well defined: if w′ = a · τ(a) · w, the map b ↦→ ab gives an
isomorphism from the construction with twist element w to the construction with w′—
(ab)2 = a · τ(a) · w = w′, and (ab)c(ab)−1 = a · τ(c) · a−1 = τ(c) (A abelian). As h ranges
over G \ A, w ranges over the whole coset, so [w] is uniquely determined by (G, A).
Reverse side (building block =⇒ equality group). Given a building block (A, τ, [w]),
choose a representative w and construct G = A ⋊ C2 with b2 = w and bab−1 = τ(a). An
element a ∈ A commutes with all elements if and only if τ(a) = a, so Z(G) = Fix(τ);
an element of the form xb (x ∈ A) does not commute with all of A (τ ̸= id), so it is not
central. Hence ∥G : Z(G)∥ = 2 · [A : Fix(τ)] = 4. Then the reverse chain of 4.3 gives
equality.
Bijection. Given an equality group G together with an index-2 abelian subgroup
A, the above procedure gives a building block (A, τ, [w]); an isomorphism (G, A) →
(G′, A′) restricts to a base-group isomorphism preserving τ and [w], and conversely a
base-group isomorphism preserving τ and [w] extends to an isomorphism between the
two constructions. Hence the isomorphism classes of building blocks are in bijection with
the isomorphism classes of (G, A); forgetting A gives the surjection “every equality group
is isomorphic to some building block”.
Readings. Examples of building blocks: D4 (A = C4, τ inversion, [w] = [1]); Q8
(same, (1 + τ)A = {1}, [w] = {−1}); D4 × C2 (A = C4 × C2, τ inversion on the C4
component, [w] = [(0, 0)]).
Every equality group has exactly three index-2 abelian subgroups, argued in two steps.
First step, an abelian subgroup of index 2 must contain the center. Let A be an
abelian subgroup of index 2 of G that does not contain Z(G). Take z ∈ Z(G)\A. By the
normality of index 2, G = A∪ Az. Every element is of the form a· zk (a ∈ A, k ∈ {0, 1});
the commutator of two such elements a1zk1 and a2zk2 is a1a2a−1 2 a−1 1 · zk1zk2z−k2z−k1 = 1
(A abelian, z central). Hence G is abelian, contradicting the nonabelian hypothesis.
Therefore A ⊇ Z(G). The key here: index 2 gives the dichotomous decomposition G =
A ∪ Az, and the abelianness of A together with the centrality of z makes commutativity
hold pair by pair, closing the contradiction.
13
Second step, index-2 subgroups containing Z(G) are in bijection with index-2 sub-
groups of G/Z(G). The correspondence is given by the quotient map π : G → G/Z(G):
A ↦→ A/Z(G) is injective (invertible when A ⊇ Z(G), A = π−1(A/Z(G))), and surjective
since the lift π−1(B) of any index-2 subgroup B ≤ G/Z(G) works (B has index 2, hence is
normal, and its lift is a subgroup of G of index 2). Since G/Z(G) ∼= V4 has exactly three
subgroups of order 2 (one generated by each of the three nontrivial elements of V4), each
of index 2 in V4, each lifts to one index-2 subgroup. The lift Z(G)⟨g⟩ (with g2 ∈ Z(G))
is abelian by the argument of the reverse chain of 4.3. Hence there are exactly three
index-2 abelian subgroups, and every equality group has exactly three presentations, the
labeling isomorphism classes being distinguished by [w].
The machine checks found 6 equality classes among the 9 nonabelian isomorphism
classes of order 16, all in building-block form, in agreement with the construction side of
the three-step argument.
Risks and limitations. First, the bijection statement of 4.4, “the isomorphism classes
of building blocks are in bijection with the isomorphism classes of (G, A)”, is a rigorous
proof, but the “surjection forgetting A” is not an injection: the same equality group
can have several index-2 abelian subgroups (exactly three), so the building-block classi-
fication classifies pairs together with a subgroup rather than groups themselves, and the
main text explicitly distinguishes this. Second, the well-definedness of [w] depends on
the verification that (1 + τ)A ⊆ Fix(τ), which uses only that τ is an involution and A is
abelian, with complete conditions. Third, the equality characterization in the case r = 1
cites Gustafson’s theorem, which this paper does not reprove; the equality characteriza-
tion for r ≥ 2 is independently carried by the estimate chain of this chapter, and the
two paths meet at r = 1 without depending on each other. Fourth, the building-block
parametrization of Theorem 1(iii) does not claim validity for a larger range of groups; its
applicability boundary is strictly the equality groups with ∥G : Z(G)∥ = 4, and groups
outside this range do not enter the construction of this chapter.
5 The η Channel Decomposition
This chapter establishes the character channel decomposition of the defect factor at the
r = 2 section, and iterates the same Parseval mechanism to the whole spectral family. Sec-
tion 5.1 states the four items of the main theorem; 5.2 gives the six-step direct proof and
the five-group reading verification; 5.3 defines the higher channel coefficients c(r) η , proves
the higher channel identity, registers the degree-weighted identity as an unnumbered re-
mark, and gives the connection reading with Theorem 1 of Chapter 4 and the r = 3
witness of MC-5; 5.4 registers the D2 infimum. Notation: G is a finite group, n = ∥G∥;
Irr(G) is the set of irreducible complex characters; ⟨·,·⟩ is the standard inner product
on the space of class functions, i.e. for class functions u, v, ⟨u, v⟩ = (1/n) ∑︁ g u(g) · v(g),
the inner product being conjugate-linear in the second variable; f(g) = ∥CG(g)∥ is the
centralizer-order class function; ρG(g) = f(g)/n is the normalized centralizer spectrum;
Dr(G) = ∑︁ g ρG(g)r is the defect factor, identified by Propositions 3.1 and 3.2 of Chap-
ter 3 with ∥H1(Fr, G)∥/nr−1. The chapter is restricted to finite groups; infinite groups
and measure-theoretic versions are outside its scope. ¯χ denotes the complex conjugate
character of χ, and ¯η likewise. No symbols other than the above appear in this chapter.
14
5.1 Main Theorem
Theorem 3. Let G be a finite group and n = ∥G∥. For η ∈ Irr(G) define cη :=∑︁
χ∈Irr(G)⟨χ ⊗ ¯χ, η⟩. Then:
(i) cη is a nonnegative integer, and cη = (1/n) ∑︁ g ∥CG(g)∥ · ¯η(g); c1 = k(G), where
k(G) is the number of conjugacy classes;
(ii) channel identity: ∥H1(F2, G)∥ = ∑︁ η∈Irr(G) c2 η, equivalently D2(G) = (1/n) ∑︁ η c2 η;
(iii) genus decomposition: D2(G) = k(G)2/n + (1/n) ∑︁ η̸=1 c2 η; the first term on the
right-hand side is the Cauchy–Schwarz lower bound n · cp(G)2, which holds for all fi-
nite groups irrespective of abelianness; the particularity of abelian groups is only that all
nonprincipal channels vanish, making the genus disappear;
(iv) new lower bound: D2(G) ≥ (k(G)2 + t)/n, where t = #{η ̸= 1 : cη ≥ 1}
is the number of nonprincipal participating channels; equality holds if and only if each
participating nonprincipal channel occurs with multiplicity exactly 1.
The logical relation of the four items must be clarified first. (i) establishes the non-
negative integrality of cη, its centralizer summation expression, and the principal channel
value, and is the algebraic foundation of all subsequent derivations. (ii) is the load-
bearing identity, obtained by Parseval expansion, and contains no inequality. (iii) is
obtained from (ii) by splitting off the principal channel, its significance being that it
exhibits the Cauchy–Schwarz lower bound k(G)2/n as the principal channel contribu-
tion, so that the genus (the difference between the lower bound and D2) acquires the
structure of a sum of squares. (iv) is a quantitative corollary of (iii), reducing the lower
bound for the sum of squares of nonprincipal channels to the count of participating chan-
nels t, and giving the equality characterization. Of the four items, (ii) is an identity,
and (i), (iii), (iv) are all derived from it; the ranges of validity of (iii) and (iv) are the
same as that of (ii), with no additional abelianness or character-linearity conditions. The
derivation of c1 = k(G) depends only on the orthonormality of irreducible characters:
for every χ, ⟨χ ⊗ ¯χ, 1⟩ = ⟨χ, χ · 1⟩ = ⟨χ, χ⟩ = 1, which holds for nonlinear χ as well, so
c1 = ∑︁ χ 1 = ∥ Irr(G)∥ = k(G), for all finite groups, requiring neither linearity of χ nor
abelianness of G.
15
Roadmap for Theorem 2 (η-channel decomposition at r = 2)
Character data (class
functions and Irr(G))
Centralizer class func-
tion f(g) = ∥CG(g)∥
Expand f in the basis
Irr(G): coefficients cη =
⟨f, η⟩
Parseval: ∥H1(F2, G)∥ =∑︁
η c2 η and D2 = (1/n) ∑︁ η c2 η
Split principal channel: D2 =
k(G)2
n + 1 n ∑︁ η̸=1 c2 η
Count participating channels:
D2 ≥ k(G)2+t n where t = #{η ̸= 1 : cη ≥ 1}
Legend: blue = input character data; green = centralizer function; yellow = channel coefficients;
red = sum-of-squares identity; purple = genus decomposition; orange = channel-count lower bound.
Figure 2: The Parseval mechanism behind the η-channel identity, genus decomposition,
and the participating-channel lower bound.
5.2 Proof
First step, column orthogonality. For g ∈ G, ∥CG(g)∥ = ∑︁ χ∈Irr(G) |χ(g)|2. This is the
column orthogonality relation of the character table in the form at a single element: it
is read off from the decomposition of the regular character ρreg = ∑︁ χ χ(1) · χ together
with the conjugate form of ∥CG(g)∥ = (1/n) ∑︁ χ χ(1)χ(g)· χ(g), or equivalently obtained
directly from ∑︁ χ χ(g)·χ(g) = ∥CG(g)∥. The premise is that G is finite and the character
table exists; no other assumption. Applicability boundary: this holds for all finite groups
and does not require abelianness.
Second step, two expansions of f. By the first step, the class function f(g) = ∥CG(g)∥
satisfies f(g) = ∑︁ χ |χ(g)|2 = ∑︁ χ χ(g) · ¯χ(g). On the other hand, Irr(G) forms an
orthonormal basis of the space of class functions under the standard inner product, so
f has a unique expansion f = ∑︁ η c′ ηη, with coefficients given by the inner product:
c′ η = ⟨f, η⟩ = (1/n) ∑︁ g f(g) · ¯η(g). The two expansions are two representations of the
same class function, and their equality is a direct corollary of the orthonormality of
characters and contains no independent information. The premise is the orthonormality
of Irr(G), with the same applicability boundary of all finite groups.
Third step, c′ η = cη and the principal channel value. For each χ, the character of χ⊗ ¯χ
takes the value χ(g)· ¯χ(g) = |χ(g)|2 at g. Hence ⟨|χ|2, η⟩ = ⟨χ⊗ ¯χ, η⟩, both being the inner
product of χ ⊗ ¯χ with η. Summing over χ gives c′ η = ∑︁ χ⟨|χ|2, η⟩ = ∑︁ χ⟨χ ⊗ ¯χ, η⟩ = cη.
The multiplicities in the tensor product decomposition are nonnegative integers, so cη is
a nonnegative integer; the first half of (i) holds, and its centralizer summation expression
is given directly by the expansion of c′ η. Principal channel: c1 = ∑︁ χ⟨χ ⊗ ¯χ, 1⟩. For
each χ, ⟨χ ⊗ ¯χ, 1⟩ = ⟨χ, χ · 1⟩ = ⟨χ, χ⟩ = 1, the last step being the orthonormality of
irreducible characters. Hence c1 = ∑︁ χ 1 = ∥ Irr(G)∥ = k(G). The conditions of validity
must be made explicit here: ⟨χ, χ⟩ = 1 holds for every irreducible character, irrespective
of whether χ(1) is 1, and irrespective of whether G is abelian; hence c1 = k(G) holds for
all finite groups.
Fourth step, Parseval identity. Apply the Parseval identity (Pythagorean theorem)
16
to the class function f in the orthonormal basis Irr(G): (1/n) ∑︁ g |f(g)|2 = ∑︁ η |⟨f, η⟩|2.
Since f is real-valued, |f(g)|2 = f(g)2, and cη = ⟨f, η⟩ is real (f real-valued, and the
conjugate pairing of ¯η with η gives a real inner product), so the right-hand side is ∑︁ η c2 η.
The left-hand side is (1/n) ∑︁ g f(g)2 = (1/n) ∑︁ g ∥CG(g)∥2, which by Proposition 3.1 of
Chapter 3 with r = 2 equals ∥H1(F2, G)∥. Hence ∥H1(F2, G)∥ = ∑︁ η c2 η, i.e. D2(G) =
∥H1(F2, G)∥/n = (1/n) ∑︁ η c2 η, and (ii) holds. The premises are the Parseval identity and
Proposition 3.1, with applicability boundary all finite groups.
Fifth step, genus decomposition and the Cauchy–Schwarz lower bound. Splitting off
the principal channel from (ii): D2 = (1/n)(c2 1+∑︁ η̸=1 c2 η). By the third step c1 = k(G), so
D2 = k(G)2/n+(1/n) ∑︁ η̸=1 c2 η, and the decomposition formula of (iii) holds. The Cauchy–
Schwarz inequality gives D2 = ∑︁ g ρG(g)2 ≥ (1/n)(∑︁ g ρG(g))2 = (1/n) · D2 1 = k(G)2/n,
the last step by Proposition 3.2(iii) of Chapter 3, D1 = k(G). This lower bound coincides
with the principal channel term of (iii), i.e. the principal channel term is exactly the
Cauchy–Schwarz lower bound n · cp(G)2 (since cp(G) = k(G)/n, n · cp(G)2 = k(G)2/n).
The conditions of validity must be made explicit here: the Cauchy–Schwarz inequality
holds for any family of real numbers, and does not require symmetry of the distribution of
ρ or abelianness of G; the coincidence of the principal channel term with the lower bound
comes from c1 = k(G), and c1 = k(G) holds for all finite groups. The particularity of
abelian groups is that in this case ρG ≡ 1 (the centralizer of every element is G), f = n·1,
the expansion of f has only the principal channel, all nonprincipal channels have cη = 0,
the genus (1/n) ∑︁ η̸=1 c2 η = 0, and Cauchy–Schwarz takes equality; this particularity does
not change the validity of (iii) for nonabelian groups.
Sixth step, new lower bound and equality characterization. From (ii) and the non-
negative integrality of cη, for every participating nonprincipal channel η ̸= 1 (i.e. cη ≥ 1),
c2 η ≥ 1. The t participating channels each contribute at least 1, so ∑︁ η̸=1 c2 η ≥ t. Sub-
stituting into (iii) gives D2 ≥ k(G)2/n + t/n = (k(G)2 + t)/n, and (iv) holds. Equality
condition: ∑︁ η̸=1 c2 η = t if and only if each participating cη is exactly 1 (a nonnegative
integer ≥ 1 has square equal to 1 if and only if it equals 1); and only then does (iv) take
equality. If some participating channel has cη ≥ 2, then c2 η ≥ 4 > 1, ∑︁ η̸=1 c2 η > t, and
D2 is strictly greater than the new lower bound, with positive genus. The premises are
the nonnegative integrality of cη and the definition of t, with applicability boundary all
finite groups.
Five-group reading verification. With the hand-computed character tables of Ap-
pendix A, the four items are verified bitwise, with the following readings. S3 (n = 6, k =
3): c = (3, 1, 1), ∑︁ c2 = 11 = ∥H1(F2, S3)∥, D2 = 11/6, t = 2, new bound (9 + 2)/6 =
11/6, equality. A4 (n = 12, k = 4): c = (4, 1, 1, 2), ∑︁ c2 = 22, D2 = 22/12 = 11/6,
t = 3, new bound (16 + 3)/12 = 19/12 < 11/6, leaving genus 1/4. Q8 (n = 8, k = 5):
c = (5, 1, 1, 1, 0), ∑︁ c2 = 28, D2 = 28/8 = 7/2, t = 3, new bound (25+3)/8 = 7/2, equal-
ity. D4 (n = 8, k = 5): c = (5, 1, 1, 1, 0), ∑︁ c2 = 28, D2 = 7/2, t = 3, new bound 7/2,
equality. A5 (n = 60, k = 5): c = (5, 3, 3, 3, 5), ∑︁ c2 = 25 + 9 · 3 + 25 = 77, D2 = 77/60,
t = 4, new bound (25+4)/60 = 29/60 < 77/60, leaving genus 4/5. The structure of three
groups attaining equality and two groups leaving genus shows that the bound of (iv) is
not vacuous and that both equality and non-equality are realizable. The participation
criterion is given by the adjointness of the inner product: ⟨χ⊗ ¯χ, η⟩ = ⟨χ, χ· ¯η⟩ = ⟨χ, χ¯η⟩,
so η participates (cη ≥ 1) if and only if the tensor action χ ↦→ χ¯η has a fixed point on
Irr(G), i.e. there exists χ with χ¯η = χ. This criterion reduces the count of participat-
ing channels to a fixed-point count of a permutation action, providing a combinatorial
17
reading for the hand verification on the five groups.
5.3 Higher Channel Expansion of the Spectral Family
Theorem 2 treats the channel decomposition for r = 2. This subsection iterates the
same Parseval mechanism to the whole spectral family. For r ≥ 2 and η ∈ Irr(G) define
c(r) η := ⟨η, f (r−1)⟩ = ∑︁ χ1,...,χr−1∈Irr(G)⟨η, χ1 ⊗ ¯χ1 ⊗···⊗χr−1 ⊗ ¯χr−1⟩, i.e. the multiplicity of
¯η in the tensor-product character ⊗i(χi ⊗ ¯χi) summed over all (r − 1)-tuples. For r = 2
the sum degenerates to one term, c(2) η = ⟨η, f⟩ = cη (f real-valued, so ⟨η, f⟩ and ⟨f, η⟩ are
mutually conjugate, and since cη is real, they are equal). The c(r) η are nonnegative integers,
directly guaranteed by the multiplicity properties of tensor product decompositions.
Proposition 3 (Higher channel identity). For all r ≥ 2, ∥H 1(Fr, G)∥ = ∑︁ η∈Irr(G) cη ·c(r) η .
For r = 2 the right-hand side is ∑︁ η c2 η, i.e. the Parseval form of Theorem 2(ii).
Proof. Both f and f (r−1) are real-valued class functions. For real-valued class functions
u, v, the inner product expands in the orthonormal basis Irr(G) as (1/n) ∑︁ g u(g)· v(g) =
⟨u, v⟩ = ∑︁ η⟨u, η⟩ · ⟨η, v⟩, the last step being the expansion form of Parseval. Taking
u = f and v = f (r−1), the left-hand side is (1/n) ∑︁ g f(g) · f(g)r−1 = (1/n) ∑︁ g f(g)r =
∥H1(Fr, G)∥, the last step by Proposition 3.1 of Chapter 3 with rank r. The first factor
on the right-hand side is ⟨f, η⟩ = cη, and the second factor ⟨η, f (r−1)⟩ = c(r) η is by defini-
tion the sum of multiplicities of ¯η in the tensor product, a nonnegative integer. Hence
∥H1(Fr, G)∥ = ∑︁ η cη · c(r) η . For r = 2, v = f, c(2) η = cη, and the right-hand side becomes∑︁
η c2 η, consistent with Theorem 2(ii). The premises are the real-valuedness of f and the
Parseval expansion; applicability boundary all finite groups and all r ≥ 2.
Unnumbered remark (degree-weighted identity). ∑︁ η∈Irr(G) η(1) · cη = n. Derivation:
the left-hand side equals ∑︁ χ⟨χ⊗ ¯χ, ∑︁ η η(1)·η⟩ = ∑︁ χ⟨χ⊗ ¯χ, ρreg⟩, where ρreg is the regular
character (ρreg(e) = n, ρreg(g) = 0 for g ̸= e), the last step using the decomposition of the
regular character ρreg = ∑︁ η η(1)· η. And ⟨χ⊗ ¯χ, ρreg⟩ = (χ⊗ ¯χ)(e) = χ(1)2, the last step
using the inner product with the regular character: for any character θ, ⟨θ, ρreg⟩ = θ(e).
Hence the left-hand side equals ∑︁ χ χ(1)2 = n, the last step being the identity for the
sum of squares of character degrees. Splitting off the principal channel (the η = 1 term
is 1(1) · c1 = k(G)) gives ∑︁ η̸=1 η(1) · cη = n − k(G). This identity gives a total degree
constraint on the nonprincipal channels. Reading it together with Theorem 2(iv): when
the new lower bound takes equality, each participating channel has multiplicity 1, and the
sum of the degrees of the participating channels is exactly n − k(G). The three equality
examples of Appendix A are precisely this case: S3 gives 1 + 2 = 3 = 6 − 3; Q8 and D4
give 1 + 1 + 1 = 3 = 8 − 5. Note that the degree-weighted sum involves the product of
the multiplicity cη and the character degree, which is a different quantity from the sum of
squares ∑︁ c2 η; reading the two together gives structural constraints on the participating
channels, but in general is not sufficient to determine the cη vector uniquely.
Readings (connection with Theorem 1 of Chapter 4). For equality groups (∥G :
Z(G)∥ = 4), the spectral family is locked by Theorem 1 of Chapter 4 as ∥H 1(Fr, G)∥ =
nr(2r + 3)/(4 · 2r) for all r ≥ 1. Substituting into Proposition 5.3 gives ∑︁ η cη · c(r) η =
nr(2r + 3)/(4 · 2r) for all r ≥ 2. For r = 2 the right-hand side is n2 · 7/16 = 7n2/16, i.e.
k(G)2+∑︁ η̸=1 c2 η = 7n2/16: the equality condition uniquely locks the sum of squares of the
nonprincipal channels as 7n2/16− k(G)2. The genus of the new lower bound of Theorem
18
2(iv) on equality groups is (7n2/16 − k(G)2 − t)/n. For D4 and Q8 (n = 8, k = 5, t = 3):
7·64/16 = 28, 28−25−3 = 0, the genus is zero and the new lower bound takes equality; for
the other equality groups (e.g. D4 × C2, n = 16, k = 10) the genus is positive, displaying
a channel structure with nonprincipal channel multiplicities ≥ 2. The extended ledger
item MC-5 verifies bitwise the case r = 3 on S3, A4, Q8, D4, A5: the Burnside readings of
∥H1(F3, G)∥, 49, 178, 176, 176, 3675 (in the order S3, A4, Q8, D4, A5), agree bitwise with
the channel readings ∑︁ η cη · c(3) η ; the c(3) vectors S3 : (11, 7, 9), A4 : (22, 13, 13, 32),
Q8 and D4 : (28, 12, 12, 12, 0), A5 : (77, 181, 181, 233, 301) pass bitwise for nonnegative
integrality. Verdict: passed. Correspondence: Chapter 5, Section 5.3. The evidence level
of MC-5 is the witnessing level: the five-group verification at r = 3 does not constitute
a deciding procedure for Proposition 5.3, whose general form is carried by the Parseval
expansion proof; the function of MC-5 is to confirm the bitwise reproducibility of the
identity on concrete groups and to exclude mismatches of symbolic conventions at the
implementation level.
5.4 Infimum Remark
The infimum of D2 over nonabelian finite groups is 1 and is not attained. The precise
statement is as follows: D2(G) = ∑︁ g ρG(g)2, where the identity term ρG(e) = f(e)/n = 1
contributes 1; the remaining n − 1 terms have ρG(g) > 0 (since ∥CG(g)∥ ≥ 1), so each
term is strictly positive and D2(G) > 1. Equality would require all nonidentity terms to
vanish, i.e. ρG(g) = 0 for g ̸= e, which would require ∥CG(g)∥ = 0, impossible. Hence
D2(G) > 1 holds for all nonabelian finite groups, and the infimum 1 is not attained. This
conclusion is a rigorous proof and does not depend on any estimate.
A family approaching it is given by the projective special linear groups. Take G =
PSL(2, q), with q an odd prime power, ∥G∥ = q(q2 − 1)/2. The centralizer order of a
nonidentity element g is at most q + 1 (for odd q the centralizer of a nonidentity element
of PSL(2, q) is cyclic or dihedral, of order at most q + 1), so ρG(g) ≤ (q + 1)/∥G∥ =
(q + 1)/(q(q2 − 1)/2) = 2/(q(q − 1)) = O(q−2) for nonidentity elements. Substituting into
D2 − 1 = ∑︁ g̸=e ρG(g)2 ≤ (n− 1)· O(q−4) = O(∥G∥· q−4) = O(q(q2 − 1)/2· q−4) = O(1/q).
Hence D2(PSL(2, q))− 1 = O(1/q) → 0 as q → ∞. This estimate is asymptotic: for fixed
q it is only a finite bound and does not constitute a quantitative assertion about concrete
groups; the constant in O(1/q) is not made explicit and is a crude bound. The range of
q is odd prime powers, and the limit form as q → ∞ is an asymptotic statement, not
constructively attained.
Mechanism demonstration readings. The four examples of the Frobenius family Cp ⋊
Cq of MC-3, with (p, q) = (7, 3), (23, 11), (47, 23), (167, 83), have exact values of D2 −
1 after on-the-spot correction equal to 20/21, 156/253, 600/1081, 7140/13861 (decimals
0.952, 0.617, 0.555, 0.515), decreasing monotonically, but the limit of this subfamily (the
subfamily q = (p − 1)/2) is 1/2 (i.e. D2 → 3/2, see Chapter 8, Section 8.2), so it does
not constitute a sequence approaching the infimum; these readings retain the mechanism-
demonstration function, showing that the spectrum-concentration mechanism is realizable
at low order, but they do not bear any assertion about the rate of approach or the
attainment of the infimum. The initial readings serve only as evidence retained for the
correction procedure and are not used as evidence. The exact values of D2 are rational
numbers, and the floating-point readings are decimal displays; monotonicity comes from
the order relation of the exact values, not from floating-point comparison.
Risks and limitations
19
First, the four items of Theorem 2 are all rigorously proved, with range of validity
all finite groups, with no additional abelianness or character-linearity conditions. The
derivation of c1 = k(G) depends only on the orthonormality of irreducible characters
and holds for nonlinear χ as well; the principal channel term equals the Cauchy–Schwarz
lower bound for all finite groups, and the particularity of abelian groups is only that all
nonprincipal channels vanish, making the genus disappear.
Second, Proposition 5.3 is rigorously proved, with range of validity all finite groups
and all r ≥ 2. The nonnegative integrality of c(r) η is guaranteed by the multiplicity
properties of tensor product decompositions, with no additional hypothesis. The degree-
weighted identity is rigorously proved, and its corollary ∑︁ η̸=1 η(1)cη = n − k(G) gives a
total degree constraint on the nonprincipal channels, but in general is not sufficient to
determine the cη vector uniquely.
Third, the five-group verification of MC-5 at r = 3 is at the witnessing level, covering
the r = 3 section and five groups, not covering r ≥ 4 nor groups other than the five;
the generality of Proposition 5.3 is borne by the proof, and the function of the machine
check is limited to excluding symbolic mismatches at the implementation level. In the
machine-check ledger of Chapter 2, the five-group readings of MC-4 are at the deciding
level (bitwise reenactment of the hand-computed character tables), while MC-5 is at the
witnessing level; the evidence levels of the two must be distinguished when citing them.
Fourth, the infimum statement of 5.4 has two layers: the strict inequality D2 > 1 is
at the deciding level (algebraic proof, not depending on estimates); the O(1/q) approach
of the PSL(2, q) family is at the analytic level (asymptotic, not constructive); the four
readings of the Frobenius family are at the demonstration level (floating-point display,
not used as evidence). The boundaries of the three layers must not be conflated, and
demonstration-level readings must not be read as a deciding procedure or a quantitative
theorem.
Fifth, no floating point is used as proof evidence in this chapter. The exact values of
the five-group readings are borne by the character tables of Appendix A, the Burnside
readings and c(3) vectors of MC-5 are integers, and the floating-point readings of MC-
3 are only for display. The conjugate position of cη and the multiplicity direction of
c(r) η must be kept consistent: cη = ⟨f, η⟩ is conjugate-linear in the second variable, and
c(r) η = ⟨η, f (r−1)⟩ is conjugate-linear in the first variable; their product gives the Parseval
form c2 η for r = 2, and this consistency is verified step by step in the fourth step of 5.2
and in the proof of Proposition 5.3.
6 Summary of Machine-Check Readings
This chapter summarizes the composite readings of the five ledger items of Chapter 2
(MC-1, MC-4, MC-3, MC-5, and the external reconciliation) along the three main lines.
The summary level introduces no new numerical claims; its function is to place the
witnesses scattered among the items along the three lines of Theorem 1, Theorem 2, and
the infimum structure, and to mark which readings are at the deciding level, which at the
witnessing level, and which at the demonstration level. All readings are borne by exact
rational numbers or integers, with floating point appearing only in the display readings
of MC-3 and not used as evidence.
Three composite readings
20
First, the sharpness of the spectral bound is entirely borne by the groups with cen-
ter of index 4. MC-1 verifies r = 1, . . . , 6 group by group over 700 nonabelian group
constructions, with zero violations; the equality determination and the determination of
∥G : Z(G)∥ = 4 have zero inconsistencies, i.e. the two-way characterization of Theorem
1(ii) has no exception on the covering set. Exactly 6 of the 9 nonabelian isomorphism
classes of order 16 attain equality, in agreement with the construction side of the standard
building-block classification of Theorem 1(iii): all 6 equality classes are of building-block
form (A, τ, [w]), and the number of index-2 abelian subgroup presentations is always 3
for each class, in group-by-group alignment with the conclusion of the two-step count-
ing argument of Section 4.4 (an abelian subgroup of index 2 must contain the center,
and those containing the center correspond bijectively to the three order-2 subgroups of
G/Z(G) ∼= V4). The levels of the readings must be distinguished here: the 6 equality
classes of order 16 are at the deciding level (verified class by class after isomorphism
deduplication); the 504 equality building blocks of order 32 are at the witnessing level
(covering structural families and stratified sampling, not a full census); the nonabelian
groups of orders 24, 27, 30 and the full census of order 32 are not in the coverage, and this
gap is borne by the theorem proofs, the machine checks not bearing a deciding function.
The meaning of sharpness must be stated precisely: within the covering set there is no
construction for which Dr strictly exceeds (2r +3)∥G∥/(4·2r), and equality constructions
exist; this does not amount to “no sharper constant exists outside the covering set”,
which is borne by the proof of Theorem 1 (holding for all nonabelian finite groups) rather
than by the machine checks.
Second, the η channels close bitwise on the four assertions, and the higher expansion
obtains a witness at the r = 3 section. MC-4 verifies on the five hand-computed
character-table groups (S3, A4, Q8, D4, A5) the four sub-assertions of Theorem 2: the
nonnegative integrality of cη, the channel identity ∥H1(F2, G)∥ = ∑︁ η c2 η, the genus de-
composition D2 = k(G)2/n+(1/n) ∑︁ η̸=1 c2 η, and the new lower bound D2 ≥ (k(G)2+t)/n,
all passing bitwise. The readings are: S3 has c = (3, 1, 1), ∑︁ c2 = 11 = ∥H1(F2, S3)∥,
D2 = 11/6, t = 2, the new bound (9 +2)/6 = 11/6 taking equality; A4 has c = (4, 1, 1, 2),∑︁ c2 = 22, D2 = 11/6, t = 3, the new bound 19/12 strictly less than 11/6, leaving
genus; Q8 and D4 have c = (5, 1, 1, 1, 0), ∑︁ c2 = 28, D2 = 7/2, t = 3, the new bound
7/2 taking equality; A5 has c = (5, 3, 3, 3, 5), ∑︁ c2 = 77, D2 = 77/60, t = 4, the
new bound 29/60 strictly less than 77/60. The structure of three groups attaining
equality and two leaving genus shows that the new bound is not vacuous and that both
equality and non-equality are realizable. The higher channel expansion of the spectral
family (Chapter 5, Section 5.3) is witnessed at the r = 3 section by the extended
item MC-5: the Burnside readings of ∥H1(F3, G)∥, 49, 178, 176, 176, 3675 (in the order
S3, A4, Q8, D4, A5), agree bitwise with the channel readings ∑︁ η cη·c(3) η , and the c(3) vectors
(11, 7, 9), (22, 13, 13, 32), (28, 12, 12, 12, 0), (28, 12, 12, 12, 0), (77, 181, 181, 233, 301) pass
bitwise for nonnegative integrality. The level of this reading is the witnessing level: the
five-group verification at r = 3 does not constitute a deciding procedure for Proposition
5.3, whose general form is borne by the Parseval expansion proof; the function of MC-5
is to confirm the bitwise reproducibility of the identity on concrete groups and to exclude
mismatches of symbolic conventions (the conjugate position of cη, the multiplicity direc-
tion of c(r) η ) at the implementation level. On the whole covering set of 700 constructions,
there are zero violations of D2 · ∥G∥ ≥ k(G)2, and zero inconsistencies between equality
and abelianness; this is a table-independent witness of the Cauchy–Schwarz lower bound
direction of Theorem 2(iii).
21
Third, the infimum structure of D2 has two-end witnesses, and the middle structure
is not characterized. Lower end: the infimum of D2 over nonabelian groups is 1 and
is not attained, D2(G) = ∑︁ g ρG(g)2 > ρG(e)2 = 1, this being a strict inequality (the
remaining n − 1 terms are strictly positive). A family approaching it is borne by the
analytic estimate for PSL(2, q) (q an odd prime power): for nonidentity elements ρ =
O(q−2), and D2 − 1 = O(1/q) → 0, this estimate being at the asymptotic level, only a
finite bound for fixed q. The four examples of the Frobenius family Cp ⋊ Cq of MC-3,
with (p, q) = (7, 3), (23, 11), (47, 23), (167, 83), have readings of D2 − 1 after on-the-spot
correction equal to 0.952, 0.617, 0.555, 0.515, decreasing monotonically, but the limit of
this subfamily is 1/2 (i.e. D2 → 3/2, see Chapter 8, Section 8.2), so it does not constitute
a sequence approaching the infimum; these readings retain the mechanism-demonstration
function, showing that the spectrum-concentration mechanism is realizable at low order,
but they do not bear any assertion about the rate of approach or the attainment of the
infimum. Upper end: Theorem 1 gives Dr ≤ (2r + 3)∥G∥/(4 · 2r), D2 ≤ 7∥G∥/16, with
equality groups having center of index 4. The structure of the value set between the two
ends—i.e. the distribution of D2/∥G∥ over nonabelian groups, its limit points, and the
characterization of the value set for fixed r—is not resolved within the scope of this paper,
and is the direction of the first open problem of Chapter 9. The boundary of the “two-end
witness” must be made explicit: the lower end is a strict inequality plus an asymptotic
estimate (not constructively attained), and the upper end is a theorem-level sharp bound
plus an equality classification; the blank in the middle is not a computational gap but a
structural problem, and the covering set of the machine checks (700 constructions) does
not constitute an evidential basis for a value-set determination.
Reading levels and risk statement
The evidence levels of the three groups of readings must be marked item by item, to
avoid reading witnessing-level or demonstration-level readings as deciding-level. First, the
zero violations of the spectral bound and the consistency of the equality determination
are at the deciding level (group-by-group verification within the covering set, with no
exception after isomorphism deduplication); the presentation verification of the order-32
equality building blocks is at the witnessing level (504 building blocks plus 45 sampled
groups with zero failures of the six assertions, but not a full census). Second, the five-
group channel verification is at the deciding level (bitwise reenactment of the hand-
computed character tables, exact rational and algebraic number arithmetic); the r = 3
verification of MC-5 is at the witnessing level (five-group section, not covering general
r); the zero violations of the Cauchy–Schwarz direction over 700 constructions are at the
witnessing level (table-independent corollary, not depending on character tables). Third,
the strict inequality of the infimum is at the deciding level (algebraic proof of D2 > 1),
the approach estimate of PSL(2, q) is at the analytic level (asymptotic, not constructive),
and the four readings of MC-3 are at the demonstration level (floating-point display, not
used as evidence).
There are three potential risks. First, if the floating-point readings of MC-3
were read as quantitative evidence of the rate of approach, they would exceed their
demonstration-level function; the exact D2 values of the five in-text examples are
11/6, 11/6, 77/60, 7/2, 7, and the exact D2 − 1 values of the four Frobenius examples are
20/21, 156/253, 600/1081, 7140/13861 (the registered values after on-the-spot correction),
the floating-point readings being their decimal displays, and monotonicity coming from
the order relation of the exact values, not from floating-point comparison. Second,
the r = 3 witness of MC-5 does not cover r ≥ 4 nor groups other than the five; the
22
generality of Proposition 5.3 is borne by the proof, and the function of the machine check
is limited to excluding symbolic mismatches at the implementation level. Third, the
700 constructions of the covering set do not include the nonabelian groups of orders 24,
27, 30 and the full census of order 32; this gap must be made explicit at the summary
level and must not be concealed by the “zero violations” readings as if the coverage were
complete; the theorem proofs bear the coverage gaps, and the machine checks bear the
witnessing function, with this division of labor consistent across the three readings.
Connection with adjacent chapters. The first corresponds to Theorem 1 of Chapter
4 (the three-layer statement of 4.1, the upper bound of 4.2, the equality characterization
of 4.3, the building-block classification of 4.4); the second corresponds to Theorem 2 of
Chapter 5 (the four items of 5.1, the proof and five-group readings of 5.2) and Chapter 5,
Section 5.3 (Proposition 5.3 and the MC-5 witness); the third corresponds to Chapter 5,
Section 5.4 (infimum remark), Chapter 8, Section 8.2 (the limit-point attribution of the
Frobenius type), and Chapter 9, Section 9.2 (the first open problem). This chapter does
not repeat the proofs of the theorems; it only places the readings and marks their levels;
wherever a correspondence between a reading and a theorem statement is concerned, the
theorem number and section number are authoritative, and the overview of this chapter
does not replace them.
7 Negative Assets and Boundary Declarations
This chapter registers three negative assets and four boundary declarations. Assets N-1,
N-2, N-3 are all proved conclusions, each closing off a class of overstrong statements;
the boundary declarations are explicit statements of the scope of applicability and of
unresolved problems, and do not bear a theorem function. The boundary between the
two kinds of content is marked item by item in this chapter; declarations must not be read
as proved, and assets must not be read as heuristic speculation. Notation as in Chapter
3: n = ∥G∥, ρG(g) = ∥CG(g)∥/n, Dr(G) = ∑︁ g ρG(g)r, k(G) the number of conjugacy
classes, cp(G) = k(G)/n.
Asset N-1 (non-isoclinism-invariance of the raw spectrum)
Statement. The raw spectrum Dr is not an isoclinism invariant: there exist isoclinic
finite group pairs with different Dr.
Proof. Take G = D4 (the dihedral group of order 8) and H = D4 × C2 (of order
16). First step, verify that the two are isoclinic. The center Z(D4) = ⟨r2⟩ has order 2,
and the quotient D4/Z(D4) ∼= V4; the commutator subgroup [D4, D4] = ⟨r2⟩ ∼= C2. The
center Z(H) = ⟨r2⟩ × C2 has order 4, and the quotient H/Z(H) ∼= V4; the commutator
subgroup [H, H] = [D4, D4] × 1 ∼= C2. The isomorphisms of the two quotients are
canonical (both given by the two involution generator classes), and the commutator form
γ(gZ, xZ) = [g, x] agrees under the two isomorphisms (the C2 direct factor of H is central
and contributes no commutators). Hence D4 and D4 × C2 are isoclinic.
Second step, compute the direct product formula for Dr. For any finite group G and
abelian group C2, the spectrum of G × C2 is: ρG×C2((g, c)) = ∥CG(g)∥ · ∥C2∥/(∥G∥ · 2) =
∥CG(g)∥/∥G∥ = ρG(g), the same for both values of c ∈ C2 (C2 abelian, so the centralizer
contains the whole C2 factor). Hence Dr(G × C2) = ∑︁ (g,c) ρG(g)r = 2 · ∑︁ g ρG(g)r =
2 · Dr(G). This formula holds for all r ≥ 1, the conditions being that C2 is abelian and
the centralizer of the direct product factors, both of which are satisfied.
23
Third step, values. D2(D4) = 7/2 (from the readings of MC-4 of Chapter 2: for Q8
and D4, ∑︁ c2 = 28, D2 = 28/8 = 7/2). By the direct product formula, D2(D4 × C2) =
2 · (7/2) = 7. The two values are unequal, while the two groups are isoclinic. Hence the
raw spectrum Dr is not an isoclinism invariant. This completes the proof.
Legitimate form. Isoclinism invariance holds for the normalized form Dr/∥G∥ or
on fixed-order sections. The invariance of the normalized form is attributed to the
simultaneous-conjugacy-class generating function framework of Kaur–Prajapati–Prasad
(cited in Chapter 3, Section 3.3), and this paper does not use further content in that di-
rection. The fixed-order section means comparing Dr between groups of the same order;
the factor 2 of the direct product formula is then absorbed by the difference in order, and
the differences in Dr within an isoclinism class can be isolated. The function of N-1 is
to negate the overstrong statement “the raw Dr itself is an isoclinism invariant”, not to
negate the invariance of the normalized form.
Commentary. The derivation of the direct product formula Dr(G × C2) = 2 · Dr(G)
depends on the centrality of C2: every element of C2 commutes with all elements of
G × C2, so the centralizer decomposes as CG(g) × C2. If the direct factor is nonabelian,
the decomposition fails and the formula is invalid. This condition is indispensable. The
isoclinism determination of D4 and D4×C2 is a rigorous verification (the quotient groups,
commutator subgroups, and commutator forms checked one by one), not heuristic.
Asset N-2 (non-improvability of the spectral constant)
Statement. For each r ≥ 1, there is no constant c < (2r + 3)/(4 · 2r) such that every
nonabelian finite group satisfies Dr(G)/∥G∥ ≤ c.
Proof. Take G = D4 (n = 8). By the reverse chain of Chapter 4, Section 4.3,
∥D4 : Z(D4)∥ = 8/2 = 4, so D4 is an equality group, with Dr(D4) = (2r + 3) · 8/(4 · 2r),
i.e. Dr(D4)/∥D4∥ = (2r+3)/(4·2r) exactly for all r ≥ 1. If there existed c < (2r+3)/(4·2r)
such that every nonabelian group satisfied Dr/∥G∥ ≤ c, then D4 would violate this bound,
a contradiction. Hence no constant smaller than (2r + 3)/(4· 2r) can serve as a class-wide
upper bound. This completes the proof.
Commentary. The function of N-2 is to confirm that the constant of Theorem 1(i)
cannot be improved in the sense of “uniform over all nonabelian groups”. It does not
claim that the constant is sharp for every group (groups not attaining equality have
Dr/∥G∥ strictly less than the constant), but only that the supremum over the whole
class is exactly this constant. The existence of equality groups is guaranteed by the
building-block classification of 4.4, and D4 is the smallest equality group (order 8), so the
counterexample of N-2 can be realized at the smallest order. Note that N-2 negates “a
smaller class-wide constant”, not “a smaller constant for a specific subclass”; the latter
is another question, outside the scope of N-2.
Asset N-3 (the spectrum does not determine the isomorphism type)
Statement. The ρ-spectrum (with multiplicities) and all spectral moments Dr (r ≥ 1)
do not constitute a complete invariant of the isomorphism type of finite groups: there
exist finite group pairs that are mutually nonisomorphic while all spectral values and
conjugacy invariants coincide.
Proof. Take G = Q8 × C2 (order 16) and H = C4 ⋊ C4 (order 16, with generators
a, b satisfying a4 = b4 = 1, bab−1 = a−1). First step, sameness of the spectrum. Both
centers have order 4: Z(Q8 × C2) = ⟨−1⟩ × C2, Z(C4 ⋊ C4) = ⟨a2, b2⟩. Both groups
have center of index 4, so by the reverse chain of Chapter 4, Section 4.3, all noncentral
elements of both groups have ρ constantly 1/2, and central elements have ρ = 1. The
ρ-spectrum is: 4 central elements with value 1, 12 noncentral elements with value 1/2.
24
The two spectra are completely identical (with multiplicities). All spectral moments
Dr = 4 · 1 + 12 · (1/2)r agree for the two groups. The number of conjugacy classes is
k = 10: both groups have center of order 4 and index 4, and noncentral elements with
ρ = 1/2 give centralizer order 8 and conjugacy class size 2, so the 12 noncentral elements
fall into 6 classes, plus 4 central classes, giving 10 classes in total; reading verification:
k(Q8 × C2) = k(Q8)· k(C2) = 5× 2 = 10, and the number of conjugacy classes of C4 ⋊ C4
is also 10 by class-by-class computation; the two groups agree. Hence all spectral values
and conjugacy invariants of the two groups coincide.
Second step, mutual nonisomorphism. Q8 × C2 contains the quaternion subgroup of
order 8, Q8 × 1 ∼= Q8. For the square subgroup of C4 ⋊ C4, G2 = ⟨a2, b2⟩: both a2 and
b2 are central (a2 ∈ Z, b2 ∈ Z), and bab−1 = a−1 gives b2ab−2 = a, so b2 commutes
with a, and G2 ∼= C2 × C2 is a central Klein group. G/G2 ∼= V4 (order 4), and its three
order-2 subgroups lift to three index-2 subgroups of C4 ⋊ C4: ⟨a, b2⟩, ⟨a2, b⟩, ⟨a2, ab⟩.
Checking abelianness one by one: ⟨a, b2⟩ is generated by a and the central element b2,
hence abelian; ⟨a2, b⟩ is generated by the central element a2 and b, hence abelian; ⟨a2, ab⟩
is generated by a2 and ab, and (ab)2 = abab = a · bab−1 · b2 = a · a−1 · b2 = b2, so ab is an
involution commuting with a2, hence abelian. All three index-2 subgroups are abelian.
Every subgroup of order 8 of C4 ⋊ C4 has index 2 and must be one of the above three
index-2 subgroups, all abelian, so C4 ⋊ C4 contains no quaternion subgroup of order 8
(Q8 is nonabelian). Q8 × C2 contains a Q8 subgroup, so the two structures differ, and
the groups are mutually nonisomorphic.
Commentary. The proof of N-3 depends on two points: the sameness of the spectrum
is guaranteed by the equality structure with center of index 4 (any group with ∥G :
Z(G)∥ = 4 shares the same ρ-spectrum, 4 central elements with ρ = 1 and 12 noncentral
elements with ρ = 1/2, this being a direct corollary of the reverse chain of Chapter 4,
Section 4.3); mutual nonisomorphism is distinguished by the abelianness of the index-
2 subgroups—the order-8 subgroups of both groups are index-2 subgroups, all index-2
subgroups of C4 ⋊ C4 are abelian while Q8 × C2 contains the nonabelian Q8 × 1, this
distinction being a human-checkable structural clue, independently corroborated by the
multiplication-table isomorphism test of the machine checks. Note that the sameness of
the spectrum of N-3 is structural among equality groups (forced by center of index 4), not
accidental coincidence; this means that within the class of equality groups the spectral
data cannot distinguish the isomorphism type, and the failure of spectral classification is
most thorough on this class. N-3 closes off the direction “use the spectrum as a complete
classification invariant”; its reverse direction—the existence of a group given spectral
data—is listed as the second open problem of Chapter 9 and is not developed here.
Boundary declarations
First, the finite group boundary. All theorems of this paper (Theorem 1, Theorem
2, Proposition 5.3) and all assets (N-1, N-2, N-3) are restricted to finite groups. The
tools used repeatedly in the proofs—Burnside’s lemma, the orbit–stabilizer theorem, the
index of a proper subgroup being ≥ 2, the character orthogonality relations, the Parseval
identity—all presuppose that G is finite. For infinite groups the centralizer may be a
subgroup of infinite index, the normalization of ρ loses meaning, and the definition of
Dr itself does not apply. This boundary cannot be weakened to infinite discrete groups
without redefining the spectrum.
Second, coverage gaps are borne by the theorem proofs. The machine-check covering
set of Chapter 2 consists of 700 nonabelian group constructions, including all nonabelian
groups of order at most 20 and several structural families, but not the nonabelian groups
25
of orders 24, 27, 30 nor the full census of order 32. This gap does not constitute a proof
gap for Theorem 1: the proof of Theorem 1 holds for all nonabelian finite groups and
does not depend on the covering set; the machine checks bear a witnessing function, not
a deciding function. The zero violations within the covering set and the consistency of
the equality determination are deciding-level readings, and cases outside the covering set
are covered by the theorem proofs, with a clear division of labor.
Third, the limiting behavior of the constant sequence. The spectral constant sequence
(2r + 3)/(4 · 2r) decreases monotonically in r and tends to 1/4 as r → ∞. This limit is
consistent with the pointwise behavior Dr/∥G∥ → ∥Z(G)∥/∥G∥: by Proposition 3.2(iii)
of Chapter 3, Dr → ∥Z(G)∥ (r → ∞), so Dr/∥G∥ → ∥Z(G)∥/∥G∥ ≤ 1/4 (the center of a
nonabelian group has index ≥ 4). The limit 1/4 of the constant sequence is the asymptotic
upper bound of Dr/∥G∥ over the whole class, consistent with the upper bound of the
pointwise limit. But the quantitative form of the limit structure (the rate of approach,
the behavior of equality groups as r → ∞) is not developed in this paper; this is a further
question and is not stated as proved.
Fourth, measure-theoretic versions for infinite compact groups and profinite groups
are not defined for the time being. The definition of Dr in this paper is based on counting
in finite groups, and its extension to infinite compact groups or profinite groups requires
a measure-theoretic framework (Haar measure, normalized orbit counting), which is not
established at this level. This declaration is a scope statement and does not constitute
an assertion that measure-theoretic versions do not exist; the existence and structure of
measure-theoretic versions belong to another level and are not addressed in this paper.
The boundary between the proved and the declared. N-1, N-2, N-3 are proved assets,
their proofs being given completely within this chapter (the direct product formula and
isoclinism determination of N-1, the D4 equality counterexample of N-2, the spectral
sameness and index-2 subgroup distinction of N-3). The four boundary declarations are
scope statements, of which the first and second concern the range of applicability (fi-
nite groups, coverage gaps), the third is a consistency statement (the constant sequence
limit is consistent with the pointwise behavior, not a quantitative theorem), and the
fourth is a statement of an undefined scope. Declarations do not bear a theorem func-
tion and must not be read as proved conclusions; assets do not bear a scope-declaration
function and must not be read as assertions about a larger range. The boundary be-
tween the two kinds of content is consistent within this chapter and aligned with the
deciding/witnessing/demonstration stratification of the machine-check ledger of Chapter
2 and the evidence-level division of the readings summary of Chapter 6.
Risks and limitations. The isoclinism determination of N-1 depends on the consis-
tency of the commutator form, and this verification is item-by-item rather than a general
theorem; if the commutator forms of the isoclinic pair were inconsistent, the isoclinism
would fail and the counterexample of N-1 would be invalid. The counterexample of N-2
is only the single group D4, but the class of equality groups is nonempty (guaranteed
by the building-block classification of 4.4), so the universality of the counterexample is
borne by the existence of equality groups and does not depend on a single instance. The
spectral sameness of N-3 is forced by center of index 4, and the scope of this mechanism
is limited to the class of equality groups; for groups whose center does not have index
4, spectral sameness does not hold automatically, and N-3 does not claim that spectral
classification fails for general groups, only that there exist mutually nonisomorphic group
pairs with the same spectrum. The “consistency” of the third boundary declaration is
a qualitative statement, whose quantitative form (e.g. the relation between the rate of
26
approach and the center index) is unproved and must not be read as proved.
8 Family Attribution of the Spectral-Family Limit
Readings and the Level Closure of the Machine-
Check Items
This chapter closes two circuits. First, the evidence circuit between the machine-check
ledger and the main-text theorems: the level syntax of the ledger items and the on-the-
spot correction procedure are registered in this chapter as four clauses, and the correction
events of Chapter 2 and Appendix C (the MC-3 reading correction, the MC-1 coverage
addition, the Appendix C general-table correction) are placed under this procedure. Sec-
ond, the attribution circuit between the spectral-family readings and the limit points:
after the centralizer spectrum of the Frobenius type is completely classified, its D2 limit
point is read off as 3/2, listed together with the limit point 1 of the PSL(2, q) family as
known fragments of the value-set structure, and attributed to the first open problem of
Chapter 9. The chapter contains no new theorems; 8.1 is a procedural register, 8.2 a
rigorous derivation (centralizer classification and limit computation), 8.3 a placement of
value-set readings, and 8.4 a boundary declaration.
8.1 Level Syntax of Machine-Check Items and the On-the-Spot
Correction Procedure
The evidence circuit between the machine-check ledger and the main text is maintained
by a four-clause syntax, applicable to all items of the ledger and to subsequent extended
items.
Clause one (level marking). Each item explicitly marks its evidence level at registra-
tion: deciding level (group-by-group verification within the covering set, or bitwise reen-
actment of hand-computed inputs), witnessing level (structural family coverage, strat-
ified sampling, table-independent corollaries), demonstration level (mechanism display,
floating-point readings only for display and not as evidence), analytic level (asymptotic
estimates, non-constructive).
Clause two (demonstration level does not bear deciding). Demonstration-level items
do not bear a deciding function: their floating-point readings must not be read as evidence
of a quantitative theorem, of a rate of approach, or of the attainment of an infimum; the
item must state in words the upper limit of its function.
Clause three (on-the-spot correction). When an item’s reading is exposed as erroneous
by an independent verification path, the three-piece on-the-spot correction is executed:
trigger—the error is exposed by a path independent of the original implementation (the
other path of two-path mutual verification, hand reenactment, substitution of a structural
identity), and the self-consistency of the original path is not used as a basis for repair;
path—the corrected value may be registered only after being recomputed consistently by
at least two independent verification paths; registration—the initial reading is retained
for the record, the correction is entered into the item and into the overall verdict, and
the existing citation chain is not erased.
Clause four (corrections do not back-propagate). Corrections of the ledger must not
back-propagate to the theorem level: for anything whose main theorem proof is already
27
closed (Theorem 1, Theorem 2, Proposition 5.3, assets N-1/N-2/N-3), corrections touch
only the item itself, the summary placement, and the appendix registration; if a correction
shakes a link on which a theorem proof depends, it is handled according to the boundary
of the conclusions of Chapter 9, and is not repaired on the spot within the correction
procedure.
The ledger contains three on-the-spot correction events, all registered under the three-
piece procedure. First, the initial reading of MC-3 undercounted outside-kernel cosets:
the trigger was the mismatch between the substitution of the exact identity and the
original reading; the path was the recomputation of the centralizer orders of outside-
kernel coset elements and the rechecking of the Burnside readings; the registration kept
the initial reading for the record and entered the corrected value into the item. Second,
the order-18 construction family of MC-1 omitted one semidirect-product branch: the
trigger was the mismatch between the coverage count and the known group census; the
path was the construction of the omitted branch and isomorphism deduplication; the
registration restored the coverage to completeness. Third, the isomorphism identification
and supplementary listing of the general table of equality building blocks of Appendix
C: the trigger was that in the routine mutual-nonisomorphism check of C.1, all coarse
invariants of two rows (number of involutions, order of the square subgroup, abelianization
structure) were identical; the path was the relation-by-relation verification of the explicit
isomorphism map ((jc)2 = j2c2 = c4 = 1, (jc)i(jc) = j(cic)j = j(c2i)j = i−1, i2 = c2)
and the recomputation of the building-block data of the omitted type (C4 × C2)⋊ C2 (τ,
Fix(τ), (1+τ)A, [w] computed directly item by item); the registration corrected Appendix
C on the spot and kept the initial general table for the record. All three corrections, upon
review, do not touch the deciding-level readings (zero violations of the spectral bound,
zero inconsistencies of the equality characterization, the five-group channel verification,
and the r = 3 section witness), in accordance with clause four.
8.2 Centralizer Spectrum of the Frobenius Type and the Limit
Point
The centralizer spectrum of the Frobenius family Cp ⋊ Cq (q | p − 1, order n = pq) can
be completely classified into three types. Let the kernel be K ∼= Cp and the complement
H ∼= Cq. Identity type: CG(e) = G, ρ = 1, 1 element. Kernel type: k ∈ K \ {e}. By
the defining property of the Frobenius kernel, the centralizer of k is contained in K; K
is abelian, so CG(k) = K, ρ = 1/q, over p − 1 elements. Complement type: g /∈ K.
Here g lies in some conjugate Hx of the complement, and CG(g) = Hx (the centralizer
of a Frobenius complement equals the complement itself; conjugates of the complement
are also abelian Cq), ρ = 1/p, over n − p = p(q − 1) elements. The three types total
1 + (p − 1) + p(q − 1) = pq = n, covering everything. Hence D2 − 1 = (p − 1)/q2 + p(q −
1)/p2 = (p − 1)/q2 + (q − 1)/p. The corrected readings of the four examples are read off
directly from this formula: for (p, q) = (7, 3), 6/9 + 2/7 = 20/21 ≈ 0.952; for (23, 11),
22/121 + 10/23 = 156/253 ≈ 0.617; for (47, 23), 46/529 + 22/47 = 600/1081 ≈ 0.555; for
(167, 83), 166/6889 + 82/167 = 7140/13861 ≈ 0.515. The numerators and denominators
of the exact values of the four examples were recomputed consistently by two independent
paths (formula substitution and direct Burnside summation). The limit behavior is read
off separately by subfamily. For the subfamily q = (p − 1)/2 (to which the four examples
belong): (p − 1)/q2 = 2q/q2 = 2/q → 0, (q − 1)/p = (q − 1)/(2q + 1) → 1/2, so
D2 − 1 → 1/2, i.e. D2 → 3/2. The D2 of this subfamily does not descend toward
28
the infimum 1: its spectrum is concentrated on the three values {1, 1/q, 1/p}, and the
limit contribution of the concentration comes entirely from the complement-type term
(q−1)/p, which has positive limit 1/2. Hence the Frobenius type bears the demonstration
function of the “spectrum-concentration mechanism” and does not bear the function of
approaching the infimum; the approach function is independently borne by the analytic
estimate for the PSL(2, q) family (Chapter 5, Section 5.4), whose spectrum is of dispersive
type (nonidentity ρ = O(q−2)). The contrast of the two types shows that the limit
behavior of D2 is controlled by the concentrated/dispersive structure of the centralizer
spectrum, not by the order of the group alone.
8.3 Family Attribution of the Limit Points and Value-Set Read-
ings
The known fragments of the first open problem (value-set structure) are supplemented, af-
ter the derivation of this chapter, by two limit-point readings. First, lim D2(PSL(2, q)) =
1 (q → ∞, odd prime powers), analytic level, borne by the O(1/q) estimate of Chapter 5,
Section 5.4. Second, lim D2(Cp ⋊ C(p−1)/2) = 3/2 (p = 2q + 1 → ∞), deciding level, read
off directly from the identity of 8.2 and recomputed consistently by two paths. The two
families are both families of groups whose order tends to infinity, yet they give different
D2 limit points, and both limit points are strictly greater than the lower-end infimum 1.
The two readings are each borne within their own convention and are not mixed
with each other in dimension. In the unnormalized convention, the value set has at
least two limit points in (1, +∞): 1 and 3/2, with the integer readings D2 = 7n/16 of
equality groups (n ranging over multiples of 4) scattered in between. In the normalized
convention, the D2/∥G∥ of both families tends to 0 (the numerator bounded while the
denominator tends to infinity), while the normalized readings of the sequence of equality
groups are constantly 7/16 (Theorem 1(i) holds for all equality groups); the true contrast
given by the normalized convention is 0 < 7/16, i.e. the two limit points, though both
produced by families whose order tends to infinity, consistently lie below the equality
constant. One and the same sentence bears only one convention; this division is the
legitimate-form division recorded by asset N-1 of Chapter 7 between the raw spectrum
and the normalized spectrum, and this chapter follows the same division without sliding
within a single sentence.
The significance of this reading is that the middle structure of the value set is con-
trolled by the arithmetic type of the family (the concentrated/dispersive form of the
centralizer spectrum), not by the order or the center index alone; the complete charac-
terization of the value set for fixed r remains open, and the two limit-point readings are
registered as the latest components of the fragment of Chapter 9, Section 9.2.
8.4 Boundary of the Level Closure
The registration and derivation of this chapter do not change any content of the con-
clusions of Chapter 9: the proofs of Theorem 1, Theorem 2, Proposition 5.3, and assets
N-1/N-2/N-3 have zero dependence on the numerical readings of the machine-check items,
and the corrections and limit-point analysis act only on the ledger items, the summary
placement, and the registration of this chapter. The use boundary of demonstration-level
items follows the corrected exact values of Chapter 2: whenever the readings of MC-3 are
cited, the values 20/21, 156/253, 600/1081, 7140/13861 are cited, and the initial readings
29
serve only as evidence retained for the correction procedure. The limit-point analysis of
this chapter (8.2, 8.3) is rigorous derivation and reading placement, not constituting a
new theorem; its function is to separate, at the family level, the two kinds of readings
“approach to the infimum” and “spectrum-concentration demonstration”, so as to pre-
vent demonstration-level samples from overstepping into an analytic-level function. This
attribution principle is the same syntax as the evidence-level division of Chapter 6 and
the proved/declared boundary of Chapter 7, executed at different levels.
9 Conclusions and Open Problems
This chapter closes the paper: 9.1 places the two structural theorems, the standard
building-block classification, the machine-check witnesses, and the three negative assets,
marking the evidence level of each conclusion item by item; 9.2 registers three open
problems, each with a restart condition and a statement of the currently unresolved
state; the final paragraph states the scope boundary of long-term directions. The chapter
introduces no new theorem or numerical claim; its function is to reorganize the conclusions
of the preceding seven chapters into the three layers “proved—witnessed—open”, and to
delimit the parts this paper does not undertake.
9.1 Conclusions
First, the spectral Gustafson theorem (Theorem 1 of Chapter 4). For every nonabelian
finite group G and every integer r ≥ 1, Dr(G) ≤ (2r + 3)∥G∥/(4 · 2r); equality holds if
and only if ∥G : Z(G)∥ = 4; the equality groups are completely parametrized by standard
building blocks (A, τ, [w]), the building blocks being in bijection with isomorphism classes
of “an equality group together with an index-2 abelian subgroup”, and every equality
group has exactly three such subgroups. The evidence level of this conclusion must be
marked in three parts: the upper bound and equality characterization for r ≥ 2 are
rigorously proved by the estimate chains of 4.2 and 4.3, not depending on any machine-
check reading; the case r = 1 is Gustafson’s theorem itself, cited and not reproved, its
equality characterization coinciding with Theorem 1(ii) at r = 1 while the two argument
paths are independent; the building-block classification (4.4) is a rigorous proof, its count
“exactly three index-2 abelian subgroups” being borne by the two-step argument (the
contradiction argument that an abelian subgroup of index 2 must contain the center,
and the bijection with the three order-2 subgroups of G/Z(G) ∼= V4), not by machine-
check induction. The function of machine check MC-1 is witnessing: zero violations for
r = 1, . . . , 6 over 700 constructions, zero inconsistencies between equality and center
index 4, exactly 6 equality classes among the 9 classes of order 16, and zero failures
in the presentation verification of 45 equality groups. These readings are a mixture of
the deciding level (within the covering set) and the witnessing level (stratified sampling
of order-32 building blocks); they do not constitute a proof of the theorem, nor are
they replaced by the proof of the theorem—the two are independent paths, and their
consistency itself is the result of two-path mutual verification.
Second, the η channel decomposition theorem (Theorem 2 of Chapter 5) and the
higher-order expansion (Proposition 5.3). Writing cη = ∑︁ χ⟨χ ⊗ ¯χ, η⟩, the cη are nonneg-
ative integers, c1 = k(G), ∥H1(F2, G)∥ = ∑︁ η c2 η, D2 = k(G)2/∥G∥ + (1/∥G∥) ∑︁ η̸=1 c2 η,
30
and the new lower bound D2 ≥ (k(G)2 + t)/∥G∥ (t the number of nonprincipal par-
ticipating channels), with equality if and only if each participating nonprincipal chan-
nel has multiplicity 1. The same Parseval mechanism iterated to the whole spectral
family gives the higher channel identity ∥H1(Fr, G)∥ = ∑︁ η cη · c(r) η (r ≥ 2), which
for r = 2 degenerates to the sum-of-squares form; its direct corollary is the degree-
weighted identity ∑︁ η η(1) · cη = ∥G∥, and splitting off the principal channel gives∑︁
η̸=1 η(1) · cη = ∥G∥ − k(G). The evidence level of this conclusion: the four items
of Theorem 2 and Proposition 5.3 are all rigorously proved (column orthogonality, the
two expansions, Parseval, Cauchy–Schwarz), not depending on the concrete numerical
values of the character tables; the five-group readings (the cη vectors and the four sub-
assertions for S3, A4, Q8, D4, A5) are deciding-level verifications, whose function is to
exclude mismatches of symbolic conventions at the implementation level, not constituting
a proof of the identities; the r = 3 five-group verification of MC-5 is at the witnessing
level, covering the r = 3 section, not covering general r. One condition must be truthfully
marked here: the statement of Theorem 2(iii) that “the principal channel is the Cauchy–
Schwarz lower bound” depends on the universal validity of c1 = k(G), and the derivation
of this identity has been confirmed step by step (⟨χ ⊗ ¯χ, 1⟩ = ⟨χ, χ⟩ = 1 for all χ, hence
c1 = ∑︁ χ 1 = k(G)), nonabelian groups included; if it were misjudged that “only linear χ
contribute the trivial component”, one would obtain the erroneous conclusion c1 < k(G).
This point has been reenacted step by step in 5.2, and is restated here to mark it as the
load-bearing link of the conclusion.
Third, the coverage and gaps of the machine-check witnesses. The three groups of
machine checks close over about seven hundred nonabelian group constructions: the
spectral bound census of MC-1 (700 constructions), the η channel verification of MC-4
(five character tables plus table-independent corollaries over 700 constructions), and the
mechanism demonstration of MC-3 (five groups and four Frobenius examples). MC-5,
as the r = 3 extension of MC-4, verifies the higher channel identity bitwise on the five
groups. The on-the-spot corrections of the ledger (the MC-3 reading, the MC-1 coverage
addition) are registered under the procedure of Chapter 8, Section 8.1, and the corrections
do not touch the deciding-level readings. The coverage gaps—the nonabelian groups of
orders 24, 27, 30 and the full census of order 32 not in the coverage—are borne by the
theorem proofs, with the machine checks bearing a witnessing function; this division
of labor is consistent in 9.1 and in boundary declaration two of Chapter 7, and is not
changed by the placement of the conclusion chapter. All key values are exact rational or
algebraic numbers, with floating point appearing only in the display readings of MC-3
and not used as evidence.
Fourth, the three negative assets (Chapter 7). N-1: the raw spectrum Dr is not an
isoclinism invariant; D4 and D4 × C2 are isoclinic while D2 = 7/2 versus 7, and the
legitimate forms are the normalized Dr/∥G∥ or a fixed-order section. N-2: the spectral
constant (2r + 3)/(4 · 2r) cannot be improved, and D4 attaining equality refutes any
smaller class-wide constant. N-3: the spectrum does not determine the isomorphism
type; Q8 × C2 and C4 ⋊ C4 have identical all spectral values and conjugacy invariants
while being mutually nonisomorphic, the distinguishing clue being the abelianness of the
index-2 subgroups (all three index-2 subgroups of C4 ⋊ C4 are abelian, so it contains no
quaternion subgroup of order 8; Q8 × C2 contains a Q8 factor). The three assets are all
proved conclusions, their proofs being given completely within Chapter 7; their function
is to close off the three overstrong statements “the raw spectrum is isoclinism invariant”,
“the constant can be improved”, and “the spectrum is a complete classification invariant”,
31
and they do not bear assertions about a larger range.
Fifth, the family attribution of the spectral-family limit readings (Chapter 8). The
centralizer spectrum of the Frobenius type Cp ⋊ Cq is completely classified (three types:
ρ ∈ {1, 1/q, 1/p}), with D2 − 1 = (p − 1)/q2 + (q − 1)/p; the limit point of D2 for the
subfamily q = (p − 1)/2 is 3/2, listed together with the limit point 1 of the PSL(2, q)
family as known fragments of the value-set structure (one at the deciding level and one
at the analytic level). This attribution separates, at the family level, the two kinds
of readings “spectrum-concentration demonstration” and “approach to the infimum”,
preventing demonstration-level samples from overstepping into an analytic-level function.
Boundary of the conclusions. The above five items are all conclusions within the scope
of finite groups; the measure-theoretic versions for infinite compact groups and profinite
groups are not defined in this framework for the time being (boundary declaration four of
Chapter 7). The proofs of Theorems 1 and 2 do not depend on the machine checks, and
the machine checks do not replace the proofs; the counterexamples of the three assets are
concrete group pairs, and their universality is borne by structural arguments rather than
by instance enumeration. Whatever this paper does not prove is not within the scope of
the placement of 9.1.
9.2 Open Problems
First (value-set structure). The spectral constant sequence (2r + 3)/(4 · 2r) decreases
monotonically in r and tends to 1/4, and is the maximum point sequence of Dr/∥G∥ over
nonabelian groups (guaranteed by the non-improvability of N-2). The open problem is:
for fixed r, what is the value set of Dr/∥G∥ over nonabelian groups? What is its limit-
point structure? The currently known fragments are: the lower-bound direction is borne
by the infimum 1 of D2 and the approach estimate of the PSL(2, q) family (Chapter 5,
Section 5.4); the upper end is borne by the sharp bound of Theorem 1 and the equality
groups; two further limit-point readings are registered—lim D2(PSL(2, q)) = 1 (analytic
level) and lim D2(Cp ⋊ C(p−1)/2) = 3/2 (deciding level, Chapter 8, Sections 8.2, 8.3),
families whose orders tend to infinity yet whose limit points differ; the middle structure
between the two ends is not characterized. The machine-check covering set (700 construc-
tions) does not constitute an evidential basis for a value-set determination; its readings
only describe the distribution of values within the covering set and are not extrapolated
to the class-wide value set. Restart condition: complete the value-set determination for
at least one fixed r, or complete the classification of limit points. The difficulty of this
problem is that the value set is neither discrete (the PSL(2, q) family gives continuous
approach) nor the whole interval (the upper end has a sharp bound), and its middle
structure may depend on the arithmetic type of the group (the concentrated/dispersive
form of the centralizer spectrum), not on the order or the center index alone.
Second (realization of spectra). Given the ρ-spectrum (with multiplicities) or the
sequence of spectral moments (Dr), characterize the necessary and sufficient conditions
for it to come from a finite group. N-3 shows that spectral data do not contain the
isomorphism type, so the necessary and sufficient conditions for realization cannot be
“uniquely determines the group” but must be “there exists at least one finite group”. The
currently known constraints are: the values of the ρ-spectrum lie in (0, 1], the multiplicity
of the value 1 equals ∥Z(G)∥, every value is of the form ∥CG(g)∥/∥G∥ (i.e. a rational
number whose denominator divides ∥G∥), and the sequence of spectral moments Dr is
completely monotone in r (generalizing the monotone decrease of Proposition 3.2(ii)).
32
The necessity of these constraints is clear; sufficiency is unknown. Restart condition:
give a family of unrealizable spectral data and prove its unrealizability. The difficulty
of this problem is that the complete monotonicity of the sequence of spectral moments
is the classical condition of the moment problem, but the spectra of finite groups are
also subject to the extra constraints of the character orthogonality relations and of group
structure, whose complete characterization has not been established.
Third (extremal structure of the η channels). The equality groups of Theorem 2(iv)
(all nonprincipal participating channels of multiplicity 1) are not characterized; the rela-
tion between the participation number t and the fixed-point structure of the tensor action
χ ↦→ χ¯η on Irr(G) has not been established. The currently known fragments are: S3, Q8,
D4 make the new bound take equality (t = 2, 3, 3), while A4, A5 leave genus (t = 3, 4, but
channels with cη multiplicity ≥ 2 exist); the degree-weighted identity gives a constraint
on the sum of the degrees of the participating channels (∑︁ η̸=1 η(1)cη = ∥G∥− k(G)), but
this constraint in general is not sufficient to determine the cη vector uniquely. Restart
condition: complete the building-block description of the equality groups, or establish a
structural formula for t. This problem intersects with the first open problem: the D2
values of equality groups are locked by Theorem 1 as 7∥G∥/16, so the sum of squares
of cη of equality groups is uniquely determined (k(G)2 + ∑︁ η̸=1 c2 η = 7∥G∥2/16), but the
determination of the sum of squares does not give a characterization of the cη vector
itself; the latter requires further structural information of the tensor decomposition.
Long-term direction. The measure-theoretic version of the defect spectrum for com-
pact groups and profinite groups is not defined in this framework for the time being.
The extension to infinite compact groups requires normalized orbit counting under Haar
measure, and the extension to profinite groups requires the compatibility of inverse limits
with normalized counting; the definitions of the two are not directly compatible with the
finite-group counting of this framework, and their establishment belongs to another level.
This paper does not claim that this direction does not exist or is not feasible, only that
it is outside the scope of this paper.
Risks and limitations. First, the “currently known fragments” of the three open
problems of 9.2 are partial results within the scope of this paper and do not constitute
an assessment of the difficulty of the problems; the three problems have no inclusion
relation, and the solution of each does not automatically advance the other two. Second,
the restart condition of the second open problem, “give a family of unrealizable spectral
data”, is a minimum threshold, not a sufficient condition; even if given, it would only be
a partial answer, and a complete characterization still requires the positive establishment
of necessary and sufficient conditions. Third, the third open problem is directly related
to the equality characterization of Theorem 2(iv), but the locking of the D2 values of
equality groups (7∥G∥/16) gives only a sum-of-squares constraint, not the structure of
the cη vector; here one must avoid misreading “the sum of squares is determined” as “the
channel structure is determined”. Fourth, the statement of the long-term direction is a
scope statement and does not bear a feasibility assertion; if the measure-theoretic version
is established, its connection with the finite-group conclusions (e.g. the convergence of
Dr under inverse limits) is an independent subsequent problem, not developed in this
chapter.
33
Remark
The translation of this article was done by DeepSeek, and the mathematical modeling
and the literature review of this article were assisted by DeepSeek.
References
[1] Burnside, W. Theory of Groups of Finite Order. 2nd ed. Cambridge: Cambridge
University Press, 1911.
[2] Erd˝os, P., and P. Tur´an. “On Some Problems of a Statistical Group-Theory. IV.”
Acta Mathematica Academiae Scientiarum Hungaricae 19 (1968): 413–435.
[3] Gallagher, P. X. “The Number of Conjugacy Classes in a Finite Group.” Mathema-
tische Zeitschrift 118 (1970): 175–179.
[4] Guralnick, R. M., and G. R. Robinson. “On the Commuting Probability in Finite
Groups.” Journal of Algebra 300, no. 2 (2006): 509–528. https://doi.org/10.
1016/j.jalgebra.2005.09.044.
[5] Gustafson, W. H. “What Is the Probability That Two Group Elements Commute?”
American Mathematical Monthly 80, no. 9 (1973): 1031–1034. https://doi.org/
10.2307/2318778.
[6] Hall, P. “The Classification of Prime-Power Groups.” Journal f¨ur die reine und
angewandte Mathematik 182 (1940): 130–141.
[7] Isaacs, I. M. Character Theory of Finite Groups. Corrected reprint. Providence, RI:
American Mathematical Society, 2006.
[8] Kaur, J., S. K. Prajapati, and A. Prasad. “Simultaneous Conjugacy Classes as Com-
binatorial Invariants of Finite Groups.” arXiv:1905.07957, 2019. https://arxiv.
org/abs/1905.07957.
[9] Lescot, P. “Isoclinism Classes and Commutativity Degrees of Finite Groups.” Jour-
nal of Algebra 177, no. 3 (1995): 847–869. https://doi.org/10.1006/jabr.1995.
1331.
[10] Pyber, L. “Finite Groups Have Many Conjugacy Classes.” Journal of the London
Mathematical Society (2) 46, no. 2 (1992): 239–249.
[11] Rusin, D. J. “What Is the Probability That Two Elements of a Finite Group Com-
mute?” Pacific Journal of Mathematics 82, no. 1 (1979): 237–247.
[12] Kaur, D., S. K. Prajapati, and A. Prasad. “Simultaneous Conjugacy Classes of
Finite p-Groups of Rank ≤ 5.” arXiv:2103.05234, 2021. https://arxiv.org/abs/
2103.05234.
34
[13] Burness, T. C., and R. M. Guralnick. “Fixed Point Ratios for Finite Primitive Groups
and Applications.” Advances in Mathematics 411, pt. A (2022): 108778. https:
//doi.org/10.1016/j.aim.2022.108778.
[14] Guralnick, R. M., and G. R. Robinson. “Addendum to ‘On the Commuting Proba-
bility in Finite Groups’.” Journal of Algebra 319, no. 4 (2008): 1822.
[15] Zhou, C., and Z. Zhou. “Defect Local–Global A: Gluing Obstructions and Weighted
Dictionaries in the Local–Global Passage.” Zenodo, 2026. https://doi.org/10.
5281/zenodo.24111065.
[16] Zhou, C., and Z. Zhou. “Local–Global Defects B, Tamagawa Numbers, and Norm-
One Tori: Local–Global Identities for Norm-One Tori of Rank One.” Zenodo, 2026.
https://doi.org/10.5281/zenodo.24123665.
[17] Zhou, C., and Z. Zhou. “Local–Global Defects C: Fine Theory of the Defect
Factor—Spectral Characterization, Central Limit, and Unboundedness.” Zenodo,
2026. https://doi.org/10.5281/zenodo.24128285.
[18] Zhou, C., and Z. Zhou. “Local–Global Defects D: Automorphisms and Realization
Defects—A Complete Archive of Three Saturated Fusion Systems.” Zenodo, 2026.
https://doi.org/10.5281/zenodo.24130403.
Appendix A: Character Tables of Five Groups and cη
Data
This appendix registers all hand-computed inputs of machine-check ledger item MC-4 of
Chapter 2: five character tables (S3, A4, Q8, D4, A5), the cη vectors of each table, and
the sum-of-squares readings. A reproducer enters this table according to the procedure
of Appendix B and compares it bitwise with the expected values of the machine-check
ledger; this appendix also bears a human-checkable baseline function—the four assertions
of Theorem 2 (nonnegative integrality of cη, channel identity, genus decomposition, new
lower bound) can all be reenacted by hand from the data of this table and the column
orthogonality relations alone. Notation: ω = e2πi/3 = (−1 + √ 3i)/2, φ = (1 + √ 5)/2,
¯φ = (1 −
√
5)/2. In each table the conjugacy classes are marked by a representative and
the class length, with the centralizer order in the last row.
35
A1 S3 (order 6, k = 3)
Class e (12) (123)
Class length 1 3 2
χ1 1 1 1
χ2 1 −1 1
χ3 2 0 −1
Centralizer order 6 2 3
The cη vector (ordered χ1, χ2, χ3): (3, 1, 1). ∑︁ c2 η = 11 = ∥H1(F2, S3)∥, D2 = 11/6.
The number of nonprincipal participating channels is t = 2, and the new lower bound
(k2 + t)/n = (9 + 2)/6 = 11/6 takes equality.
Unified reading of the five groups. The column orthogonality, row orthogonality, and
nonnegative integrality of cη of the five tables hold bitwise; the three equality examples
(S3, Q8, D4) satisfy the extreme case of the degree-weighted identity ∑︁ η̸=1 η(1)cη = n −
k(G) (remark of Chapter 5, Section 5.3): the participating channels all have multiplicity
1, and the sum of the degrees of the participating channels is exactly n − k(G) (S3:
1 + 2 = 3 = 6 − 3; Q8, D4: 1 + 1 + 1 = 3 = 8 − 5); the two genus examples (A4, A5) show
how channels with cη multiplicity ≥ 2 leave genus. The A5 table contains the golden ratio
φ, and the equality c2 = c3 in cη = (5, 3, 3, 3, 5) comes from the outer automorphism: the
outer automorphism interchanges the two 5-cycle classes, thereby interchanging χ2 and
χ3; c1 = c5 = 5 and c4 = 3 are read directly from the table (χ4, χ5 are each fixed by the
outer automorphism).
A2 A4 (order 12, k = 4)
Class e (12)(34) (123) (123)2 class
Class length 1 3 4 4
χ1 1 1 1 1
χ2 1 1 ω ω2
χ3 1 1 ω2 ω
χ4 3 −1 0 0
Centralizer order 12 4 3 3
The cη vector (ordered χ1, χ2, χ3, χ4): (4, 1, 1, 2). ∑︁ c2 η = 22, D2 = 22/12 = 11/6. t = 3,
new lower bound (16 + 3)/12 = 19/12 < 11/6, genus 1/4; the new bound is a strict
inequality here.
36
A3 Q8 (order 8, k = 5)
Class {1} {−1} {±i} {±j} {±k}
Class length 1 1 2 2 2
χ1 1 1 1 1 1
χ2 1 1 1 −1 −1
χ3 1 1 −1 1 −1
χ4 1 1 −1 −1 1
χ5 2 −2 0 0 0
Centralizer order 8 8 4 4 4
The cη vector (ordered χ1 . . . χ5): (5, 1, 1, 1, 0). ∑︁ c2 η = 28, D2 = 28/8 = 7/2. t = 3, new
lower bound (25 + 3)/8 = 7/2, equality.
A4 D4 (order 8, k = 5)
Class {e} {r2} {r, r3} {s, r2s} {rs, r3s}
Class length 1 1 2 2 2
χ1 1 1 1 1 1
χ2 1 1 1 −1 −1
χ3 1 1 −1 1 −1
χ4 1 1 −1 −1 1
χ5 2 −2 0 0 0
Centralizer order 8 8 4 4 4
The cη vector (ordered χ1 . . . χ5): (5, 1, 1, 1, 0). ∑︁ c2 η = 28, D2 = 7/2. t = 3, new lower
bound 7/2, equality.
A5 A5 (order 60, k = 5)
Class e (12)(34) (123) (12345) (12345)2
class
Class length 1 15 20 12 12
χ1 1 1 1 1 1
χ2 3 −1 0 φ ¯φ
χ3 3 −1 0 ¯φ φ
χ4 4 0 1 −1 −1
χ5 5 1 −1 0 0
Centralizer order 60 4 3 5 5
The cη vector (ordered χ1 . . . χ5): (5, 3, 3, 3, 5). ∑︁ c2 η = 25 + 9 · 3 + 25 = 77, D2 = 77/60.
t = 4, new lower bound (25 + 4)/60 = 29/60 < 77/60, genus 4/5. The symmetric
structure of the A5 table is borne by the unified reading paragraph above: the pairing
37
of χ2 and χ3 comes from the outer automorphism interchanging the two 5-cycle classes,
while χ4, χ5 are each fixed by the outer automorphism, so c4 = 3 and c5 = 5 have no
pairing relation; this is consistent with the unified reading after A1.
Appendix B: Reproducible Implementation Descrip-
tion
All machine-check scripts are implemented in single-file form, with functions in one-to-one
correspondence with the notation of the main text. Environment constraints: Python
3.12 and sympy; exact rational and algebraic numbers by default, floating point appearing
only in the display readings of MC-3. Sources of randomness: none (all deterministic exact
arithmetic).
Multiplication table routine. Abelian groups are implemented as coordinate additive
groups: elements are integer vectors, multiplication is coordinate-wise modular addition,
and the group order is the product of the coordinate moduli. Semidirect products and
twisted products are implemented as element pairs (a, i) (i = 0, . . . , d − 1) with multipli-
cation (a, i)(b, j) = (a · τ i(b) · w⌊(i+j)/d⌋, i + j mod d), where τ is an automorphism of the
abelian base group A with τ d = id and w ∈ Fix(τ) is the twist element; associativity is
guaranteed by τ d = id and the fixedness of w, and is rechecked by the group-axiom self-
check before being admitted. This routine corresponds to the covering-set construction
of the machine-check ledger of Chapter 2.
Conjugacy class and centralizer routine. For each element g, enumerate all x and
compute xgx−1, collecting the orbit as the conjugacy class; the centralizer is obtained
by counting the x satisfying xg = gx. The spectrum computation outputs Dr =∑︁
g(∥CG(g)∥/∥G∥)r with exact rational numbers, for r = 1, . . . , 6 successively, corre-
sponding to the spectral formulas of Propositions 3.1 and 3.2.
Multiplication-table isomorphism test. Color the elements by element order and con-
jugacy class size, search by backtracking for a coloring-preserving bijection, and test
multiplication-table compatibility; the compatibility constraint must be checked pairwise
at fixed label positions, and must not be checked at arbitrary label positions (the latter
would misjudge the automorphism of the same object as an isomorphism failure). This
routine corresponds to the isomorphism deduplication of the covering set, the mutual
nonisomorphism determination of asset N-3, and the reconstructed-group isomorphism
assertion of the presentation verification.
Presentation routine. For an equality group, compute the square subgroup, enumer-
ate the subspaces of the quotient group and lift index-2 subgroups, extract τ, Fix(τ), and
the twist-element coset [w], and check the six assertions item by item: involutivity, fixed
subgroup equal to the center, fixed subgroup of index 2, placement of the twist element,
exhaustion of the twist-element coset by variants of h, and isomorphism of the recon-
structed group. This routine corresponds to the building-block classification of Theorem
1(iii) and the presentation count of Appendix C.
Character table verification routine. S3, A4, Q8, D4 are entered as rational tables,
and A5 as an algebraic number table containing
√
5; inner products are computed with
exact arithmetic and complex conjugation, cη = ∑︁ χ⟨χ ⊗ ¯χ, η⟩ is computed item by item,
and the modulus-squared operation is separately rechecked (the squared modulus of a
38
complex character is |z|2 = z · z, and must not be written as a square). This routine
corresponds to the cη computation of Theorem 2 and the readings of Appendix A.
Group axiom self-check. Before each construction is admitted, the four items unit
element, closure, existence of inverses, and associativity are verified; those failing do not
enter the covering set. In the construction routine, the binding of loop variables must be
evaluated immediately within the closure, to avoid the automorphism failures caused by
late binding.
Reproduction procedure. Read the item number; run the corresponding function and
record the exact output; compare bitwise with the expected values of the machine-check
ledger of Chapter 2; record the pass/fail status. Discipline clauses: do not change the ex-
pected values to accommodate the output; if the output does not match the expectation,
take down the whole item and recheck it, without applying local patches; every construc-
tion must pass the group-axiom self-check before being admitted; in the character table
verification, wherever complex values are involved, the modulus-squared and conjugation
operations must be rechecked by an independent path; wherever an “bijection/one-to-one
correspondence” type of statement is made, the presentation count and the two-direction
maps must be verified. The computation path of MC-5 is the combined iteration of the
centralizer routine and the inner product routine: first compute the (r − 1)-th power
of f(g) = ∥CG(g)∥, then take the inner product with each η to obtain c(r) η , and finally
multiply and add item by item with cη, with no additional routine needed.
Appendix C: Table of Equality Building Blocks (Order
≤ 16)
C1 Determination Convention and General Table
Equality groups are completely located by the three-layer characterization of Theorem 1:
Dr takes equality ⇐⇒ ∥G : Z(G)∥ = 4 ⇐⇒ G is isomorphic to the construction of
some standard building block (A, τ, [w]). The existence of equality groups of order ≤ 20
is screened order by order according to ∥G : Z(G)∥ = 4: order 8 has exactly two groups
(D4, Q8); for order 12, equality would require ∥Z∥ = 3 and G/Z a group of order 4—if
G/Z were abelian, then G would be nilpotent (commutator subgroup ≤ Z, class ≤ 2)
and hence the direct product of its Sylow subgroups; for order 12 the Sylow-2 subgroup is
a group of order 4 and the Sylow-3 subgroup is C3, both abelian, so G would be abelian,
a contradiction; moreover the three nonabelian groups of order 12, D6, A4, Q12, have
centers of order 2, 1, 2 respectively, directly excluding them; order 16 has exactly six
groups (table below); order 18 is excluded because ∥Z∥ = 9/2 is not an integer; for order
20, equality would require ∥Z∥ = 5 and G/Z ∼= V4, in which case G ∼= C5 ⋊ V4 and the
action would have to be trivial (the image of V4 in Aut(C5) ∼= C4 must be contained
in its unique order-2 subgroup, whose kernel would give a center larger than ∥Z∥ = 5,
a contradiction) or G would be abelian, excluded—and the three nonabelian groups of
order 20 (Dih20, Q20, C5 ⋊ C4) have centers of order 2, 2, 1, directly excluding them.
The general table is as follows, with A the index-2 abelian subgroup, τ the involution,
and [w] ∈ Fix(τ)/(1 + τ)A the twist class; the groups in the same table are mutually
nonisomorphic (distinguishing clues in C3).
39
Order Group A τ Fix(τ) (1 + τ)A [w]
8 D4 = ⟨r, s : r4 = s2 = 1, srs = r−1⟩ C4 = ⟨r⟩ r ↦→ r−1 ⟨r2⟩ {1} [1]
8 Q8 = ⟨a, b : a4 = 1, b2 = a2, bab−1 = a−1⟩ C4 = ⟨a⟩ a ↦→ a−1 ⟨a2⟩ {1} [a2]
16 D4 × C2 C4 × C2 (r, c) ↦→ (r−1, c) ⟨r2⟩ × C2 {1} [1]
16 Q8 × C2 C4 × C2 same as above ⟨r2⟩ × C2 {1} [r2]
16 C4 ⋊ C4 = ⟨a, b : a4 = b4 = 1, bab−1 = a−1⟩ ⟨a, b2⟩ ∼= C4 × C2 a ↦→ a−1, b2 ↦→ b2 ⟨a2, b2⟩ {1} [b2]
16
C4 ◦ D4 (central product, fusion of the
involution central elements of C4 and
D4)
C4 × C2 (a, u) ↦→ (a, a2u) ⟨a⟩ ⟨a2⟩ [1]
16 M16 (modular group) = ⟨a, b : a8 = b2 = 1, bab−1 = a5⟩ C8 = ⟨a⟩ a ↦→ a5 ⟨a2⟩ ⟨a2⟩ [1]
16 (C4 × C2) ⋊ C2 = ⟨a, b, c : a4 = b2 = c2 = 1, [a, b] = [b, c] = 1, cac = a3b⟩ ⟨a, b⟩ ∼= C4 × C2 a ↦→ a3b, b ↦→ b ⟨a2, b⟩ {1, b} [1]
Table note 1: the centers of the six groups are ⟨r2⟩ × C2, ⟨a2⟩ × C2, ⟨a2, b2⟩, ⟨a⟩,
⟨a2⟩, ⟨a2, b⟩ respectively, all of order 4, and D2 is 7 for all, consistent with the equality
characterization of Theorem 1; among them, the center of C4 ◦ D4, ⟨a⟩ ∼= C4, differs from
its square subgroup G2 = ⟨a2⟩, while the center of (C4×C2)⋊C2, ⟨a2, b⟩ ∼= C2 2, is noncyclic;
distinguishing clues in C3. Table note 2: in the M16 row, (1+τ)A = Fix(τ) = ⟨a2⟩, so [w]
has only one class, and the twist element is uniquely determined up to coset as the trivial
class; this is consistent with the presentation b2 = 1 (b2 = 1 ∈ (1+τ)A). Table note 3: the
Pauli group Q8◦C4 and C4◦D4 are two presentations of the same group: taking the Pauli
presentation ⟨c, i, j | c4 = 1, [c, i] = [c, j] = 1, i2 = j2 = c2, jij−1 = i−1⟩, the map a ↦→ c,
r ↦→ i, s ↦→ jc satisfies (jc)2 = j2c2 = c4 = 1, (jc)i(jc) = j(cic)j = j(c2i)j = i−1, i2 = c2,
preserves all defining relations of C4 ◦ D4, and its image contains c, i, j = (jc)c−1 and
generates the whole group, so it is an isomorphism. This table registers one row under
the C4 ◦ D4 presentation; this identification is an on-the-spot correction of the routine
mutual-nonisomorphism check of C1, registered in the correction register of Chapter 2
and in Chapter 8, Section 8.1.
C2 Presentation Count and the Distinguishing Function of [w]
Every equality group has exactly three index-2 abelian subgroups (the reading of Theorem
1(iii), argued at the end of Chapter 4, Section 4.4), hence exactly three presentations; the
three presentations are pairwise distinct (the distinguishing quantity being the building-
block triple (A, τ, [w]) as a whole), while the value of [w] may coincide among the three
presentations, as in the readings of each item.
D4: ⟨r⟩ ([w] = [1]); ⟨r2, s⟩ ∼= C2 2 (τ fixes r2 and interchanges s and r2s, (1 + τ)A =
{1, r2}, [w] = [1]); ⟨r2, rs⟩ ∼= C2 2 (same, [w] = [1]).
Q8: ⟨i⟩, ⟨j⟩, ⟨k⟩, the three presentations all isomorphic to (C4, inversion, [a2]).
D4×C2: (C4×C2, τ inversion, [1]); (C3 2, τ fixes r2 and c and interchanges s and r2s, [1]);
(C3 2, same acting on rs, [1]). The three presentations are obtained by multiplying each of
the three presentations of D4 by C2.
Q8 × C2: ⟨i, c⟩, ⟨j, c⟩, ⟨k, c⟩, with [w] = [a2] constant ((1 + τ)A = {1}).
C4⋊C4: (⟨a, b2⟩, (1+τ)A = {1}, h = b, h2 = b2, [w] = [b2]); (⟨a2, ab⟩, τ fixes a2, b2 and ab ↦→
a2 · (ab), (1 + τ)A = {1, a2b2}, h = b, h2 = b2, [w] = [a2]); (⟨a2, a3b⟩, τ fixes a2 and a3b ↦→
ab, (1 + τ)A = {1, b2}, h = a with h2 = a2, h = ab with h2 = b2, [w] = [a2] (=
[a2b2], the same coset class)).
40
C4 ◦ D4: write u = a−1r (u2 = 1). (⟨a, r⟩ ∼= C4 × C2 (r2 = a2), τ fixes a, r ↦→ a2r, (1 +
τ)A = ⟨a2⟩, h = s, h2 = 1, [w] = [1]); (⟨a, rs⟩, τ fixes a, rs ↦→ a2(rs), (1 + τ)A = ⟨a2⟩, h =
r, h2 = r2 = a2, [w] = [1]); (⟨a, s⟩, τ fixes a, s ↦→ a2s, (1 + τ)A = ⟨a2⟩, h = r, [w] = [1]).
The three presentations are isomorphic to the same building-block type, with τ and [w]
mutually transformed by base-group automorphisms.
M16: (⟨a⟩ = C8, a ↦→ a5, (1 + τ)A = ⟨a2⟩, h = b, h2 = 1, [w] = [1]); (⟨a2, b⟩ ∼=
C4 × C2, τ fixes a2, b ↦→ a4b, (1 + τ)A = ⟨a4⟩, h = a, h2 = a2, [w] = [a2]); (⟨a2, ab⟩ ∼=
C4 × C2, τ fixes a2, ab ↦→ a5b, (1 + τ)A = ⟨a2⟩, h = b, h2 = 1, [w] = [1]).
(C4 ×C2)⋊C2: write G = ⟨a, b, c : a4 = b2 = c2 = 1, [a, b] = [b, c] = 1, cac = a3b⟩, with
center Z(G) = ⟨a2, b⟩ ∼= C2 2. (⟨a, b⟩ ∼= C4 × C2, τ : a ↦→ a3b, b ↦→ b, (1 + τ)A = {1, b}, h =
c, h2 = 1, [w] = [1]); (⟨a2, b, c⟩ ∼= C3 2, τ : c ↦→ a2bc, b ↦→ b, (1 + τ)A = {1, a2b}, h = a, h2 =
a2, [w] = [a2]); (⟨a2, b, ac⟩ ∼= C4 × C2, (ac)2 = b, τ : ac ↦→ a3bc, (1 + τ)A = {1, a2}, h =
c, h2 = 1, [w] = [1]).
Pauli (Q8 ◦ C4): ⟨i, X⟩, ⟨i, Y ⟩, ⟨i, Z⟩, with (1 + τ)A = {±1} and [w] = [1] constant
(the three presentations are cyclically permuted by the outer automorphism).
C3 Human-Checkable Clues for Mutual Nonisomorphism
The six groups are distinguished by element-order distribution, center, and abelianization
structure (independently corroborated by the multiplication-table isomorphism test of the
machine checks): D4×C2 has exactly 11 involutions and 4 elements of order 4; Q8×C2 has
exactly 3 involutions; C4 ⋊C4 likewise has 3 involutions but contains 12 elements of order
4, and the image of the square map is ⟨a2, b2⟩ ∼= C2 2, different from the direct product
structure (the square image of Q8 × C2 is the unique central involution {(1, 1), (−1, 1)});
M16 contains an element of order 8 (the only equality group containing an element of order
8). C4 ◦ D4 and (C4 × C2)⋊ C2 both contain 7 involutions and 8 elements of order 4, and
their distinction lies in the square map and the center structure: the square subgroup
of C4 ◦ D4, G2 = ⟨a2⟩ ∼= C2 (the center ⟨a⟩ ∼= C4 is cyclic, different from the square
subgroup), with quotient G/G2 ∼= C3 2 (order 8); the square subgroup of (C4 × C2) ⋊ C2,
G2 = ⟨a2, b⟩ = Z(G) ∼= C2 2 (order 4, noncyclic), with quotient G/G2 ∼= C2 2 (order 4),
and abelianization G/[G, G] ∼= C4 × C2 ([G, G] = {1, a2b}). The multiplication-table
isomorphism test independently corroborates this.
41