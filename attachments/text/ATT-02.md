Local–Global Defects B, Tamagawa Numbers, and
Norm-One Tori: Local–Global Identities for Norm-One
Tori of Rank One
Zhou Changzheng, Zhou Ziqing
Email: ziqing-zhou@outlook.com
November 11, 2026
Abstract
This paper establishes, at the elementary level of algebraic tori over number
fields, an identity relating Tamagawa numbers to local–global defects, and com-
pletes the construction of its self-contained components using norm-one tori of
quadratic extensions as the worked instance. The instantiation theorem reads as
follows: let K/k be a quadratic extension and T = R1 K/kGm the norm-one torus;
then Sha(T ) is the trivial group and #Sha(T ) = 1, whose proof is carried out
via an elementary path through the Hasse–Minkowski theorem for ternary forms;
H1(k, X∗(T )) ∼= Z/2Z, given by an exact computation of cohomology of the char-
acter lattice; τ(T ) = 2 is output by the Ono–Sansuc identity at the point where
Sha is trivial and the cohomological count equals 2. The first two items are self-
contained; the third is an output of an external theorem, and this dependency
stratification is explicitly registered in the main text. The arithmetic invariants of
the three quadratic fields Q(i), Q(√−5), Q( √ 5) are closed by deterministic exact
integer arithmetic: class numbers, numbers of roots of unity, and discriminants are
obtained by reduced-form enumeration and reduced cycle walking; the closed form
of L(1, χ) and the partial-sum readings are cross-checked within the strict trun-
cation bound M/(N + 1); the local–global equivalence of norm forms over finite
prime samples holds digit by digit, and the modulo-residue condition at the ram-
ified prime is explicitly witnessed as a guard mechanism. The numerical archive
functions as an analytic consistency check and does not constitute an independent
computation of τ(T ). The Ono–Sansuc theorem for general tori is stated according
to the literature, with a six-step proof skeleton registering its dependency posi-
tions; the corresponding statement for cyclic extensions of degree n is registered as
proposition-level content, in which H1 ∼= Z/nZ is self-contained, and the weaken-
able limit of this self-contained computation is the commutativity hypothesis: any
finite Galois extension yields #H1(G, X∗(T )) = |Gab|, with the noncommutative
case bounded by the order of the abelianization; triviality of Sha is borne by the
Hasse norm theorem, and τ = n is an identity output. The whole paper is organized
by dependency stratification: self-contained proofs, citation-level inputs, identity
outputs, and cross-check-level readings each occupy their own place and may not
substitute for one another.
Keywords: Tamagawa number; Sha; algebraic torus; Galois cohomology; Hasse norm
theorem; Ono–Sansuc identity; dependency stratification
1
1 Introduction
The local–global principle asserts that global arithmetic structure can be reconstructed
from local data, and its failure modes are measured by Galois cohomology. In the arith-
metic theory of algebraic tori this measurement takes a precise numerical form: the
Tamagawa number τ(T ) is the ratio, in the sense of adelic volume, of the product of
local volumes to the global quotient volume, and Sha(T ) is the kernel of the local–
global map on H1. The identity of Ono and Sansuc connects the two by an equation:
τ(T ) · #Sha(T ) = #H1(k, X∗(T )) [1][2]. The left-hand side is a counting-type invariant;
the right-hand side is a product relation between the measure of gluing failure and the
global cohomological count, whose structure may be summarized as “count times defect
equals cohomological count.” The complete proof of this identity depends on the full
machinery of class field theory. This fact has long obscured an elementary question: does
there exist an instance family in which part of the arithmetic input of the identity can be
closed independently by elementary means, so that the identity becomes, for these inputs,
a computational output rather than a theorem statement? This paper takes the norm-
one torus T = R1 K/kGm of a quadratic extension as such an instance family. The family
is sufficiently nontrivial: the triviality of Sha requires a genuine local–global argument,
and in the quadratic case the Hasse–Minkowski ternary-form path bears exactly this ar-
gument; the cohomology of the character lattice yields a nontrivial Z/2Z; yet the family
is sufficiently elementary that the self-contained components close within the classical
arithmetic of quadratic forms. The Tamagawa number itself is registered as an output of
the identity, with no claim of independent proof. This stratified stance is consistent with
the existing literature on the arithmetic of algebraic tori. Weil established the product
structure of adelic volumes and the finiteness of volume [3]. Ono proved the product
formula for the Tamagawa number and Sha for algebraic tori [1]; Sansuc generalized
it, under connected linear algebraic group conditions, to a unified formula expressed in
terms of the Picard group and Sha [2]. Tate’s Poitou–Tate duality gives the finiteness
and dual structure of Sha [5]; Milne systematically organized the complete proof of arith-
metic duality theorems [13]. Langlands’ work on the volume of fundamental domains for
arithmetic subgroups of Chevalley groups [10] and Kottwitz’s proof concerning Tama-
gawa numbers [14] locate the analytic–representation-theoretic aspect of τ from different
directions. Mazur’s notes on ´etale cohomology [12] and the work of Harder–Narasimhan
on the cohomology of moduli spaces of vector bundles [11] provide neighboring technical
contexts for cohomological computation. The local–global direction of the norm problem
was founded by the Hasse norm theorem, which in the quadratic case degenerates to
the Hasse–Minkowski theorem for ternary forms, classically treated in Serre’s arithmetic
course [7]. The Dirichlet class number formula connects L(1, χ) with class numbers and
numbers of roots of unity, providing a numerical entry point for the analytic account-
ing of τ [9]. Voskresenskii’s monograph systematically organizes birational invariants
and cohomological methods for algebraic tori [8], and the arithmetic course edited by
Cassels–Fr¨ohlich is the standard reference for norm index relations in class field theory
[6]. The contributions of this paper are stated in stratified form. First, the instantia-
tion theorem: defect closure for quadratic norm-one tori—Sha(T ) is the trivial group,
H1(k, X∗(T )) ∼= Z/2Z, τ(T ) = 2; the first two items are self-contained, the third is an
output of the Ono–Sansuc identity, with dependency stratification explicitly registered.
Second, the exact computation of cohomology of the character lattice: H 1 = Z/2Z for
C2 acting on Z−, together with ˆH0 = 0, gives the complete structure of the right-hand
2
side of the identity. Third, an elementary path and mechanism witness for the triviality
of Sha: the ternary-form path in the quadratic case, together with explicit verification
of the modulo-residue condition at the ramified prime over finite samples. Fourth, a
numerical archive for three fields: deterministic exact arithmetic closure of class num-
bers, numbers of roots of unity, discriminants, and closed forms of L(1, χ), as analytic
consistency readings for τ = 2. Fifth, dependency stratification of the general theorem:
Ono–Sansuc is stated according to the literature, each step of the six-step proof skeleton
is explicitly annotated with its dependency, and the skeleton is not misread as a proof
in this chapter. The boundaries of the paper are registered as the text proceeds. τ = 2
is an identity output rather than an independent computation; the L-value readings are
at the cross-check level, with the evidence level being the classical closed-form theorem;
finite prime samples are a mechanism witness rather than a general decision procedure;
triviality of Sha in the general cyclic case is borne by the Hasse norm theorem and be-
longs to the class field theory layer; the torus-layer isomorphism Pic(T ) ∼= H1(k, X∗(T ))
does not transfer to general connected linear groups. These boundaries are not auxiliary
remarks but part of the argument structure: they mark the dependency position of every
claim, so that the instantiation of the identity is not misread as a proof of the identity
itself.
2 Tori, Character Lattices, and Cohomology of the
Cyclic Group of Order Two
2.1 Norm-one tori and their character lattices
Let k be a number field, K/k a quadratic extension, G = Gal(K/k) = {1, σ}, σ2 = 1.
Denote by RK/kGm the Weil restriction of Gm from K to k. The norm map
NK/k : RK/kGm → Gm
is given by NK/k(x) = x · σ(x). The norm-one torus is defined as the kernel of this map:
1 → T → RK/kGm → Gm → 1,
where T = R1 K/kGm. For any k-algebra A,
T (A) = {x ∈ (A ⊗k K)× : NK/k(x) = 1}.
3
T RK/kGm Gm
inclusion NK/k
Z Z[G] X∗(T ) 1 ↦→ 1 + σ quotient
Legend: blue boxes are algebraic tori over k; green boxes are the corresponding
character lattices. The dotted lines indicate how the exact sequence of tori in-
duces an exact sequence of lattices under the character functor.
Figure 1: From the defining exact sequence of a norm-one torus to the induced exact sequence
on character lattices.
Let X∗(T ) = Hom( ¯T ,Gm) be the character lattice of T , where ¯T denotes the torus
after base change to an algebraic closure. The character functor left-exactifies the above
exact sequence. For Weil restriction there is the standard identification
X∗(RK/kGm) ∼= Z[G],
whose basis corresponds to the elements of G. The map induced by the norm map on
character lattices sends the generator of X ∗(Gm) ∼= Z to the norm element in the group
ring
NG =
∑︂
g∈G
g.
Thus one obtains the exact sequence
0 → Z → Z[G] → X∗(T ) → 0,
where the first map is 1 ↦→ NG. Hence
X∗(T ) ∼= Z[G]/Z · NG.
In the quadratic case G = {1, σ}, one has NG = 1+σ. The quotient module Z[G]/Z(1+σ)
has rank 1, and its class [1] satisfies
σ[1] = [σ] = [σ] − [1 + σ] = −[1].
Thus X∗(T ) is isomorphic, as a C2-module, to the infinite cyclic group Z, with σ acting
on it as negation. Denote this abstract C2-module by Z−:
Z− has underlying additive group Z, σ · a = −a.
For explicit computation one may also take the augmentation ideal model. Let ε : Z[G] →
Z be the augmentation map ε(∑︁ agg) = ∑︁ ag, and let I = ker ε. For G = {1, σ},
I = Z · (1 − σ),
4
and
σ(1 − σ) = σ − σ2 = σ − 1 = −(1 − σ).
Hence I is likewise isomorphic to Z−. The quotient model Z[G]/Z(1 + σ) and the aug-
mentation ideal model I give the same C2-module isomorphism class; only the module
structure of this isomorphism class is used below, so the choice of model does not affect
the cohomological computation.
2.2 Cohomology of the character lattice
Lemma 2.2. Let M = Z− be the above C2-module, σ · a = −a. Then
H1(C2, M) ∼= Z/2Z, ˆH0(C2, M) = 0.
Proof. For the cyclic group C2, the standard cohomological computation gives
H1(C2, M) = ker N/(1 − σ)M,
where N = 1 + σ is the norm map on the module. Since σ · a = −a, for any a ∈ M,
N(a) = a + σ(a) = a − a = 0.
Hence N is the zero map and ker N = M. On the other hand,
(1 − σ)(a) = a − σ(a) = a − (−a) = 2a,
so (1 − σ)M = 2M. Therefore
H1(C2, M) = M/2M.
Since M ∼= Z, one obtains
H1(C2, M) ∼= Z/2Z,
of order 2. Next compute the Tate cohomology ˆH0. By definition
ˆH0(C2, M) = M G/NM.
First consider the invariant submodule:
M G = {a ∈ M : σ · a = a} = {a ∈ M : −a = a} = {0}.
Also N = 0, so NM = 0. Hence
ˆH0(C2, M) = 0/0 = 0.
This completes the proof. Integer model cross-check. Take the concrete integer model
of Z−:
L = {(a,−a) : a ∈ Z} ⊂ Z2,
and let σ(a,−a) = (−a, a). Then σ acts on L exactly as negation. In this case
N(a,−a) = (a,−a) + (−a, a) = (0, 0),
5
i.e., N is the zero map;
(1 − σ)(a,−a) = (a,−a) − (−a, a) = (2a,−2a) = 2(a,−a).
Hence
ker N/(1 − σ)L ∼= L/2L ∼= Z/2Z,
and ˆH0 = 0. This model agrees digit by digit with the abstract computation and may
serve as an independent cross-check channel. Finally, we explain the connection with
H1(k, X∗(T )). Since K is a splitting field of T , X∗(T ) is a trivial module as a Gal(ks/K)-
module. By the inflation-restriction exact sequence,
H1(k, X∗(T )) ∼= H1(G, X∗(T )),
equivalently, H1(K, X∗(T )) = H1(Gal(Ks/K),Z) = 0. Hence Lemma 2.2 gives precisely
#H1(k, X∗(T )) = 2.
This identification step depends only on K being a splitting field of X ∗(T ) and on X∗(T )
being torsion-free as an abelian group; the quadratic extension case of this paper satisfies
these conditions. Scope remark. This section computes only the cohomology of the
character lattice as a module over a finite group; it does not involve Tamagawa measures,
the arithmetic of Sha, or class field theory inputs. The descent step H 1(k, X∗(T )) ∼=
H1(G, X∗(T )) depends on K being a splitting field; for nonsplit modules this identification
cannot be made directly. ˆH0 is used in this section only for its vanishing, and the general
theory of Tate cohomology is not developed.
3 Tamagawa Measures and Tamagawa Numbers
3.1 Conventions and definitions
Let k be a number field, A the adele ring of k, and T an algebraic torus over k of dimension
d. For each place v of k, denote by kv the completion and by T (kv) the local point group.
T (A) is defined as the restricted product
T (A) =
′∏︂
v
T (kv),
i.e., all but finitely many places have components lying in T (Ov). T (k) embeds diagonally
into T (A). The Tamagawa number in this paper is denoted τ(T ) and defined as the
volume, under the globally unified measure, of the right quotient T (A)/T (k):
τ(T ) = vol(T (A)/T (k)).
The measure conventions are as follows. Local measures are induced at each place by
Weil’s canonical differential forms and Ono’s normalized valuations; the global mea-
sure is the restricted product. To make the infinite product converge, local factors
are chosen according to the Weil–Ono normalization, of the reciprocal local-factor type
6
Lv(1, χT ), where χT is the Artin character corresponding to the character lattice X ∗(T )
and Lv(s, χT ) is the corresponding local L-factor. This normalization is part of the def-
inition, not a derived conclusion of this chapter. In the quadratic norm-one case, the
relevant L-function degenerates to a quadratic Dirichlet L-function L(s, χK/k), which is
finite and nonzero at s = 1, so the convergence factors in this case have a classical ba-
sis. Well-definedness and finiteness are stratified as follows. First, T (k) is discrete in
T (A), and the quotient T (A)/T (k) has finite volume under the normalized measure; this
finiteness cites Weil’s theorem and is not reproved in this chapter. Second, changing
the differential form on k produces a constant factor in the local measures; under the
Weil–Ono normalization and the valuation normalization this factor is absorbed, and
τ(T ) is well defined under the globally unified convention. This invariance likewise be-
longs to citation-level content. Third, if T contains a direct factor Gm or the character
lattice contains a trivial component, L(s, χT ) may have a pole at s = 1, and the local
factors must be treated separately according to the Ono normalization; the main instance
T = R1 K/kGm of this paper has character lattice Z−, which contains no trivial component,
and hence does not enter this boundary case. The notational conventions agree with the
whole paper: τ(T ) is a counting-type invariant; Sha(T ) is a group, whose triviality is
written “Sha(T ) is the trivial group” and whose element count is written #Sha(T ) = 1;
the Ono–Sansuc identity is uniformly written
τ(T ) · #Sha(T ) = #H1(k, X∗(T )).
This chapter registers only the definition of τ(T ) and the measure conventions, and does
not prove this identity.
3.2 Citation position of the volume transmission formula
The norm-one torus is defined by the exact sequence
1 → T → RK/kGm → Gm → 1,
where the second arrow is inclusion and the third is the norm map NK/k. This exact
sequence induces, at the adele level, a local–global exact sequence, and in the long exact
sequence gives the entry position of Sha(T ). The volume transmission formula describes
the relation among the product of local volumes, the global quotient volume, and the
cohomological count; its precise form is the core content of Ono’s proof, involving class
field theory, Poitou–Tate duality, and the readjustment of Tamagawa measures. This
chapter registers only the citation position of this formula; the complete proof skeleton
is relegated to the literature conventions and dependency stratification of Chapter 7 and
is not developed here. The analytic channel in the quadratic norm-one case is explicit.
Here T = R1 K/kGm, K/k is a quadratic extension, and the relevant Artin L-function
degenerates to a quadratic Dirichlet L-function:
L(s, χT ) = L(s, χK/k).
The Dedekind zeta function factors as
ζK(s) = ζk(s) · L(s, χK/k).
At s = 1, the ratio of the residues of ζK and ζk is borne by L(1, χK/k); the latter is
connected, via the Dirichlet class number formula, with the class number h, the number
7
of roots of unity w, the regulator R, and the discriminant D. In the imaginary quadratic
case,
L(1, χ) = 2πh
w
√︁
|D|
,
and in the real quadratic case,
L(1, χ) = 2hR√
D
.
This connection is the analytic basis of the numerical archive in Chapter 6: the closed-
form values, class numbers, and discriminants in the archive enter the volume channel
through the above relations and are consistent with the analytic expectation τ(T ) = 2.
Two levels must be distinguished: the above consistency is an analytic consistency check,
not an independent computation of τ(T ); τ(T ) = 2 is output by the Ono–Sansuc identity
at #Sha(T ) = 1 and #H1(k, X∗(T )) = 2. The numerical readings of Chapter 6 belong
to the cross-check level, with the evidence level being the classical closed-form theorem.
3.3 Condition completeness and weakenable versus non-weakenable
conditions
This section checks item by item the conditions required by the definitions and citations.
First, k being a number field cannot be weakened to a general field. The adele ring, the
local–global exact sequence, and the finiteness of Tamagawa volumes are all stated within
the number field framework. If replaced by a function field, the forms of the measures
and of the finiteness of class groups change, and the conventions of this chapter no longer
apply. Second, T being an algebraic torus cannot be weakened to a general connected
linear algebraic group. The measures, character lattices, and volume transmission of this
chapter are all stated at the torus layer; the Sansuc formula for general linear algebraic
groups goes beyond the torus layer and belongs to the boundary of the literature conven-
tions of Chapter 7. Third, the Weil–Ono measure normalization cannot be omitted. If the
normalization is not fixed, τ(T ) is defined only up to a constant factor, and cross-chapter
numerical comparisons lose meaning. All statements involving τ in the whole paper are
understood under this normalization. Fourth, the finite-volume property of T (A)/T (k)
cannot be derived in this chapter and can only cite Weil’s theorem. This citation is a
prerequisite for the well-definedness of the definition, not a weakenable decorative con-
dition. Fifth, the quadratic extension hypothesis is used only in the analytic channel
of 3.2. The measure definition of 3.1 holds for a general torus T ; the decomposition
L(s, χT ) = L(s, χK/k) and ζK = ζk · L(s, χK/k) in 3.2 depends on K/k being a quadratic
extension. The corresponding statement for general cyclic extensions is not developed in
this chapter. Sixth, the finiteness and nonvanishing of L(1, χT ) is the analytic condition
for the convergence factors to be usable. In the quadratic case it is guaranteed by the
nonvanishing of the Dirichlet L(1, χK/k); tori containing a trivial component must be
treated separately according to the Ono normalization. The main instance of this paper
satisfies the nontriviality condition. The weakenable points are as follows: the statement
of the measure definition does not depend on the dimension of T ; 3.1 holds for tori of any
dimension. The analytic channel of 3.2 requires only that K/k be a quadratic extension,
not that k = Q; the concrete archive of Chapter 6 takes k = Q, which is an instantiation
choice, not a necessary condition of the definitions of this chapter. The non-weakenable
8
points are as follows: the number field framework, the torus layer, the fixed measure,
the finite-volume citation, the quadratic decomposition hypothesis, and the nonvanishing
condition on L(1) are all indispensable conditions of the respective statements.
3.4 Assessment and risk boundaries
Content that is established includes: the definition of τ(T ) and the notational con-
ventions; the exact sequence 1 → T → RK/kGm → Gm → 1; in the quadratic case
L(s, χT ) = L(s, χK/k) and ζK = ζk ·L(s, χK/k); the Dirichlet class number formulas in the
imaginary and real quadratic cases; all of the above are direct uses of definitions or clas-
sical theorems. Citation-level content includes: the finite-volume property of T (A)/T (k);
the well-definedness and normalization of the Weil–Ono measure; the precise form of the
volume transmission formula; the finiteness of Sha(T ) and Poitou–Tate duality. This
chapter does not reprove these contents but registers their positions in the skeleton of
Chapter 7. Overclaims that do not hold include: independently proving τ(T ) = 2 from
the numerical readings of Chapter 6; replacing the Ono–Sansuc identity by analytic con-
sistency; using floating-point readings as evidence; deriving an elementary proof of general
cyclic extensions from the measure conventions of this chapter. All of the above claims
exceed the boundaries of this chapter. Risks and limitations are as follows. First, differ-
ent references may differ in the normalization of Tamagawa measures by rational factors;
the whole paper uniformly adopts the Weil–Ono normalization, and cross-chapter com-
parisons are made only under this convention. Second, the precise form of the volume
transmission formula depends on the full class field theory machinery; this chapter gives
only the citation position and not a complete derivation. Third, the quadratic analytic
channel verifies only the analytic compatibility of the two sides of the identity and does
not constitute an independent computation of τ(T ), nor does it constitute a claim that
“the three inputs are completely independent.” Fourth, if the conclusions of this chapter
are extrapolated to tori containing a trivial character component or to non-number-field
cases, both the pole of the L-function at s = 1 and the finiteness of volume must be
treated anew, and the results cannot be applied directly. Fifth, this chapter does not
depend on external data sources; all numerical content appears only in Chapter 6 at the
cross-check level, with the evidence level being the classical closed-form theorem.
4 Sha and the Local–Global Principle for the Norm
Problem
4.1 Definition of Sha and the norm interpretation
Let k be a number field, K/k a quadratic extension, G = Gal(K/k) = {1, σ}, and
T = R1 K/kGm the norm-one torus. The Sha of T is defined as the kernel of the local–
global map on H1:
Sha(T ) = ker
(︄
H1(k, T ) → ∏︂
v
H1(kv, T )
)︄
,
9
where the product runs over all places v of k. From the long exact sequence of
1 → T → RK/kGm → Gm → 1,
together with Hilbert 90 and Shapiro’s lemma,
H1(k, RK/kGm) ∼= H1(K,Gm) = 0,
hence
H1(k, T ) ∼= coker (︁ NK/k : K× → k×)︁ = k×/NK/kK×.
Locally, the same argument gives
H1(kv, Tv) ∼= k× v /NK⊗kv/kv(K ⊗ kv)×.
Therefore
Sha(T ) ∼= {a ∈ k× : a is a local norm at every place v}/NK/kK×.
This quotient group is the knot group of the quadratic extension K/k. The notational
conventions of this paper are as follows: Sha(T ) is a group, whose triviality is writ-
ten Sha(T ) is the trivial group” or Sha(T ) = 1,” and whose element count is written
#Sha(T ) = 1; the notation “Sha(T ) = 0” is not used, to avoid confusion with the zero
element of the group. The prerequisites for the above identification are that K/k be a
finite Galois extension and that T be the norm-one torus of that extension. This paper
treats only quadratic extensions, so these prerequisites are satisfied item by item. If re-
placed by a general connected linear algebraic group, the norm-quotient interpretation of
H1(k, T ) no longer holds directly and is outside the scope of this chapter.
4.2 Triviality in the quadratic case
Lemma 4.2. Let K/k be a quadratic extension and T = R1 K/kGm. Then Sha(T ) is the
trivial group, #Sha(T ) = 1. Proof path. Take a ∈ k×. By 4.1, a belongs to Sha(T ) if
and only if a is a local norm at every place v. It must be shown that if a is a local norm
everywhere, then a is a global norm. Write K = k(
√
d), where d ∈ k× and d is not a
square in k. a is a global norm of K/k if and only if the equation
x2 − dy2 = az2
has a solution in k with z ̸= 0. Indeed, if a = NK/k(ξ) with ξ = (x + y
√
d)/z, then
direct expansion gives x2 − dy2 = az2; conversely, if z ̸= 0, then the norm of (x + y √ d)/z
equals a. First handle the boundary case z = 0. If (x, y, z) is a nontrivial solution of the
above equation with z = 0, then x2 = dy2. If y ̸= 0, then (x/y)2 = d, contradicting that
d is not a square in k; hence y = 0, and then x = 0, contradicting the nontriviality of
the solution. Therefore any nontrivial solution automatically satisfies z ̸= 0, and after
scaling one obtains a representation of a as a global norm. The problem thus reduces to
whether the ternary quadratic form
qa(x, y, z) = x2 − dy2 − az2
10
has a nontrivial zero over k. Since a ∈ k× and d ∈ k×, qa is a nondegenerate ternary
quadratic form with nonzero discriminant. By the Hasse–Minkowski theorem in the
ternary case, qa is isotropic over k if and only if qa is isotropic over every completion kv.
This theorem belongs to the classical layer of quadratic form arithmetic, and its proof
does not touch the full class field theory machinery; this chapter uses it by citation and
does not reprove it. Next, verify the equivalence between the local conditions and the
local norm conditions. Fix a place v. First, if qa has a nontrivial zero (x, y, z) over kv
with z ̸= 0, then scaling gives
a = (x/z)2 − d(y/z)2 = NK⊗kv/kv
(︂
(x + y
√
d)/z
)︂
,
so a is a local norm. Second, if the nontrivial zero of qa over kv satisfies z = 0, then
x2 = dy2. If y ̸= 0, then d is a square in kv, so K ⊗ kv ∼= kv × kv, the norm map
k× v × k× v → k× v is multiplication, its image is all of k× v , and hence a is automatically
a local norm. If y = 0, then x = 0, contradicting the nontriviality of the zero. Third,
conversely, if a is a local norm, i.e., there exists ξ ∈ (K⊗kv)× with N(ξ) = a, then writing
ξ = (x + y
√
d)/z with z ̸= 0 gives a nontrivial solution of qa(x, y, z) = 0. Therefore qa
is isotropic over kv if and only if a is a local norm at kv. Combined with the Hasse–
Minkowski theorem, a is a local norm everywhere if and only if qa has a nontrivial zero
over k; and by the z ̸= 0 step, if and only if a is a global norm. Hence Sha(T ) is the
trivial group and #Sha(T ) = 1. This completes the proof. The precise form of the local
conditions must be stated separately by type of place. If v is a real place and K ⊗kv ∼= C,
i.e., d is negative in kv, then the local norm map
N : C× → R×
is given by z ↦→ |z|2. Its image is the set of all positive real numbers R>0, not all of R×.
Hence a ∈ R× is a local norm at this place if and only if a > 0; negative real numbers fail
at this place. This is precisely why the archimedean places in the imaginary quadratic
case yield a sign condition. If v is a real place and K ⊗ kv ∼= R × R, i.e., d is a positive
square in kv, then the local norm map
N : R× × R× → R×
is given by (u, w) ↦→ uw. Its image is all of R×, so this place imposes no additional sign
condition. If v is a complex place, then kv ∼= C, K ⊗kv ∼= C×C, and the local norm map
N : C× × C× → C×
is given by (u, w) ↦→ uw. Its image is all of C×, so this place imposes no condition.
In summary, the triviality of Sha for quadratic norm-one tori is borne by the ternary
Hasse–Minkowski path. The applicable boundary of this path is: k is a number field;
K/k is a quadratic extension; qa is a nondegenerate ternary quadratic form; the local–
global equivalence uses the ternary case. If the extension degree is greater than two,
the ternary-form path no longer corresponds directly, and the elementary layer cannot
bear the triviality of Sha. The positioning of the mechanism witness is as follows. For
concrete quadratic fields and sample primes, one may explicitly compute the digit-by-digit
correspondence between local conditions and global norm representations; such sample
verification witnesses only the operation of the guard mechanism and does not constitute
a general decision procedure. Universal assertions beyond the samples are still borne by
11
the ternary-form argument of Lemma 4.2. The modulo-residue condition at the ramified
prime assumes, in the samples, the guard function of eliminating genus obstructions, but
the universality of this function comes from the local–global theorem, not from sample
counting.
4.3 Boundary of the general cyclic case
Let K/k be a cyclic extension of degree n, T = R1 K/kGm. In this case the triviality of
Sha(T ) is the content of the Hasse norm theorem: over a cyclic extension, an element
that is a local norm everywhere is a global norm. The proof of this theorem depends
on the norm index theorem of class field theory and belongs to the citation layer, not
to the elementary layer of this chapter. The reason the quadratic case can be treated
self-containedly by the ternary-form path is that, for n = 2, the norm condition can be
written as a ternary quadratic equation, and the ternary Hasse–Minkowski theorem has
a classical elementary proof. For n ≥ 3, the norm condition corresponds to an n-ary
equation, and the elementary quadratic-form channel of the local–global principle is no
longer directly available. Hence the elementary path of this chapter is strictly limited to
quadratic extensions; the triviality of Sha for general cyclic extensions is relegated to the
citation layer of the skeleton of Chapter 7 and cannot be derived from this chapter.
4.4 Condition completeness and boundaries
This section checks item by item the prerequisites of 4.1 through 4.3. First, k being a
number field cannot be weakened. The local–global exact sequence, the norm-quotient
interpretation of H1(k, T ), and the Hasse–Minkowski theorem are all stated within the
number field framework. In the function field case the forms of the measures and of the
finiteness of class groups differ, and the conventions of this chapter do not apply. Second,
K/k being a quadratic extension cannot be weakened. That d is not a square in k is the
core condition of the z = 0 step; if d is a square, the extension degenerates to k × k, the
norm map is surjective, and the triviality of Sha becomes a trivial fact with no arithmetic
content of this chapter. The general case of cyclic extensions of degree n is borne by the
Hasse norm theorem and cannot be replaced by the ternary-form path. Third, a ∈ k×
cannot be extended to a = 0. Sha(T ) is the quotient group k×/NK×, whose elements are
nonzero classes; a = 0 does not belong to this quotient group. The nondegeneracy of the
form qa also requires a ̸= 0. Fourth, the citation of the ternary Hasse–Minkowski theorem
cannot be omitted. This theorem is the core input of the local–global equivalence; this
chapter verifies only the equivalence between the local conditions and the local norms,
and does not reprove the ternary theorem itself. This citation belongs to the classical
layer of quadratic form arithmetic and is demarcated from the class field theory skeleton
of Chapter 7. Fifth, the local conditions classified by place cannot be merged into a single
sign condition. In the imaginary quadratic case, complexification at a real place gives a
positivity condition; in the real quadratic case, splitting at a real place makes the norm
surjective; at complex places the norm is surjective. If “real places give a sign condition”
were applied unconditionally to all quadratic extensions, erroneous conclusions would
arise in the real quadratic case d > 0. This chapter states the three cases separately
according to the form of K ⊗ kv, precisely to avoid this boundary error. The weakenable
points are as follows: k = Q is not a necessary condition; Lemma 4.2 holds for quadratic
extensions over any number field. d < 0 is also not a necessary condition; when d > 0
12
the norm is surjective at real places, and the argument holds equally, only the form
of the local conditions differs. The non-weakenable points are as follows: the number
field framework, the quadratic extension, a nonzero, the nondegeneracy of the ternary
form, the ternary Hasse–Minkowski theorem, and the nonsquare condition on d in the
z = 0 step are all indispensable conditions of the respective conclusions. Content that is
established includes: the norm-quotient interpretation H 1(k, T ) ∼= k×/NK×; the knot-
group description of Sha(T ); the ternary-form proof path of Lemma 4.2; the images of the
local norm map in the three cases of real place complexified, real place split, and complex
place; and the exclusion in the z = 0 step. Citation-level content includes: the ternary
Hasse–Minkowski theorem; the Hasse norm theorem for the general cyclic case; the norm
index theorem of class field theory. Overclaims that do not hold include: replacing a
general proof by sample prime verification; treating cyclic extensions with n ≥ 3 by
the quadratic-form path; applying local sign conditions unconditionally to all quadratic
extensions; and inferring an independent computation of τ(T ) from the triviality of Sha.
The numerical status of τ(T ) is registered by the dependency stratification of Chapters
5 and 7 and is not output by this chapter.
5 The Instantiation Theorem: Defect Closure for
Norm-One Tori
5.1 The instantiation theorem and dependency stratification
Let k be a number field, K/k a quadratic extension, G = Gal(K/k) = {1, σ}, and
T = R1 K/kGm the norm-one torus. Denote by τ(T ) the Tamagawa number under the
unified conventions of Chapter 3, by Sha(T ) the local–global kernel defined in Chapter
4, and by X∗(T ) the character lattice of T . The Ono–Sansuc identity reads
τ(T ) · #Sha(T ) = #H1(k, X∗(T )).
Theorem 5.1 (Instantiation theorem). Let K/k be a quadratic extension and T =
R1 K/kGm. Then: (i) Sha(T ) is the trivial group, #Sha(T ) = 1. This item is self-contained,
with the proof path being the ternary Hasse–Minkowski argument of Lemma 4.2. (ii)
H1(k, X∗(T )) ∼= Z/2Z. This item is self-contained, with the proof path being the exact
computation of cohomology of the character lattice in Lemma 2.2. (iii) τ(T ) = 2. This
item is the output of the Ono–Sansuc identity at (i) and (ii), not an independent proof of
τ(T ) in this paper. Proof. (i) is given by Lemma 4.2 of Chapter 4. That lemma equates
a being a global norm of K/k with the ternary quadratic form x2 − dy2 − az2 being
isotropic over k, then, via the ternary Hasse–Minkowski theorem, equates global isotropy
with local isotropy at every place; the local condition is, place by place, equivalent to a
being a local norm. Hence an element that is a local norm everywhere is a global norm,
and Sha(T ) is the trivial group. (ii) is given by Lemma 2.2 of Chapter 2. The action of
C2 on X∗(T ) ∼= Z− is negation; the norm map N = 1 +σ is the zero map, so ker N = Z−;
(1−σ)Z− = 2Z−; hence H1(C2,Z−) = Z−/2Z− ∼= Z/2Z. Also, since K is a splitting field
of X∗(T ), the inflation–restriction exact sequence gives H 1(k, X∗(T )) ∼= H1(G, X∗(T )).
Therefore #H1(k, X∗(T )) = 2. (iii) Substituting (i) and (ii) into the Ono–Sansuc identity:
13
τ(T ) · 1 = 2,
so τ(T ) = 2. Here only substitution is performed, and the identity itself is not reproved;
the literature conventions and proof skeleton of the identity are relegated to Chapter 7.
This completes the proof. Dependency stratification statement. What this paper
proves self-containedly is (i) and (ii). Their proofs use only the arithmetic of quadratic
forms and standard computations of cyclic group cohomology, and do not touch the full
class field theory machinery. (iii) is the value of an external theorem at (i) and (ii), not
an independent proof in this paper. The analytic consistency readings of Chapter 6 do
not constitute an independent computation of τ(T ), nor do they constitute a claim that
“the three inputs are completely independent.” The machine-check registry records only
dependency status and does not change proof status.
5.2 Proposition-level statement for cyclic extensions
Proposition 5.2. Let K/k be a cyclic extension of degree n, G = Gal(K/k) ∼= Z/nZ,
and T = R1 K/kGm. Then: (i) Sha(T ) is the trivial group. This item is borne by the Hasse
norm theorem and belongs to the class field theory layer; when n = 2 it degenerates
to the self-contained path of Chapter 4. (ii) H 1(G, X∗(T )) ∼= Z/nZ. This item is self-
contained, given by the augmentation exact sequence and the standard computation of
Tate cohomology; since K splits X∗(T ), one has H1(k, X∗(T )) ∼= H1(G, X∗(T )). (iii)
τ(T ) = n. This item is the output of the Ono–Sansuc identity at (i) and (ii), not an
independent proof of τ(T ) in this paper. Proof note. The computation of (ii) is as
follows. The norm-one torus is defined by the exact sequence
1 → T → RK/kGm → Gm → 1.
On character lattices one obtains the exact sequence
0 → X∗(T ) → Z[G] → Z → 0,
where the last arrow is the augmentation map ε(∑︁ agg) = ∑︁ ag. Here X∗(T ) is identified,
via the standard isomorphism Z[G]/Z · NG ∼= ker ε in the cyclic case (multiplication by
the difference of generators; see the boundary strengthening of this section), with the
augmentation ideal. Applying the Tate cohomology long exact sequence to the finite
group G:
0 → ˆH0(G, X∗(T )) → ˆH0(G,Z[G]) → ˆH0(G,Z) → H1(G, X∗(T )) → H1(G,Z[G]) → ··· .
Since Z[G] is a free Z[G]-module and hence an induced module, all Tate cohomology
groups vanish, in particular ˆH0(G,Z[G]) = 0 and H1(G,Z[G]) = 0. Hence
H1(G, X∗(T )) ∼= coker (︂ ˆH0(G,Z[G]) → ˆH0(G,Z) )︂ ∼= ˆH0(G,Z).
Now ˆH0(G,Z) = ZG/NZ. G acts trivially on Z, so ZG = Z; the norm map N = ∑︁ g∈G g
on Z is multiplication by |G| = n. Hence
ˆH0(G,Z) ∼= Z/nZ.
14
Therefore H1(G, X∗(T )) ∼= Z/nZ. When n = 2, X∗(T ) ∼= Z−, and this computation
agrees with Lemma 2.2. The n = 2 case of (i) is given self-containedly by Lemma 4.2 of
Chapter 4; the n ≥ 3 case is borne by the Hasse norm theorem. The Hasse norm theorem
asserts that over a cyclic extension an element that is a local norm everywhere is a global
norm; its proof depends on the norm index theorem of class field theory and belongs to
the citation layer. This citation does not enter the finite group cohomology computation
of (ii). (iii) When (i) and (ii) hold, (iii) is output by the Ono–Sansuc identity: τ(T )·1 = n,
so τ(T ) = n. This item does not provide an independent proof of τ(T ) = n but registers
only the output status of the identity. In the trivial extension case n = 1, T is trivial,
H1 = 0 = Z/1Z, Sha is trivial, and τ = 1; the proposition still holds but its content
is trivial. Boundary strengthening: abelianized counting for arbitrary finite
Galois extensions. The above H1 computation retains an exact form after removing
cyclicity, and its exact form is not |G| but the order of the abelianization of G. For
an arbitrary finite Galois extension K/k, write G = Gal(K/k), T = R1 K/kGm. In the
norm-element exact sequence
0 → Z → Z[G] → X∗(T ) → 0
(the first arrow is 1 ↦→ ∑︁ g∈G g, and the cokernel is X∗(T ) ∼= Z[G]/Z · NG; in the cyclic
case it is isomorphic to the augmentation ideal used in the proof note via multiplication
by the difference of generators x ↦→ x(σ − 1), with σ a generator; in the general finite
group case the two modules need not be isomorphic, and the exact count is that of the
main text of this section), Z[G] is an induced module, so Hi(G,Z[G]) = 0 for all i ≥ 1.
The long exact sequence then gives
H1(G, X∗(T )) ∼= H2(G,Z) ∼= Hom(G,Q/Z) ∼= (Gab)∨,
where Gab = G/[G, G] is the abelianization of G and (Gab)∨ is its dual group. Hence
#H1(G, X∗(T )) = |Gab|,
and |Gab| = |G| only when G is abelian. Thus the hypothesis of Proposition 5.2(ii) can
be precisely weakened to the commutativity hypothesis: for any finite Galois extension
with G abelian (cyclic being a special form), the same computation gives #H 1 = |G|;
in nonabelian extensions this count is strictly smaller than |G|, bounded by the order
of the abelianization, and the lost part |G|/|Gab| = |[G, G]| has an explicit counting
incarnation. This machine-check assertion is under the same conventions as the machine-
check ledger of this paper and is cross-checked along two independent channels: the
theoretical channel is the exact-sequence argument above; the integer channel computes,
for low-order groups, the Smith normal form of the integer lattice quotient of the derived
subgroup by the main crossed homomorphism subgroup, with readings C2 → Z/2Z,
C3 → Z/3Z, C4 → Z/4Z, V4 → Z/2Z ⊕ Z/2Z, S3 → Z/2Z, Q8 → Z/2Z ⊕ Z/2Z, A4 →
Z/3Z, all seven groups hitting the theoretical prediction; the sample group covers, by
commutativity type, the cyclic, abelian noncyclic, and nonabelian classes, of which three
groups are nonabelian; divergence of the two channels is judged a failure. This machine-
check entry is additionally registered under the machine-check ledger conventions of this
paper (deterministic exact integers, at the same level as existing entries, recording only
dependency status and not changing proof status). Condition-depth stratification.
The finite group cohomology part of H1 ∼= Z/nZ does not depend on class field theory, nor
on Ono–Sansuc; by the boundary strengthening, this part gives #H 1(G, X∗(T )) = |Gab|
15
for norm-one tori of arbitrary finite Galois extensions, and the true role of cyclicity in
this item is that of a sufficient form of commutativity, whose weakenable limit is the
commutativity hypothesis and which cannot be removed. The triviality of Sha is self-
contained in the n = 2 case via the ternary-form path, and is borne by the Hasse norm
theorem in the n ≥ 3 case; cyclicity is indispensable here. The output part τ = n depends
on the Ono–Sansuc identity and on the triviality of Sha; if Sha is nontrivial, the identity
gives only τ(T ) · #Sha(T ) = |Gab| (general extensions) or = n (cyclic extensions), and
the corresponding value of τ(T ) cannot be derived. Hence the complete statement of
Proposition 5.2 takes cyclic extensions as its hypothesis, in which the H 1 computation
can be weakened to abelian extensions, while the assertions about Sha and τ cannot be
weakened in the same way.
5.3 Reading and dependency stratification
Theorem 5.1 turns the identity count times defect equals cohomological count” into com-
putable objects for two self-contained inputs: the right-hand side 2 comes from pure finite
group cohomology, the defect side takes the value 1, and the count τ is forced to be 2
under the identity. The accurate stratification of the readings is: the two inputs—the al-
gebraic side H1(k, X∗(T )) and the arithmetic side Sha(T )—are closed self-containedly by
this paper; their proof mechanisms are independent of each other, the former being finite
group cohomology and the latter the arithmetic of quadratic forms. The analytic side
τ(T ) is an output of the identity rather than an independent accounting. The L(1, χ) and
class number readings of Chapter 6 are consistent with the analytic expectation τ(T ) = 2;
this is a consistency check and does not constitute an independent proof of τ(T ), nor a
claim that the three inputs are completely independent.” The reading of Proposition 5.2
is analogous. H1 ∼= Z/nZ is the result of a computation with finite group modules; the
triviality of Sha is an input at the class field theory layer; τ = n is an identity output.
The three cannot substitute for one another: one cannot infer the triviality of Sha from
τ = n, nor replace the Hasse norm theorem by the numerical archive, nor let the H 1
computation bear the arithmetic content of Sha.
5.4 Condition completeness and risk boundaries
First, k being a number field cannot be weakened. The adele measures of Chapter 3, the
local–global exact sequence of Chapter 4, and the Hasse–Minkowski path are all stated
within the number field framework; in the function field case the forms of the measures
and of the finiteness of class groups differ, and the conventions of this chapter do not
apply. Second, K/k being a finite Galois extension is the condition for the descent step
of H1. Since K splits X∗(T ), one has H1(k, X∗(T )) ∼= H1(G, X∗(T )); if K does not
split X∗(T ), this identification does not hold. Proposition 5.2 takes cyclic extensions and
satisfies this condition. Third, cyclicity can be weakened in the H 1 computation, with
the weakenable limit being the commutativity hypothesis, but cannot be weakened in the
assertions about Sha and τ. For an arbitrary finite Galois extension, the norm-element
exact sequence and the Tate cohomology computation give #H 1(G, X∗(T )) = |Gab|,
which equals |G| only when G is abelian; the triviality of Sha requires the cyclic hypothesis
of the Hasse norm theorem, and τ(T ) = |Gab| requires both the triviality of Sha and the
Ono–Sansuc identity (degenerating to τ(T ) = |G| in the abelian case). In noncyclic
or nonabelian extensions Sha may be nontrivial, and then τ(T ) is not equal to |G|.
16
Fourth, the measure conventions of the Ono–Sansuc identity cannot be omitted. The
value of τ(T ) depends on the Weil–Ono normalization fixed in Chapter 3; changing the
normalization changes τ(T ) by a constant factor, and the numerical form of the identity
changes accordingly. All statements about τ in this chapter are understood under this
unified convention. Fifth, the Ono–Sansuc identity cannot be used to prove the triviality
of Sha. The identity measures the defect but provides no mechanism for the defect to
vanish; the entire proof burden for the triviality of Sha is borne by Lemma 4.2 or the
Hasse norm theorem. Using the identity and the numerical output τ = n in reverse as
grounds for the triviality of Sha is circular reasoning. Sixth, the numerical archive of
Chapter 6 cannot replace the proofs of this chapter. The closed forms, class numbers,
and discriminants in the archive are analytic consistency readings, with the evidence level
being the classical closed-form theorem; floating-point readings serve only as cross-checks,
not as evidence. Any statement such as the archive independently computes τ = 2” or
sample verification proves the triviality of Sha” exceeds the boundaries of this chapter.
Content that is established includes: (i) and (ii) of Theorem 5.1 hold self-containedly in
the quadratic extension case; (iii) holds as an output under the premise that the Ono–
Sansuc identity holds; H1 ∼= Z/nZ in Proposition 5.2 holds self-containedly for cyclic
extensions; by the boundary strengthening, #H1(G, X∗(T )) = |Gab| holds for arbitrary
finite Galois extensions and degenerates to |G| in the abelian case. Citation-level content
includes: the ternary Hasse–Minkowski theorem; the Hasse norm theorem for n ≥ 3; the
Ono–Sansuc identity itself. Risks and limitations include: the numerical status of τ is
that of an output rather than an independent computation; the triviality of Sha in the
general cyclic case depends on class field theory; τ = n cannot be applied to noncyclic
extensions; in nonabelian extensions #H1 is bounded by |Gab|, and the numerical form
of the identity is correspondingly τ(T ) · #Sha(T ) = |Gab|, with τ(T ) = |G| failing; when
the measure normalization is changed, the value of τ must be restated according to the
conventions of Chapter 3.
6 Numerical Archive for Three Quadratic Fields
This chapter registers the arithmetic invariants and L-value cross-check readings of three
quadratic fields and explains the position of these readings in the dependency stratifi-
cation of the whole paper. The numerical computations use deterministic exact integer
arithmetic and parameterized partial-sum computation, and do not depend on public
benchmark datasets; floating-point readings serve only as cross-checks, with the evidence
level being the classical closed-form theorem.
6.1 Archive table
The discriminants, class numbers, numbers of roots of unity, and closed forms of L(1, χ)
for the three quadratic fields are as follows. In the table, χ is the discriminant character of
the corresponding quadratic field. Class numbers are given by exact integer enumeration
of reduced forms for negative discriminants and by reduced cycle walking for positive
discriminants; the numbers of roots of unity and the closed forms are given by the classical
formulas.
17
Field Discriminant DK Class number h Roots of unity w L(1, χ) closed form Dependency level Verification entry
Q(i) −4 1 4 π/4 Sha self-contained; H1 self-contained MC-B2
Q(√−5) −20 2 2 π/ √ 5 τ output MC-B2, MC-B3
Q(
√
5) 5 1 2 2 logig((1 +
√
5)/2
)︁
/
√
5 Theorem 5.1 output MC-B2
Table 1: Arithmetic invariants and L(1, χ) closed forms for the three quadratic fields.
The concrete form of the class number channel is as follows. For D = −4, the full
table of reduced forms is {[1, 0, 1]}, hence h = 1. For D = −20, the full table of reduced
forms is {[1, 0, 5], [2, 2, 3]}, hence h = 2; among these, [2, 2, 3] is the nonprincipal genus
form, corresponding to the form-level incarnation of the genus obstruction of Chapter 4.
For D = 5, the reduction cycle is (1, 1,−1) → (−1, 1, 1) → (1, 1,−1), of period 2, and
the number of cycles is 1, hence h = 1. The fundamental unit of the real quadratic field
Q(
√
5) is ε = (1 +
√
5)/2, the regulator is R = log ε, and the Dirichlet class number
formula gives L(1, χ) = 2hR/
√
D = 2 log ε/
√
5. The dependency-level column gives the
interface between the archive and the instantiation theorem of Chapter 5. The class
number, number of roots of unity, and discriminant are the numerical environment of
the two self-contained inputs H1 and Sha; the τ column is an identity output, and the
archive does not provide an independent computation of τ. In the imaginary quadratic
cases Q(i) and Q(√−5), L(1, χ) = 2πh/(w √︁ |D|); in the real quadratic case Q( √ 5),
L(1, χ) = 2hR/
√
D. The closed forms of the three rows close against the class number
formula at both ends.
6.2 Cross-check readings of L-values
Let χ be a Dirichlet character of period q, L(1, χ) = ∑︁∞ n=1 χ(n)/n, and let the partial
sum be S(N) = ∑︁N n=1 χ(n)/n. Write A(t) = ∑︁ n≤t χ(n), and let M be the maximum
absolute value of A(t) over all t. For periodic characters, M is finite. Below, N is taken
to be an integer multiple of q, so that A(N) = 0. By summation by parts, the tail can
be written as
L(1, χ) − S(N) =
∞∑︂
n=N+1
χ(n)
n =
∞∑︂
n=N+1
A(n)
n(n + 1).
Since A(N) = 0, for n > N one has A(n) = ∑︁n k=N+1 χ(k), hence |A(n)| ≤ M. Therefore
|L(1, χ) − S(N)| ≤ M
∞∑︂
n=N+1
1
n(n + 1) = M N + 1.
The premise of this bound is that N is an integer multiple of the period of χ, so that
A(N) = 0. If N is not an integer multiple of the period, the tail also contains the term
−A(N)/(N + 1), and the bound should be changed to M/(N + 1) + |A(N)|/(N + 1) ≤
2M/(N +1). All three rows of this chapter take N to be an integer multiple of the period
of the corresponding character, so the strict form M/(N + 1) is used. The differences
between the three closed forms and the numerical partial-sum readings are as follows.
Q(i) corresponds to χ4, M = 1, N = 2 × 105, the reading difference is 2.5 × 10−6, and
the truncation bound is 1/(200001) ≈ 5.0 × 10−6, so the judgment passes. Q(√−5)
corresponds to χ−20, M = 4, N = 2 × 105, the reading difference is 1.0 × 10−5, and the
truncation bound is 4/(200001) ≈ 2.0×10−5, so the judgment passes. Q( √ 5) corresponds
18
to χ5, M = 1, N = 4 × 105, the reading difference is 2.5 × 10−12, and the truncation
bound is 1/(400001) ≈ 2.5 × 10−6, so the judgment passes. The third-row reading is far
below the truncation bound, which is the reading form of the cancellation of higher-order
tail terms when N is taken as an integer multiple of the period; this form is recorded only
and does not constitute a claim of an acceleration method. The judgment depends only
on the bound, not on the smallness of the reading. Readings do not constitute evidence;
the evidence level is the closed-form theorem itself; readings only confirm that the closed
form and the partial-sum series point to the same object numerically.
6.3 Analytic consistency check
On the three fields, τ(T ) = 2 is covered by Theorem 5.1(iii) of Chapter 5, whose status
is that of an output of the Ono–Sansuc identity at the point where Sha is trivial and
H1(k, X∗(T )) ∼= Z/2Z. The independent function of the archive with respect to τ is
an analytic consistency check: the closed form of L(1, χK/k), the class number, and
the discriminant enter the volume channel of Chapter 3 through the relation ζK(s) =
ζk(s) · L(s, χK/k), consistent with the analytic expectation τ = 2. The boundaries of
this consistency check are as follows. This chapter does not independently assemble
the Tamagawa volume; the complete computation of the product of local measures, the
convergence factors, and the residues belongs to the skeleton of Chapter 7; hence this
chapter is not an independent proof of τ. Any statement such as the archive independently
computes τ = 2” or the three-field archive proves τ = 2” exceeds the boundaries of this
chapter. The other independent function of the archive is internal: the class number
h = 2 of Q(√−5) provides a concrete environment in which the genus obstruction is
nontrivial, giving real content to the elementary path of Lemma 4.2 of Chapter 4 and to
the guard mechanism readings.
6.4 Condition completeness and verification procedure
First, N being an integer multiple of the period of the character is the premise of the
truncation bound M/(N + 1). This premise cannot be weakened to arbitrary N; if only
A(N) = 0 is known, it may also replace the period-multiple condition. If N does not
satisfy A(N) = 0, the conservative bound 2M/(N + 1) must be used. All three rows of
this chapter satisfy A(N) = 0. Second, M is the maximum absolute value of the character
partial sum A(t), not the maximum absolute value of a single character value. For χ4 and
χ5, M = 1; for χ−20, M = 4. The value of M is confirmed by item-by-item computation
of the partial sums within the period, and does not depend on floating-point estimation.
Third, floating-point readings serve only as cross-checks. The closed forms π/4, π/
√
5,
2 log((1 +
√
5)/2)/
√
5 are at the evidence level, and the floating-point computation of
partial sums is used only to verify that the closed forms and the series agree within the
truncation bound. Floating-point readings do not serve as proofs. Fourth, the verification
procedure is described by deterministic algorithms and does not depend on external code
libraries. Enumeration of reduced forms for negative discriminants: for D < 0, enumerate
b from 0 to ⌊
√︁
|D|/3⌋ with the same parity as D; set ac = (b2 − D)/4; take a to be an
integer satisfying max(|b|, 1) ≤ a ≤ √ac and dividing ac, and set c = ac/a; filter by the
boundary rules |b| ≤ a ≤ c and b ≥ 0 when |b| = a or a = c, and output the full table of
reduced forms. Reduced cycles for positive discriminants: for D > 0 nonsquare, use the
ρ-operator ρ(a, b, c) = (c, b′, a′), where b′ is the unique integer satisfying b′ ≡ −b (mod 2c)
19
and −|c| < b′ ≤ |c|, and a′ = (b′2 − D)/(4c); starting from a reduced form, iterate until
a cycle is reached, and the number of cycles gives the class number. Evaluation of the
Kronecker symbol follows a fixed order: first strip the factor 2 from the denominator
and read it off directly from the numerator modulo 8, then take the numerator modulo
the odd denominator, perform the reciprocity flip only once, and reduce to 0 or ±1
to terminate; the Euler criterion direct reading serves as an independent cross-check
channel. Partial-sum computation: accumulate χ(n)/n for n = 1 to N to obtain S(N),
while item by item accumulating χ(n) to obtain A(t) and recording M; finally check
|L(1, χ) − S(N)| ≤ M/(N + 1). Fifth, sample verification is not a decision procedure.
The archive of the three fields is an exact arithmetic record of concrete instances and does
not constitute a general decision procedure; general assertions are borne by the theorems
of Chapters 2, 4, and 5.
6.5 Assessment and risk boundaries
Content that is established includes: the discriminants, class numbers, numbers of roots
of unity, and closed forms of L(1, χ) for the three fields; the full tables of reduced forms
for D = −4 and D = −20; the reduction cycle for D = 5 and h = 1; under the premise
that N is a multiple of the period, the truncation bound M/(N + 1) holds, and all three
rows pass the check against this bound. The above are direct results of classical formulas
or exact integer enumeration. Citation-level content includes: the Leibniz formula; the
Dirichlet class number formulas in the imaginary and real quadratic cases; the Dedekind
zeta decomposition ζK = ζk · L(s, χK/k); the Ono–Sansuc identity. This chapter does not
reprove these contents but registers their positions in the archive. Risks and limitations
are as follows. First, the status of τ = 2 is that of an output of Theorem 5.1(iii) of Chapter
5, not an independent computation of the archive of this chapter; the archive provides only
analytic consistency readings. Second, the strict form of the L-value truncation bound
depends on N being an integer multiple of the period; if N is changed, the conservative
bound of 6.2 must be restated. Third, the measure conventions adopt the unified Weil–
Ono normalization of Chapter 3; changing the normalization changes the value of τ by
a constant factor, and cross-chapter comparisons are made only under this convention.
Fourth, floating-point readings serve only as cross-checks and cannot replace the closed-
form theorem. Fifth, sample verification witnesses only the arithmetic mechanism of
concrete instances and does not constitute a general decision procedure. Sixth, this
chapter does not depend on public benchmark datasets; all numerical values are records
of deterministic exact arithmetic and parameterized partial-sum computation.
7 The Ono–Sansuc Theorem for General Tori: Lit-
erature Conventions and Proof Skeleton
7.1 Theorem statement and conventions
Let k be a number field, T an algebraic torus over k, with the measure taken as the
unified Weil–Ono normalized measure of Chapter 3, τ(T ) the Tamagawa number, Sha(T )
20
the local–global kernel defined in Chapter 4, and X ∗(T ) the character lattice. The Ono–
Sansuc theorem is stated according to the literature as follows. Theorem 7.1 (Ono
1963; Sansuc 1981, literature conventions). Under the above conditions,
τ(T ) · #Sha(T ) = #H1(k, X∗(T )),
and Sha(T ) is finite, Pic(T ) ∼= H1(k, X∗(T )). Convention note one: dual formu-
lations. In the literature this identity has two dual formulations, one in terms of the
character lattice X∗ and one in terms of the cocharacter lattice X∗, connected by Pon-
tryagin duality of characters, with the same numerical value. This paper uniformly
adopts Ono’s character lattice convention X ∗. The main instance T = R1 K/kGm satisfies
X∗(T ) ∼= X∗(T ) ∼= Z−, and Z− is self-dual as a C2-module, so the two formulations coin-
cide on the main instance. For a general torus, if X ∗(T ) and X∗(T ) are not isomorphic,
the convention must be fixed before comparing across the literature; all statements of
this chapter are understood under the X∗ convention. Convention note two: scope
of the Pic isomorphism. Pic(T ) ∼= H1(k, X∗(T )) is a specialization at the torus layer.
Its derivation is as follows: take a finite Galois extension L/k splitting T ; then TL ∼= Gd m,
Pic(TL) = 0, and H1(L, X∗(T )) = H1(L,Zd) = 0; by the Hochschild–Serre exact se-
quence and comparison over the splitting field, one obtains the standard identification
of Pic(T ) with H1(k, X∗(T )). This identification depends on T being a torus, i.e., con-
nected, commutative, diagonalizable, and on X∗(T ) being a finitely generated torsion-free
Z-module. For a general connected linear algebraic group G, Pic(G) usually denotes the
ordinary Picard group, while H1(k, X∗(G)) is the Galois cohomology of the character
lattice, and the two need not be isomorphic. A typical case is that of semisimple groups:
their character lattices may be zero, so H 1(k, X∗(G)) = 0, while the ordinary Pic(G)
may be nontrivial; for example, the character lattice of PGLn is 0, while Pic(PGLn) is
nontrivial. Hence the torus-layer isomorphism Pic ∼= H1 cannot be transferred to general
connected linear groups. Convention note three: the general Sansuc formula.
Sansuc, under suitable connected linear algebraic group conditions, gives
τ(G) = #Pic(G)/#Sha(G),
where #Pic(G) is the count of the ordinary Picard group and #Sha(G) is the count of
the corresponding local–global kernel. At the torus layer, since Pic(T ) ∼= H1(k, X∗(T )),
this formula agrees with the identity of Theorem 7.1: τ(T ) · #Sha(T ) = #Pic(T ) =
#H1(k, X∗(T )). At the general group layer, #Pic(G) in the Sansuc formula cannot be
replaced by #H1(k, X∗(G)) without proof; the equality of the two holds only at the torus
layer or under other conditions ensuring an isomorphism. This chapter, for general groups,
only cites the literature conventions and does not develop their definitions and proofs, nor
does it claim that the torus-layer isomorphism holds for general groups. Convention
note four: measure and finiteness. The value of τ(T ) depends on the Weil–Ono
normalization; changing the normalization changes τ(T ) by a constant factor, and the
numerical form of the identity changes accordingly. The finiteness of Sha(T ) is borne by
Poitou–Tate duality and belongs to citation-level content. The character lattice of the
main instance T = R1 K/kGm is Z−, which contains no trivial component, and L(s, χT ) is
finite and nonzero at s = 1, so the convergence factor conventions of Chapter 3 apply.
21
7.2 Proof skeleton and dependency map
The following six steps are a positioning device, not a proof in this chapter. Each step
annotates its premises, dependencies, and boundaries, to explain on which classical ma-
chines the proof burden of Theorem 7.1 is distributed.
Self-contained input A: Sha(T )
is trivial, so #Sha(T ) = 1
Self-contained input B:
H1(k, X∗(T )) ∼= Z/2Z, so
#H1 = 2
Citation-level theorem:
Ono–Sansuc identity τ(T ) ·
#Sha(T ) = #H1(k, X∗(T ))
Identity output: substitute the
two inputs to obtain τ(T ) = 2
Cross-check layer (not evidence): the three-field numerical archive pro-
vides consistency readings for the analytic volume channel, but does not
independently compute τ(T )
Legend: green = self-contained proofs; blue = cited theorem input; orange = identity output;
gray = cross-check-level numerical readings.
Figure 2: Dependency stratification for the quadratic norm-one torus instance.
Step one: construction of the Tamagawa measure and finiteness of volume.
Premises: k is a number field, T is an algebraic torus. Content: local measures are induced
at each place by Weil’s canonical differential forms and Ono’s normalized valuations, and
the restricted product is taken; convergence factors are taken as local factors of the type
Lv(1, χT )−1; one proves that T (A)/T (k) has finite volume under the normalized measure.
Dependencies: Weil’s product structure of adele volumes and the finiteness of Tamagawa
measures. Boundary: the number field framework cannot be weakened to a general field;
the torus layer cannot be weakened to a general connected linear group. This step is
a prerequisite for the well-definedness of τ(T ), not an omissible decorative condition.
Step two: Poisson summation on adele groups. Premises: the measure of step
one has been fixed. Content: apply Poisson summation to suitable test functions on
T (A), obtaining an equality between volumes and residues of L-functions, i.e., the form
of Ono’s lemma. Dependencies: Fourier analysis on locally compact abelian groups, the
choice of self-dual measures, and the normalization of convergence factors. Boundary:
the measure normalization must agree with step one; if the normalization is changed,
constant factors appear in the equality and must be readjusted in subsequent steps. This
step gives the connection between the analytic side and the volume side. Step three:
Nakayama–Tate local and global duality. Premises: number field, finitely generated
torsion-free character lattice, and the applicability conditions of Poitou–Tate duality.
Content: connect the L-residues of step two to Tate cohomology groups, in particular
the local–global relations of ˆH0 and ˆH1. Dependencies: Tate duality and the Poitou–
Tate nine-term sequence. Boundary: the finiteness of Sha(T ) enters here; if the module
contains a trivial component or is not finitely generated, the dual form must be treated
22
separately. The main instance Z− of this paper satisfies the finitely generated torsion-free
conditions. Step four: snake lemma on the nine-term diagram. Premises: the
dual sequence of step three has been established. Content: apply the snake lemma to the
nine-term diagram to give the precise entry position of Sha(T ) in the volume transmission;
Sha(T ) appears as the kernel of the local–global map. Dependencies: the snake lemma of
homological algebra and exact sequences. Boundary: this step gives only the structural
position and does not provide a mechanism for the triviality of Sha; the triviality of Sha
is borne by Lemma 4.2 of Chapter 4 or the Hasse norm theorem. Step five: norm
index relations of class field theory. Premises: the class field theory machinery over
general cyclic extensions or general number fields. Content: handle the infinite place
quotients and the readjustment of convergence factors, so that the common factors in
the volume transmission formula cancel. Dependencies: the norm index theorem of class
field theory, with literature conventions as comprehensively stated in Cassels–Fr¨ohlich.
Boundary: the quadratic case can bypass this step by the ternary Hasse–Minkowski path,
but the general case cannot; step five of the skeleton of this chapter belongs to the citation
layer, not to the elementary layer. Step six: synthesis and cancellation of common
factors. Premises: the normalizations of the first five steps are consistent. Content:
synthesize the equalities on the volume side, the L-residue side, and the cohomological
side, cancel the common factors, and obtain
τ(T ) · #Sha(T ) = #H1(k, X∗(T )).
Boundary: the synthesis gives only the structural source of the identity; it does not prove
the triviality of Sha(T ), nor does it provide an independent computation of τ(T ). The
proof burden of Theorem 7.1 is borne by the classical machines of the first five steps,
and this chapter registers only their positions. The reading of the dependency map is as
follows. The left-hand side τ(T ) of Theorem 7.1 depends on the measure of step one and
the Poisson summation of step two; #Sha(T ) depends on the dual structures of steps
three and four; the right-hand side #H1(k, X∗(T )) is the cohomological count of a finite
group module, given self-containedly in the main instance by Lemma 2.2 of Chapter 2.
The validity of the identity depends on the synthesis of the six steps, not on any single
numerical reading. The self-containedness of Theorem 5.1 of Chapter 5 lies outside the
skeleton: it proves self-containedly only the triviality of Sha and H 1 ∼= Z/2Z, and τ = 2
is registered as an identity output and does not enter the proof burden of the skeleton.
7.3 Condition completeness and boundaries
First, k being a number field cannot be weakened. The adele ring, Poitou–Tate duality,
and the finiteness of Tamagawa volumes are all stated within the number field framework;
in the function field case the forms of the measures and of the finiteness of class groups
differ, and the conventions of this chapter do not apply. Second, T being an algebraic
torus cannot be weakened to a general connected linear group. Pic(T ) ∼= H1(k, X∗(T )) is
a torus-layer identification; for general groups there is no universal isomorphism between
the ordinary Picard group and the cohomology of the character lattice. The general San-
suc formula holds under suitable conditions, but its #Pic(G) and #H 1(k, X∗(G)) cannot
be equated by default. This chapter, for general groups, only cites the literature conven-
tions and does not transfer the torus-layer isomorphism. Third, the Weil–Ono measure
normalization cannot be omitted. If the normalization is not fixed, τ(T ) is defined only
up to a constant factor, and the numerical form of the identity loses meaning; steps two
23
and five of the six-step skeleton in particular depend on consistent normalization. Fourth,
the finiteness of Sha(T ) cannot be derived in this chapter and can only cite Poitou–Tate
duality. This citation is a prerequisite for the counts on both sides of the identity; if Sha is
not finite, the counting form must be stated separately. Fifth, the dual formulation must
be fixed. The two formulations X∗ and X∗ have the same numerical value, but their signs
and directions of action differ; if they are mixed when comparing across the literature,
the directions of the Pic isomorphism and of the identity may be misaligned. The main
instance Z− is self-dual, so the two formulations coincide; for a general torus they do
not automatically coincide. Sixth, the six-step skeleton is not a proof. Each step of the
skeleton depends on classical machines, and the complete content of steps two, four, and
five each requires independent space; this chapter gives only positioning and dependency
annotations. Treating the skeleton as a proof, or replacing the self-contained argument of
Chapter 5 by the skeleton, exceeds the boundaries of this chapter. The weakenable points
are as follows: the quadratic extension hypothesis of the main instance is used only for
the self-contained inputs of Chapter 5; Theorem 7.1 as a literature convention holds for
tori over general number fields. The proof of the Pic isomorphism does not depend on
k = Q; any number field admits a finite Galois splitting field. The non-weakenable points
are as follows: the number field framework, the torus layer, the Weil–Ono normalization,
the citation of the finiteness of Sha, the fixing of the dual convention, and the consistency
of the six-step synthesis are all indispensable conditions of the respective statements.
7.4 Assessment and risk boundaries
Content that is established includes: the statement of Theorem 7.1 as the Ono–Sansuc
literature convention; the standard identification Pic(T ) ∼= H1(k, X∗(T )) at the torus
layer; the self-duality X∗(T ) ∼= X∗(T ) ∼= Z− in the main instance T = R1 K/kGm; the
consistency between the torus-layer Sansuc formula and the Ono–Sansuc identity; and
the form of the counterexample showing that the torus-layer Pic isomorphism cannot be
transferred to general connected linear groups. The above are direct uses of definitions,
standard identifications, or literature conventions. Citation-level content includes: Weil’s
measure and finiteness of volume; Ono’s Poisson summation lemma; Nakayama–Tate
local–global duality and Poitou–Tate finiteness; the norm index relations of class field
theory; the validity of the general Sansuc formula under connected linear algebraic group
conditions. This chapter does not reprove these contents but registers their positions in
the skeleton. Risks and limitations are as follows. First, the skeleton is not a proof; the
proof burden of Theorem 7.1 lies in the six classical machines, and this chapter provides
only the dependency map. Second, the scope of the Pic isomorphism is strictly limited
to the torus layer; for general connected linear groups the ordinary Picard group and
H1(k, X∗(G)) may differ, and the torus-layer conclusion cannot be extrapolated. Third,
#Pic(G) and #H1(k, X∗(G)) in the general Sansuc formula cannot be equated by default;
if the identity is to be used at the general group layer, the corresponding isomorphism
must be proved separately or the applicable conditions explicitly cited. Fourth, changing
the measure normalization changes τ by a constant factor, and cross-chapter numerical
comparisons must be made under the unified conventions of Chapter 3. Fifth, the finite-
ness of Sha depends on Poitou–Tate duality; this chapter does not provide an independent
proof. Sixth, the dual formulations X∗ and X∗ coincide on the main instance but must
be fixed for a general torus; mixing them leads to sign and direction errors. Seventh,
this chapter does not depend on public benchmark datasets; all content is theoretical
24
derivation and positioning of literature conventions, involving no sample verification or
numerical evidence.
8 Negative Assets and Boundary Declarations
This chapter registers the negative assets of the whole paper. By negative assets are
meant those structural declarations that limit the scope of claims, mark dependency
levels, and exclude over-extrapolation. They are not auxiliary remarks but part of the
argument boundaries of the whole paper. The following five assets correspond respectively
to the boundary of the elementary path, the evidence level of floating-point readings, the
boundary of sample verification, the functional boundary of the identity, and the output
status of τ(T ). Asset N-B1 (boundary of the elementary path). The general form
of the Hasse norm theorem depends on class field theory. The elementary path of this
paper is the ternary Hasse–Minkowski argument, valid only in the quadratic extension
case. In the quadratic case the triviality of Sha(T ) is proved self-containedly by Lemma
4.2 of Chapter 4; in general cyclic extensions of degree n the triviality of Sha(T ) is borne
by the Hasse norm theorem, belongs to the class field theory layer, and cannot be replaced
by the ternary-form path. The triviality of Sha for cyclic extensions of odd degree cannot
be closed by the methods of the elementary layer of this paper. This boundary is a
proved boundary, not a conjecture to be verified. Asset N-B2 (evidence level of
floating-point readings). All floating-point readings in the machine checks and the
numerical archive are at the cross-check level. The evidence level is the classical closed-
form theorem, including the Leibniz formula, the Dirichlet class number formulas in the
imaginary and real quadratic cases, and the Dedekind zeta decomposition. Any statement
using floating-point readings as proof is invalid. Floating-point readings are used only to
confirm that the closed forms and the partial-sum series point to the same object within
the truncation bound, and are not used to bear the proof burden of theorems. This
asset is a declaration-level asset. Asset N-B3 (sample boundary of the mechanism
witness). The local–global verification over sample primes witnesses the operation of the
guard mechanism and does not constitute a general decision procedure. General assertions
beyond the samples are borne by the ternary-form argument of Lemma 4.2 of Chapter 4,
not by sample counting. The modulo-residue condition at the ramified prime assumes,
in the samples, the guard function of eliminating genus obstructions, but the universality
of this function comes from the local–global theorem, not from sample enumeration.
This asset is a declaration-level asset. Asset N-B4 (the identity does not produce
triviality). The Ono–Sansuc identity measures the defect but provides no mechanism
for the defect to vanish. The entire proof burden for the triviality of Sha(T ) is borne by
Lemma 4.2 of Chapter 4 or the Hasse norm theorem; the identity only performs numerical
output. One cannot infer the triviality of Sha(T ) from the numerical output of τ(T ), nor
combine the identity with numerical readings into a circular argument for the triviality
of Sha. This asset is a declaration-level asset. Asset N-B5 (output status of τ(T )).
What this paper proves self-containedly is that, in the quadratic norm-one torus case,
Sha(T ) is the trivial group and #Sha(T ) = 1, and that H 1(k, X∗(T )) ∼= Z/2Z. τ(T ) = 2
is output by the Ono–Sansuc identity at #Sha(T ) = 1 and #H 1(k, X∗(T )) = 2, not an
independent proof of τ(T ) in this paper. The three-field archive of Chapter 6 provides
25
analytic consistency readings and does not constitute an independent computation of
τ(T ). Any statement such as this paper independently proves τ(T ) = 2,” the three-field
archive independently computes τ(T ),” or “the three inputs are completely independent”
is invalid. This asset is a registration-level asset. The common function of the above
five assets is to prevent three types of overreach. The first type is treating citation-level
content as self-contained proof, for example treating the Hasse norm theorem or the
Ono–Sansuc identity as content already proved in this paper. The second type is treating
cross-check-level readings as evidence-level theorems, for example replacing a closed-form
proof by a floating-point partial sum. The third type is treating sample verification as a
general decision procedure, for example replacing the local–global theorem by finite prime
samples. All three types of overreach would invalidate the dependency stratification of
the whole paper, and are therefore explicitly excluded in this chapter. The boundaries
that are established include: the ternary-form path for the triviality of Sha(T ) in the
quadratic case; the finite group cohomology computation H 1(k, X∗(T )) ∼= Z/2Z; the
output status of τ(T ) = 2 under the Ono–Sansuc identity; and the analytic consistency
reading status of the three-field archive. Citation-level content includes: the ternary
Hasse–Minkowski theorem; the Hasse norm theorem for the general cyclic case; the Ono–
Sansuc identity; Poitou–Tate finiteness; the norm index relations of class field theory.
Overclaims that do not hold include: inferring the triviality of Sha from the identity;
replacing a general proof by sample verification; replacing the closed-form theorem by
floating-point readings; replacing an independent computation by the output τ(T ); and
transferring the torus-layer Pic isomorphism to general connected linear groups. Risks
and limitations include: the value of τ(T ) depends on the unified measure conventions of
Chapter 3; the triviality of Sha in the general cyclic case depends on class field theory;
in noncyclic extensions Sha may be nontrivial, and τ(T ) is not equal to the extension
degree; sample verification covers only concrete instances, not the general case.
9 Conclusion and Open Problems
9.1 Conclusion
This paper gives a stratified instantiation of the Tamagawa number–defect identity for
quadratic norm-one tori. Let k be a number field, K/k a quadratic extension, and
T = R1 K/kGm the norm-one torus. The conclusions are stated in three layers. The
first layer, the self-contained proof part. Sha(T ) is the trivial group and #Sha(T ) = 1,
proved self-containedly by the ternary Hasse–Minkowski path of Lemma 4.2 of Chapter
4; H1(k, X∗(T )) ∼= Z/2Z, given self-containedly by the exact computation of cohomology
of the character lattice in Lemma 2.2 of Chapter 2. The proof mechanisms of the two
inputs are independent of each other: the former belongs to the arithmetic of quadratic
forms, the latter to finite group cohomology. This layer does not touch the full class field
theory machinery. The second layer, the identity output part. τ(T ) = 2 is output by the
Ono–Sansuc identity
τ(T ) · #Sha(T ) = #H1(k, X∗(T ))
at the two inputs of the first layer. This output is not an independent proof of τ(T ); the
26
three-field archive of Chapter 6 provides analytic consistency readings and does not con-
stitute an independent computation of τ(T ). The numerical status of τ(T ) is that of an
identity output, depending on the unified Weil–Ono measure normalization of Chapter 3.
The third layer, the general theorem and proposition-level statements. The Ono–Sansuc
theorem for general tori is stated according to the literature, with a six-step proof skele-
ton registering its dependency positions; the skeleton is not a proof, and the proof burden
is borne by the six steps of Weil measures, Poisson summation, Nakayama–Tate duality,
the snake lemma, the norm index relations of class field theory, and synthesis. The corre-
sponding statement for cyclic extensions of degree n is registered as proposition-level con-
tent: the triviality of Sha(T ) is borne by the Hasse norm theorem and belongs to the class
field theory layer; H1(G, X∗(T )) ∼= Z/nZ is given self-containedly by the augmentation
exact sequence and the standard Tate cohomology computation, whose weakenable limit
is the commutativity hypothesis: the same computation gives #H 1(G, X∗(T )) = |Gab|
for arbitrary finite Galois extensions, equal to |G| only in the abelian case; τ(T ) = n
is an Ono–Sansuc identity output. The three items have different condition depths and
cannot substitute for one another. The three-field numerical archive provides an ana-
lytic consistency check. The discriminants, class numbers, numbers of roots of unity, and
closed forms of L(1, χ) for Q(i), Q(√−5), Q( √ 5) are given by exact integer enumeration
and classical formulas; the partial-sum readings of L-values are cross-checked against the
closed forms within the strict truncation bound M/(N +1). The independent function of
the archive is internal: the class number 2 of Q(√−5) provides a concrete environment in
which the genus obstruction is nontrivial, giving real content to the quadratic-form path
and the guard mechanism readings. The archive does not constitute an independent com-
putation of τ(T ), nor a claim that “the three inputs are completely independent.” The
claim ceiling of the conclusions is as follows. What this paper proves self-containedly
is the triviality of Sha(T ) and H1(k, X∗(T )) ∼= Z/2Z in the quadratic case, together
with the abelianized count #H1(G, X∗(T )) = |Gab| for arbitrary finite Galois extensions;
τ(T ) = 2 is an identity output; the general theorem is a literature convention and skeleton
positioning; the triviality of Sha for cyclic extensions of degree n depends on class field
theory; the numerical archive is a cross-check-level analytic consistency reading. State-
ments beyond this ceiling, such as this paper independently proves τ(T ) = 2,” the archive
independently computes τ(T ),” or “sample verification proves the triviality of Sha,” are
all outside the scope of the conclusions of this paper.
9.2 Open problems
First, knots of non-Galois extensions. A Galois cubic extension has group order 3,
hence is necessarily cyclic, and by the Hasse norm theorem its Sha is trivial, so it does
not constitute a source of nontrivial knots. The objects that can have nontrivial knot
groups are non-Galois cubic extensions: the group of their Galois closure is S3, and the
Sha(T ) of the norm-one torus may be nontrivial; the minimal-discriminant instance with
#Sha(T ) > 1 and the corresponding shift of τ(T ) have not yet been computed. The
restart condition for this problem is: complete the exact computation of the knot group
over a concrete number field and substitute it into the Ono–Sansuc identity to check the
numerical form of τ(T ). This problem does not belong to the elementary layer of this
paper, because the Sha of a non-Galois extension can be borne neither by the ternary-
form path nor directly by the Hasse norm theorem. Second, the function field form.
In positive characteristic the forms of Tamagawa measures and of the finiteness of class
27
groups differ from the number field case, and the function field version of the Ono–
Sansuc identity is nontrivial and has not yet been constructed. The restart condition
is: give a statement of the identity for tori over function fields, clarify the measure
normalization and the replacement conditions for the finiteness of Sha, and complete
an exact computation for a constant field instance. This problem cannot be directly
extrapolated from the number field conventions of this paper. Third, expansion of the
archive. The expansion of the three-field archive to a full table of small discriminants, for
example the full table of quadratic fields with |D| ≤ 100, including exact computation of
regulators in the real quadratic case, has not yet been carried out. The restart condition
is: complete new deterministic exact integer machine-check entries and register the cross-
check readings under the truncation bound conventions of Chapter 6. This expansion
only increases sample coverage and does not change the dependency stratification of the
general theorem. Fourth, explicit incarnation of duality. The explicit computation
of Poitou–Tate duality on quadratic norm-one tori, i.e., the identification of Sha(T ) with
its dual, has not yet been written out. In the computation the dual formulations X ∗ and
X∗ must be fixed according to the conventions of Chapter 7; the main instance Z− is self-
dual and the two formulations coincide, but for a general torus they do not automatically
coincide. The restart condition is: complete the explicit computation and carry out
an exact machine-check verification. The long-term direction is a restatement of
the defect identity at the level of derived categories. This direction is currently
undefined under the present framework, because one must first fix the derived cohomology
conventions at the torus layer, the measure normalization, and the derived counterpart
of the finiteness of Sha; before these foundations are established, no concrete conjecture
is proposed.
Remark
The translation of this article was done by DeepSeek, and the mathematical modeling
and the literature review of this article were assisted by DeepSeek.
References
[1] Ono, Takashi. “On the Tamagawa Number of Algebraic Tori.” Annals of Mathemat-
ics 78, no. 1 (1963): 47–73.
[2] Sansuc, Jean-Jacques. “Groupe de Brauer et arithm´etique des groupes alg´ebriques
lin´eaires sur un corps de nombres.” Journal f¨ur die reine und angewandte Mathematik
327 (1981): 12–80.
[3] Weil, Andr´e. Adeles and Algebraic Groups. Progress in Mathematics 23. Boston:
Birkh¨auser, 1982.
[4] Serre, Jean-Pierre. Cohomologie galoisienne. 5th ed. Lecture Notes in Mathematics
5. Berlin: Springer-Verlag, 1997.
28
[5] Tate, John. “Number Theoretic Background.” In Automorphic Forms, Represen-
tations and L-functions, edited by Armand Borel and William Casselman, 3–26.
Proceedings of Symposia in Pure Mathematics 33, part 2. Providence, RI: American
Mathematical Society, 1979.
[6] Cassels, John William Scott, and Albrecht Fr¨ohlich, eds. Algebraic Number Theory.
London: Academic Press, 1967.
[7] Serre, Jean-Pierre. A Course in Arithmetic. Graduate Texts in Mathematics 7. New
York: Springer-Verlag, 1973.
[8] Voskresenskii, Valentin Evgen’evich. Algebraic Groups and Their Birational Invari-
ants. Translated by Boris Kunyavski. Translations of Mathematical Monographs 179.
Providence, RI: American Mathematical Society, 1998.
[9] Davenport, Harold. Multiplicative Number Theory. 3rd ed. Revised by Hugh L. Mont-
gomery. Graduate Texts in Mathematics 74. New York: Springer-Verlag, 2000.
[10] Langlands, Robert P. “The Volume of the Fundamental Domain for Some Arith-
metical Subgroups of Chevalley Groups.” In Algebraic Groups and Discontinuous
Subgroups, 143–148. Proceedings of Symposia in Pure Mathematics 9. Providence,
RI: American Mathematical Society, 1966.
[11] Harder, G¨unter, and Mudumbai S. Narasimhan. “On the Cohomology Groups of
Moduli Spaces of Vector Bundles on Curves.” Mathematische Annalen 212 (1975):
215–248.
[12] Mazur, Barry. “Notes on ´Etale Cohomology of Number Fields.” Annales scientifiques
de l’ ´Ecole Normale Sup´erieure (4) 6, no. 4 (1973): 521–552.
[13] Milne, James S. Arithmetic Duality Theorems. Boston: Academic Press, 1986.
[14] Kottwitz, Robert E. “Tamagawa Numbers.” Annals of Mathematics (2) 127, no. 3
(1988): 629–646.
[15] Zhou, Changzheng, and Zhou Ziqing. 2026. Defect Local–Global A: Gluing Ob-
structions and Weighted Dictionaries in the Local–Global Passage. Zenodo. https:
//doi.org/10.5281/zenodo.24111065.
Appendix A: Construction Details of the Elementary
Components
This appendix collects all elementary components on which the “self-contained” claims
of the main text depend, so that self-containedness becomes an object verifiable step by
step. The correspondence of each component with the machine-check entries is noted
within the item.
29
A1 Enumeration of reduced forms for negative discriminants
Objects and reducedness conditions. A binary quadratic form f = (a, b, c) = ax2 +
bxy + cy2, with discriminant D = b2 − 4ac. This appendix deals only with primitive
positive definite forms, i.e., gcd(a, b, c) = 1, D < 0, a > 0. Call f reduced if |b| ≤ a ≤ c,
and b ≥ 0 when |b| = a or a = c. Lagrange’s theorem: every proper equivalence class
contains exactly one reduced form, so the class number h(D) equals the count of reduced
forms. This theorem is a classical result and is used directly in this appendix without
proof. Enumeration algorithm (bounded, exact integers). From |b| ≤ a ≤ c one
obtains 3a2 ≤ |D|, so it suffices to enumerate: First, b from 0 to ⌊ √︁ |D|/3⌋, taking those
with the same parity as D; Second, for each b, ac = (b2 − D)/4 is fixed; take a to be
an integer satisfying max(|b|, 1) ≤ a ≤
√︁
(b2 − D)/4 and dividing ac, set c = ac/a, and
a ≤ c holds automatically; Third, boundary rules: when b > 0, (a,−b, c) is also reduced,
unless |b| = a or a = c, in which case the negative value is excluded by the boundary
rules. Example D = −4. The upper bound for b is ⌊
√︁
4/3⌋ = 1, and the only value
with the same parity as D is b = 0. ac = 1, a = c = 1, and the boundary a = c requires
b ≥ 0, which is satisfied. Output {[1, 0, 1]}, h(−4) = 1. Example D = −20. The upper
bound for b is ⌊
√︁
20/3⌋ = 2, and the values with the same parity are b ∈ {0, 2}. For
b = 0, ac = 5, a ≤
√
5; the divisibility candidate is a = 1, giving (a, c) = (1, 5), output
[1, 0, 5]. For b = 2, ac = 6, 2 ≤ a ≤
√
6; the candidate is a = 2, giving (a, c) = (2, 3),
and the boundary |b| = a requires b ≥ 0, output [2, 2, 3]; the negative symmetric form is
excluded by the boundary rules. Output {[1, 0, 5], [2, 2, 3]}, h(−20) = 2. The latter form
is the nonprincipal genus form, the form-level incarnation of the genus obstruction of
Chapter 4. The two examples correspond to the enumeration channel of machine-check
entry MC-B2.
A2 Reduced cycle walking for indefinite forms
Objects and reducedness conditions. A primitive indefinite form with D > 0 non-
square has no unique reduced representative; the replacement structure is the cycle of
reduced forms under the ρ-operator. Call (a, b, c) reduced if |
√
D − 2|a|| < b <
√
D.
The ρ-operator. ρ(a, b, c) = (c, b′, a′), where b′ is the unique integer satisfying b′ ≡ −b
(mod 2c) and −|c| < b′ ≤ |c|, and a′ = (b′2 − D)/(4c). Well-definedness: b′2 ≡ b2 ≡ D
(mod 4c) guarantees that a′ is an integer. The set of reduced forms is closed under ρ,
and walking necessarily enters a cycle; each proper equivalence class contributes exactly
one cycle, and the class number equals the number of cycles. This structure is content
of classical reduction theory; this appendix registers only the algorithmic form. Ex-
ample D = 5.
√
5 ≈ 2.236. Starting point (1, 1,−1): |2.236 − 2| = 0.236 < 1 = b,
reduced. ρ(1, 1,−1): c = −1, b′ ≡ −1 (mod − 2) and −1 < b′ ≤ 1, giving b′ = 1;
a′ = (1 − 5)/(−4) = 1, output (−1, 1, 1). ρ(−1, 1, 1): c = 1, b′ ≡ −1 (mod 2) and
−1 < b′ ≤ 1, giving b′ = 1; a′ = (1 − 5)/4 = −1, output (1, 1,−1), returning to the
starting point. The cycle (1, 1,−1) → (−1, 1, 1) has period 2, h(5) = 1. Corresponds to
the positive discriminant channel of machine-check entry MC-B2.
A3 Computation conventions for the Kronecker symbol
Definition. Odd prime p: (a/p) = 0 if p | a; otherwise (a/p) ≡ a(p−1)/2 (mod p),
taking values ±1 (Euler criterion). (a/2) is read directly from a mod 8: a ≡ ±1 (mod 8)
gives 1, a ≡ ±3 (mod 8) gives −1. For positive odd n, the Jacobi symbol is defined via
30
the product over prime factors, and then extended to the Kronecker symbol by (a/(2k ·
m)) = (a/2)k · (a/m). Operational laws. Each of the two arguments is multiplicative;
(−1/n) = (−1)(n−1)/2, (2/n) = (−1)(n2−1)/8 (n positive odd); reciprocity law: coprime
positive odd m, n satisfy (m/n)(n/m) = (−1)((m−1)/2)((n−1)/2). Fixed evaluation order
(discipline). All splitting decisions and character evaluations in this manuscript are
carried out in the following order, and reordering is forbidden: first, strip all factors 2
from n, and read (a/2) directly from a mod 8, and before this step one must not first
take a mod n; second, take amod the odd n; third, reciprocity flips always move the
smaller odd number into the denominator position, and a flipped pair may not be flipped
again; fourth, reduce to (0/·) and (±1/·) to terminate. Worked example (−20/7).
(−20/7) = (−1/7)(22/7)(5/7) = (−1/7)(5/7) = (−1) · (5/7); by reciprocity, (5/7) =
(7/5) · (−1)2·3 = (7/5) = (2/5) = −1; combining gives (−20/7) = 1, i.e., 7 splits in
Q(√−5). Direct-reading check: −20 ≡ 1 (mod 7), (1/7) = 1, and the two paths agree.
Known defect forms at the implementation layer. The sign condition of the
reciprocity flip is misused, i.e., flipping only when (m− 1)/2 and (n− 1)/2 are both odd;
and taking a mod n before stripping the factor 2, which pollutes the values of the type
(odd/2). The only reliable interception for the two types of defects is an independent
direct-reading channel: for small odd primes use the Euler criterion, and for composite
numbers use the direct reading of the prime factorization in the Jacobi definition; the two
serve as mutual benchmarks with this implementation. All signs of MC-B2 and MC-B3
have passed through this dual channel.
A4 Two forms of the Dirichlet class number formula
Theorem (Dirichlet). Let χ be the discriminant character of the quadratic field k =
Q(
√
d), and h the class number. For imaginary quadratic d < 0, with w the number
of roots of unity: L(1, χ) = 2πh/(w
√︁
|D|). For real quadratic d > 0, with ε > 1 the
fundamental unit and regulator R = log ε: L(1, χ) = 2hR/
√
D. Substitution for the
three fields (closing verification at both ends):
Field D h w R L(1, χ) closed form Verification
Q(i) −4 1 4 — π/4 2π · 1/(4 · 2) = π/4 ✓
Q(√−5) −20 2 2 — π/ √ 5 2π·2/(2· √ 20) = π/ √ 5
✓
Q(
√
5) 5 1 2 log((1 +
√
5)/2) 2 log((1 +
√
5)/2)/
√
5 2 · 1 · log ε/
√
5 ✓
Table 2: Substitution of the three fields into the Dirichlet class number formula.
The fundamental unit of the real quadratic case, ε = (1+
√
5)/2, is determined by the
norm condition N(ε) = ε·ε′ = −1 and by minimality, with ε′ = (1− √ 5)/2 its conjugate.
A5 Precise statement of the Hasse–Minkowski ternary theorem
and completion of Lemma 4.2
Theorem (Hasse–Minkowski, ternary case). Let q be a nondegenerate ternary
quadratic form over a number field k. Then q is isotropic over k if and only if q is
isotropic over every completion kv. Positioning: Serre’s A Course in Arithmetic, Chapter
IV, §3.2, gives the theorem statement and the classical proof in the case n = 3; the core
of the proof is the product formula for the Hilbert symbol, and it invokes the Dirichlet
31
theorem on arithmetic progressions (the existence of primes in arithmetic progressions),
not the stronger prime number theorem for arithmetic progressions from analytic number
theory. The “elementary path” referred to in this paper means this classical layer, which
does not touch the full class field theory machinery, and is demarcated from the citation
layer of the skeleton of Chapter 7. Completion of the z ̸= 0 step of Lemma 4.2.
Let (x, y, z) be a nontrivial solution of x2 − dy2 = az2 with z = 0. Then x2 = dy2. If
y ̸= 0, then (x/y)2 = d, contradicting d /∈ k×2 (K = k( √ d) is a quadratic extension);
hence y = 0, and then x = 0, contradicting the nontriviality of the solution. Hence
any nontrivial solution satisfies z ̸= 0, and after clearing denominators and scaling one
obtains a solution of x2 − dy2 = a; the sentence in Lemma 4.2 that “any nontrivial
solution automatically satisfies z ̸= 0” is thereby complete. Note on the real place
condition. When d < 0, x2 + |d|y2 = a is solvable at the real place if and only if a > 0,
i.e., the sign condition. At the complexified real place, the norm map C× → R× is given
by z ↦→ |z|2, i.e., the complex modulus squared, whose image is all of the positive reals
R>0; elements inside the image receive no additional condition at this real place, while
elements outside the image (negative reals) fail at this place. At complex places, the norm
map C× × C× → C× is given by multiplication, is surjective, and imposes no condition;
complex places are recorded only in the path of Lemma 4.2 and are not used as criteria.
Appendix B: Reproducible Implementation Notes
All machine checks default to deterministic exact integer arithmetic and symbolic arith-
metic, with functions corresponding one-to-one to the notation of the main text, and
exact outputs and dependency markers registered by entry. Floating point appears only
in the cross-check channel and never serves as evidence. This appendix is a function-level
registry; key algorithm descriptions are in Appendix D, and elementary component al-
gorithms are in Appendix A. MC-B1 (cohomology of the character lattice). The
norm map and the augmentation ideal image of Z− are implemented with integer arith-
metic, and the independent cross-check channel recomputes by coordinate swapping in
the realization L = {(a,−a)} in Z2. The exact output is H1 ∼= Z/2Z (order 2), ˆH0 = 0;
the two channels agree digit by digit. Corresponds to Lemma 2.2. MC-B2 (quadratic
field archive). Bounded exact enumeration of reduced forms for negative discriminants
(algorithm in A1) and ρ-operator cycle walking for positive discriminants (operator def-
inition in A2); symbol evaluation follows the fixed order of A3 and passes through the
independent direct-reading dual channel. The exact output is discriminants −4,−20, 5,
class numbers 1, 2, 1, numbers of roots of unity 4, 2, 2; the closed forms of L(1, χ), π/4,
π/
√
5, 2 log((1 +
√
5)/2)/
√
5, are at the evidence level (theorem form in A4), and the
floating-point partial-sum readings are cross-checked only within the strict truncation
bound M/(N + 1), with M the maximum absolute value of the character partial sum
(M = 1 for χ4 and χ5, M = 4 for χ−20; per-field readings in C5). Corresponds to the
archive of Chapter 6. MC-B3 (norm form samples). The Kronecker symbol is eval-
uated in the order of A3, with the Euler criterion direct reading as mutual benchmark;
global norms are found by bounded exact search. The exact output is the digit-by-
digit equivalence of the three conditions over 43 prime samples, the global norm prime
table {29, 41, 61, 89, 101, 109, 149, 181}, the table of 11 guard-failure primes, and the in-
32
ert prime square readings; full data in C1–C3. Corresponds to the mechanism witness
of Lemma 4.2. MC-B4 (dependency marker registry). The entry-level reading
reads the three inputs of Theorem 5.1 and prints their dependency status: (i)(ii) self-
contained, (iii) an Ono–Sansuc output; the expected values are the original registration
of the dependency stratification statement, and inconsistency is judged a failure. This
entry is registration-level and makes no new computational claim. MC-B5 (group sam-
ple verification of abelianized counting). Input: the low-order finite group sample
{C2, C3, C4, V4, S3, Q8, A4}, divided by commutativity into cyclic, abelian noncyclic, and
nonabelian types, of which three groups are nonabelian. Theoretical channel: the norm-
element exact sequence 0 → Z → Z[G] → X∗(T ) → 0 and the vanishing of induced
modules give H1(G, X∗(T )) ∼= H2(G,Z) ∼= (Gab)∨. Integer channel: for each group, com-
pute the Smith normal form of the integer lattice quotient of the derived subgroup by
the main crossed homomorphism subgroup, read off the invariant factors, and compare
digit by digit with the theoretical prediction; the readings are C2 → Z/2Z, C3 → Z/3Z,
C4 → Z/4Z, V4 → Z/2Z ⊕ Z/2Z, S3 → Z/2Z, Q8 → Z/2Z ⊕ Z/2Z, A4 → Z/3Z, and all
seven groups hit. Verification criterion: divergence of the two channels is judged a failure.
Corresponds to the boundary strengthening of Proposition 5.2 of Chapter 5; algorithm
description in D5. This machine check is deterministic exact integer arithmetic, at the
same level as existing entries, recording only dependency status and not changing proof
status. Process record. During implementation the cross-check channel exposed a de-
fect in the Kronecker symbol implementation (the sign condition of the reciprocity flip
was misused, causing an erroneous reading of the symbol at an inert prime), which was
excluded in the same round using the Euler criterion direct reading as benchmark; the
ledger takes the readings after exclusion as authoritative. Also, during the preparation of
the appendix, the direct-reading channel intercepted a second type of defect (reduce first,
strip the factor 2 later,” registered as a known form in A3), excluded in the same round.
These two records conform to the discipline that independent implementations serve only
as cross-checks, not as evidence.” Reproduction procedure and environment con-
straints. Read the entry number and input; run the corresponding function and record
the exact output; compare digit by digit with the expected values of the machine-check
ledger; record the pass/fail status. Sources of randomness: none, all is deterministic exact
arithmetic. Environment: Python 3.12 and mpmath; exact integers and symbols are the
default, floating point appears only in the cross-check channel, and floating-point readings
never serve as evidence (asset N-B2). Discipline clause. One must not alter expected
values to accommodate outputs; if an output is inconsistent with the expectation, the
whole entry is withdrawn and rechecked, with no local patching. Dual registration
convention for notation. Whenever Sha is involved, group-level assertions are written
Sha(T ) is the trivial group” and count assertions are written #Sha(T ) = 1,” and script
outputs and expected values are registered under this dual convention; the identity is uni-
formly written τ(T ) · #Sha(T ) = #H1(k, X∗(T )). Overall judgment. All five entries
pass; the L-value readings of MC-B2 are at the cross-check level (the evidence level being
the classical closed-form theorem), MC-B3 is a mechanism witness rather than a gen-
eral decision procedure, MC-B4 is a dependency marker registry, and MC-B5 is a group
sample dual-channel verification. All key numerical values are exact integers, rational
numbers, or classical closed forms.
33
Appendix C: Full Numerical Archive Tables
C1 Full table of the three norm-form conditions (43 primes, 7 ≤
p ≤ 199, p /∈ {2, 5})
The three conditions: splitting (−20/p) = 1; the 5-adic local norm condition p mod 5 ∈
{1, 4}; global norm ∃x, y ≥ 0 : x2+5y2 = p. The equivalence (splitting ∧ 5-adic condition)
⇐⇒ global norm holds digit by digit on all 43 samples.
p (−20/p) p mod 5 5-adic condition Global norm (x, y) Classification
7 1 2 fails — split, guard failure
11 −1 1 satisfied — inert
13 −1 3 fails — inert
17 −1 2 fails — inert
19 −1 4 satisfied — inert
23 1 3 fails — split, guard failure
29 1 4 satisfied (3, 2) principal genus, global norm
31 −1 1 satisfied — inert
37 −1 2 fails — inert
41 1 1 satisfied (6, 1) principal genus, global norm
43 1 3 fails — split, guard failure
47 1 2 fails — split, guard failure
53 −1 3 fails — inert
59 −1 4 satisfied — inert
61 1 1 satisfied (4, 3) principal genus, global norm
67 1 2 fails — split, guard failure
71 −1 1 satisfied — inert
73 −1 3 fails — inert
79 −1 4 satisfied — inert
83 1 3 fails — split, guard failure
89 1 4 satisfied (3, 4) principal genus, global norm
97 −1 2 fails — inert
101 1 1 satisfied (9, 2) principal genus, global norm
103 1 3 fails — split, guard failure
107 1 2 fails — split, guard failure
109 1 4 satisfied (8, 3) principal genus, global norm
113 −1 3 fails — inert
127 1 2 fails — split, guard failure
131 −1 1 satisfied — inert
137 −1 2 fails — inert
139 −1 4 satisfied — inert
149 1 4 satisfied (12, 1) principal genus, global norm
151 −1 1 satisfied — inert
157 −1 2 fails — inert
163 1 3 fails — split, guard failure
167 1 2 fails — split, guard failure
173 −1 3 fails — inert
179 −1 4 satisfied — inert
181 1 1 satisfied (1, 6) principal genus, global norm
191 −1 1 satisfied — inert
193 −1 3 fails — inert
197 −1 2 fails — inert
199 −1 4 satisfied — inert
Table 3: Norm-form three-condition table over 43 primes.
Statistics: principal genus, global norm, 8; split, guard failure, 11; inert, 24.
34
C2 Table of guard-failure primes
The 11 split but nonprincipal-genus primes satisfy all conditions at the splitting place
and at the infinite place, and all fail at the ramified prime 5: the unit part of the norm
must be a quadratic residue modulo 5, while these primes are 2 or 3 modulo 5.
p p mod 20 Failure place
7 7 5-adic place
23 3 5-adic place
43 3 5-adic place
47 7 5-adic place
67 7 5-adic place
83 3 5-adic place
103 3 5-adic place
107 7 5-adic place
127 7 5-adic place
163 3 5-adic place
167 7 5-adic place
Table 4: The 11 split but nonprincipal-genus primes, all failing at the ramified prime.
The residue classes p mod 20 ∈ {3, 7} are exactly those that split ((−20/p) = 1 and
p ≡ 3 mod 4 force (p/5) = −1) but are nonprincipal, consistent with the two-genus
structure of genus theory.
C3 Inert prime square readings
An inert prime p fails at its own place because of odd valuation and hence does not enter
the global norm; its square becomes a global norm because the ideal (p)2 is principal,
with form representation (x, y) = (p, 0). Four examples:
p p2 (x, y) Basis
11 121 (11, 0) (11) inert, (11)2 principal
13 169 (13, 0) (13) inert, (13)2 principal
17 289 (17, 0) (17) inert, (17)2 principal
19 361 (19, 0) (19) inert, (19)2 principal
Table 5: Square representations of the first four inert primes.
C4 Full record of reduced forms and reduction cycles
D = −4: full table of reduced forms {[1, 0, 1]}, h = 1; enumeration steps in the A1
example. D = −20: full table of reduced forms {[1, 0, 5], [2, 2, 3]}, h = 2; [2, 2, 3] is the
nonprincipal genus form; enumeration steps in the A1 example. D = 5: reduction cycle
(1, 1,−1) → (−1, 1, 1) → (1, 1,−1), period 2, h = 1; step-by-step ρ-walking in the A2
example.
C5 Cross-check readings of L(1, χ)
The readings are at the cross-check level, and the evidence level is the closed-form theorem
(asset N-B2). The truncation bound takes the strict form M/(N + 1): with S(N) =∑︁
n≤N χ(n)/n and M the maximum absolute value of the character partial sum A(t) =∑︁
n≤t χ(n), one has |L(1, χ) − S(N)| ≤ M/(N + 1). When M = 1 this degenerates to
35
the common bound 1/(N + 1) (χ4, χ5); for χ−20, M = 4, and the strict form must be
used. In the table N is taken to be an integer multiple of the period of the corresponding
character, so A(N) = 0, and the above bound applies.
Field D M N Reading diff.
|L − S(N)|
Truncation bound
M/(N + 1)
Judgment
Q(i) −4 1 2 × 105 2.5 × 10−6 5.0 × 10−6 pass
Q(√−5) −20 4 2 × 105 1.0 × 10−5 2.0 × 10−5 pass
Q(
√
5) 5 1 4 × 105 2.5 × 10−12 2.5 × 10−6 pass
Table 6: Cross-check readings of L(1, χ) against the strict truncation bound.
The relation between the three rows of readings and the leading tail term is faithfully
registered: the readings of χ4 and χ−20 (2.5 × 10−6 ≈ 1/(2N), 1.0 × 10−5 ≈ 2/N) are of
the same order as the uncancelled leading term; only the reading of χ5 (2.5 × 10−12, of
order N −2) exhibits the cancellation acceleration of truncation at a period point. This is
a record of the reading forms and does not constitute a claim of an acceleration method;
the judgment depends only on the bound, not on the smallness of the readings. The
verification of the closed-form values against both ends of the class number formula is in
the table of A4.
Appendix D: Key Algorithm Descriptions and Verifi-
cation Procedures
This appendix replaces concrete code implementations with algorithm descriptions, giving
reproducible computation flows and verification criteria. All algorithms use deterministic
exact integer arithmetic; floating point is used only in the cross-check channel and does
not serve as evidence.
D1 MC-B1 character lattice cohomology algorithm
Input: the abstract C2-module Z−, σ(a) = −a. Compute the norm map N(a) = a +
(−a) = 0, giving ker N = Z−; compute (1 − σ)(a) = a − (−a) = 2a, giving (1 −
σ)Z− = 2Z−; output H1 = Z−/2Z− ∼= Z/2Z, order 2; compute ˆH0 = M G/NM, where
M G = {a : −a = a} = 0, hence ˆH0 = 0. Independent cross-check channel: take
L = {(a,−a)} in Z2, let σ swap the two coordinates, and verify N(a,−a) = (0, 0) and
(1 − σ)(a,−a) = (2a,−2a), agreeing digit by digit with the main channel. Verification
criteria: the order of H1 is 2, ˆH0 is 0, and the two channels agree.
D2 MC-B2 quadratic field archive algorithm
Input: D = −4,−20, 5. Class number channel: for D < 0 execute the bounded reduced-
form enumeration of A1 and output the count of reduced forms; for D > 0 execute the
ρ-operator cycle walking of A2, starting from a reduced form and iterating until repe-
tition, with the number of cycles giving the class number. Symbol channel: compute
the Kronecker symbol in the fixed order of A3, with the Euler criterion direct reading as
36
independent cross-check; divergence of the two channels is judged a failure. L-value chan-
nel: compute the closed form by the formula of A4 as the evidence level; accumulate the
partial sum S(N) = ∑︁ n≤N χ(n)/n exactly item by item, while recording the maximum
absolute value M of A(t) = ∑︁ n≤t χ(n); take N to be an integer multiple of the period of
the character, and check |L(1, χ) − S(N)| ≤ M/(N + 1). Verification criteria: discrimi-
nants −4,−20, 5 correspond to class numbers 1, 2, 1 and numbers of roots of unity 4, 2, 2;
closed forms π/4, π/
√
5, 2 log((1 +
√
5)/2)/
√
5; all three rows pass the strict truncation
bound.
D3 MC-B3 norm form sample algorithm
Input: all 43 primes 7 ≤ p ≤ 199 with p /∈ {2, 5}. For each p compute the three conditions:
the splitting condition (−20/p) = 1; the 5-adic local norm condition p mod 5 ∈ {1, 4};
the global norm condition, by bounded exact search over y from 0 to ⌊
√︁
p/5⌋, checking
whether p − 5y2 is a perfect square and, if so, outputting (x, y). Verification criteria: for
all 43 samples, (splitting ∧ 5-adic condition) ⇐⇒ (global norm exists) holds digit by digit;
the global norm prime table is {29, 41, 61, 89, 101, 109, 149, 181}; the guard-failure prime
table is {7, 23, 43, 47, 67, 83, 103, 107, 127, 163, 167}; the inert prime count is 24, and the
form representations of the first four inert prime squares are checked to be (p, 0). The
Kronecker symbol is executed through the dual channel of A3, and divergence is judged
a failure.
D4 MC-B4 dependency marker registry algorithm
Input: the three inputs (i)(ii)(iii) of Theorem 5.1. Registered content: (i) Sha(T ) is the
trivial group (#Sha(T ) = 1), dependency status self-contained, proof path the ternary
Hasse–Minkowski path of Lemma 4.2, mechanism witness MC-B3; (ii) H 1(k, X∗(T )) ∼=
Z/2Z, dependency status self-contained, proof path Lemma 2.2, machine check MC-B1;
(iii) τ(T ) = 2, dependency status Ono–Sansuc output (not an independent proof), proof
path the identity τ(T ) · #Sha(T ) = #H1(k, X∗(T )) with (i)(ii) substituted, analytic
consistency the archive of Chapter 6 (cross-check level, asset N-B5). Verification crite-
rion: read the dependency status item by item and compare with the registered original
text; inconsistency is judged a failure; this entry is registration-level and makes no new
computational claim.
D5 MC-B5 abelianized counting group sample algorithm
Input: the group sample {C2, C3, C4, V4, S3, Q8, A4}, each group given by generators and
relations. Theoretical channel: for each group write the norm-element exact sequence
0 → Z → Z[G] → X∗(T ) → 0, where the first arrow is 1 ↦→ ∑︁ g∈G g and the cokernel is
X∗(T ). Since Z[G] is an induced module, Hi(G,Z[G]) = 0 for i ≥ 1, and the long exact
sequence gives H1(G, X∗(T )) ∼= H2(G,Z); then by the standard identification H2(G,Z) ∼=
Hom(G,Q/Z) ∼= (Gab)∨, read off the theoretical prediction. Integer channel: for each
group construct the main crossed homomorphism subgroup (the image of the norm map)
and the derived subgroup lattice, compute the Smith normal form of their quotient lattice,
read off the invariant factors, and compare digit by digit with the theoretical prediction.
Verification criteria: the seven readings C2 → Z/2Z, C3 → Z/3Z, C4 → Z/4Z, V4 →
Z/2Z ⊕ Z/2Z, S3 → Z/2Z, Q8 → Z/2Z ⊕ Z/2Z, A4 → Z/3Z all hit; divergence of the
37
theoretical channel and the integer channel is judged a failure. Corresponds to entry
MC-B5 of Appendix B.
38