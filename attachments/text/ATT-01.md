Defect Local–Global A: Gluing Obstructions and Weighted
Dictionaries in the Local–Global Passage
Zhou Changzheng, Zhou Ziqing
Email: ziqing-zhou@outlook.com
November 10, 2026
Abstract
The local–global principle exhibits two failure modes of different nature in descent theory
and arithmetic geometry: the first is distortion, where local objects exist and the descent
data are effective, but the global object is distorted relative to the local data; the second is
absence, where the local objects themselves may fail to exist, and the absence of the global
object is measured by a second-order obstruction or by the kernel of the local–global map.
This paper establishes an exact counting identity on the finite groupoid layer: the groupoid
cardinality in the isomorphism-class sense equals a function of the local data, the coarse count
equals the cardinality of first-order non-abelian cohomology, and the ratio of the two—the
defect factor—is completely determined by the moment family of the conjugacy-class-size
list. This closed form shows that, on the first-order working layer, the defect factor measures
the deviation of the counting prediction caused by nontriviality of automorphisms, and not
the absence of objects. On the arithmetic side, the Ono–Sansuc formula is positioned as
a proven instance of the same skeleton at the measure-theoretic endpoint, where a Sha-
type kernel carries the failure semantics of the existence layer. Exact enumeration over four
families of finite groups and closed-form reconciliation close all inputs via two independent
routes, and yield the complete shape of the spectrum: endpoints, monotonicity, and limit are
read directly from the conjugacy-class-size distribution. The realization problem for fusion
systems on the group-theoretic side is registered as a conditional framework; its defect index
is computable at the toy layer, but the category-level construction of the realization functor
remains an open debt.
Keywords: local–global principle; descent theory; non-abelian cohomology; defect factor;
conjugacy-class-size distribution; Tamagawa number; fusion systems
1 Introduction
The local–global principle asserts that the information of a global object can be reconstructed
from its local realizations. The failure of this principle is not a single phenomenon. Within
the framework of descent theory, when local objects exist and are compatible on overlaps, the
effectiveness of the descent data is guaranteed by the Grothendieck descent theorem; the global
object does not fail to exist because of the nontriviality of first-order non-abelian cohomology—
what a nontrivial class classifies is a twisted form of the global object. First-order non-abelian
cohomology H1(X, G) is therefore a classification invariant on the first-order working layer, not
an obstruction to the existence of objects. When the existence of the local objects themselves is
in question, the obstruction rises to second order: the existence obstruction for abelian banded
sheaves lies in H2(X, Z(G)), while non-abelian banded sheaves are handled by banded gerbes, for
which no canonical numerical compensation term exists. These two failures belong to different
1
layers: the distortion layer treats “the object exists but the global form deviates from the local
prediction,” while the existence layer treats “the local objects themselves may be absent.” The
distinction between the two is not a terminological preference but a structural prerequisite that
determines to which layer a quantitative statement belongs.
The separation between the counting side and the gluing side has long persisted. Descent
theory classifies glued objects but does not care about counting; counting conjectures state
numerical correspondences but do not measure failure. Weighted counting on the finite groupoid
layer provides a fully solvable interface. Let G be a finite group and X a finite G-set; the groupoid
cardinality of the quotient groupoid [X//G] in the isomorphism-class sense is W = ∥X∥/∥G∥,
whose proof relies only on the orbit–stabilizer theorem. Taking X = G with G acting by
conjugation, W is identically 1, independent of the structure of G; the object-weighted sum V
in the object sense records the second moment of the conjugacy-class sizes. When π1X is a free
group of rank r, the conjugation action on Hom(Fr, G) = Gr gives the coarse count ∥H1(Fr, G)∥,
while W contracts to ∥G∥r−1; the defect factor Dr(G) = ∥H1∥/W is thus the complete ratio
between the coarse count and the local weighting. The exact closed form of Dr is given directly
by Burnside’s lemma: Dr(G) equals the sum over all conjugacy classes of G of ∥clG(g)∥1−r. This
closed form writes Dr as a moment family of the conjugacy-class-size list, whose classical source
can be traced to Hall’s work on the Eulerian functions of a group. The spectral shape read off
from it—D1 = k(G), Dr monotonically non-increasing in r and strictly decreasing when G is
non-abelian, with limit ∥Z(G)∥, and Dr = 1 if and only if G is trivial—renders the algebraic
structure of the defect factor completely transparent.
Arithmetic geometry provides a proven instance of the same skeleton at the measure-theoretic
endpoint. For an algebraic torus T, the Ono–Sansuc formula relates the Tamagawa number, Sha,
and the global cohomological count in product form: τ(T ) · #Sha(T ) = #H 1(k, X∗(T )). The
direction of this formula agrees with “weighted count × defect = coarse count” on the finite side,
but the carriers are not isomorphic: W is a ratio of automorphism weights, τ(T ) is a quotient of
adelic measures; Dr is a moment of conjugacy-class sizes, Sha(T ) is the kernel of the local–global
map. Poitou–Tate duality provides the load-bearing support for the finiteness of Sha, so that
the product identity can be written in the form of cardinality multiplication. The sharing of
the skeleton is formal, not numerical transmission: the closed form on the finite side does not
imply the identity on the arithmetic side, and the measure-theoretic techniques on the arithmetic
side do not transplant downward into an elementary proof for finite groupoids. Sansuc’s general
form under suitable connected linear algebraic group conditions further shows that the skeleton
survives in a larger range, but its proof uses Brauer groups and Poisson summation, which lies
beyond the elementary layer.
The counting conjectures on the group-theoretic side acquire a candidate form within the
same skeleton. The McKay conjecture asserts that the global character count is determined by
p-local data, and its reduction theorem chain has reduced the problem to verification on finite
simple groups. The Alperin weight conjecture gives the modular-representation version of the
correspondence. Puig’s theorem encodes the p-local structure of a finite group as a saturated
fusion system, making it a p-category-theoretic complete invariant. Within this framework, the
defect index [Aut(P ) : AutF(P )] can serve as a finite-layer discrete substitute for the realization
problem: it is determined by the morphism sets of the fusion system itself and does not depend
on the choice of realizer. But this index only gives one integer at the P-layer and does not provide
an H1-type refinement of the realization fiber; the category-level construction of the realization
functor, the commutativity condition for cocycle objects, and the measure-theoretic treatment
of p-local weighted counting constitute three independent unclosed debts. Before the debts are
closed, the candidate identity “global count × realization defect = p-local weighted count” is only
a shape constraint and must not be used as a theorem. Navarro’s systematic treatment provides
a standard reference for this direction.
Under this structure, the paper is organized as follows. Chapter 2 registers the standard
2
theory of descent data and gluing obstructions, and distinguishes the distortion layer from the
existence layer; Chapter 3 establishes the two weighting conventions on the finite groupoid layer
and their measure-theoretic endpoint; Chapter 4 proves the defect formula, the closed form,
and the spectral shape; Chapter 5 positions the Ono–Sansuc formula as the arithmetic anchor
of the existence layer; Chapter 6 gives exact enumeration over four families of finite groups
and closed-form reconciliation; Chapter 7 registers the conditional framework for the fusion-
system realization problem; Chapter 8 seals off cross-layer misuse with negative assets; Chapter
9 summarizes the proven boundary and lists the remaining open core.
Conventions. The symbols of this paper are fixed according to context: φ in Chapter 2 refers
exclusively to the gluing isomorphisms φij of descent data at overlaps; φ in Chapter 4 refers
exclusively to a group representation φ ∈ Hom(π1X, G), whose conjugacy class is denoted [φ];
the two contexts are disjoint and are never used together in the same formula. Representatives
in orbit classifications are always marked by letter pairs such as (a, b), and φ is not used. τ(T )
refers exclusively to the Tamagawa number of a torus T, and is not used as a general measure
notation. The distinction between the W and V conventions is given in Chapter 3: W is the
groupoid cardinality taking 1/∥Aut∥ per isomorphism class, and V is the object-weighted sum
taking weights per object. Dr refers exclusively to the defect factor ∥H1(Fr, G)∥/W defined in
Chapter 4, whose denominator is always the W convention; Sha refers exclusively to the local–
global kernel of Chapter 5; the two are two independent notations under a parallel skeleton, are
not aliases of each other, and are never substituted or interchanged anywhere in the text.
2 Descent Data, Gluing Obstructions, and Layer Calibration
This chapter registers the standard content of descent theory needed in the sequel. Sections 2.1
to 2.3 are registrations of proven standard theory; Section 2.4 is a layer-boundary declaration
and contains no new theorem. The goal of the whole chapter is not to expand the scope of the
term “gluing obstruction,” but to separate the two layers of descent failure: the distortion layer
handled by first-order non-abelian cohomology, and the existence layer handled by banded-sheaf
theory. Whenever quantitative statements about counting, defect factors, arithmetic anchors,
and conditional frameworks appear in the sequel, they must be read according to the correspond-
ing layer.
2.1 Covers and Descent Data
Let C be a site, X a terminal object, and {Ui → X} a cover. The descent data of an object Y
over the cover consist of a family of local objects Yi → Ui together with isomorphisms φij at
overlaps, satisfying the cocycle condition: on triple intersections, φik = φijφjk. The descent data
are called effective if there exists a global object Y → X which, after base change, reproduces
the data.
The fundamental theorem of descent theory asserts that on categories such as schemes, tor-
sors, and quasi-coherent sheaves, every descent datum is effective. This is the content of the
Grothendieck descent theorem. The hypothesis here cannot be deleted: effectiveness is a prop-
erty of the above categories and of fibration or stack contexts, not a universal assertion for
arbitrary categories. Whenever “every descent datum is effective” is used in the sequel, it refers
to this restricted range. This restriction directly determines the layer judgment of Section 2.2:
in the torsor category, when local objects exist and are compatible, the global object does not
fail to exist because of the nontriviality of first-order cohomology; what first-order nontriviality
classifies is the twisted forms of the global object.
3
2.2 First-Order Non-Abelian Cohomology: Torsor Classification and Twisted
Classes
First-order non-abelian cohomology H1(X, G) classifies G-torsors. Its elements are classes of
1-cocycles under conjugation. When G is non-abelian, H1(X, G) is in general not a group but
a pointed set. The standard treatments of Serre and Giraud give the categorical-equivalence
form of this correspondence. This paper uses only this classification and does not claim that H 1
measures all descent failures.
The reasoning chain from 2.1 to 2.2 is as follows. First, local objects exist and are compatible
on overlaps, the descent data are effective, and the global object exists. Second, the global object
may not be unique; its isomorphism classes are classified by H1(X, G). Third, nontrivial classes
of H1 correspondtotwistedformsoftheglobalobject, nottotheabsenceoflocalobjects. Fourth,
the working layer of the main theorem lies at first order: objects exist and automorphisms may
be nontrivial, but the count of isomorphism classes deviates from the local prediction. Fifth,
therefore, on the first-order working layer, a nontrivial cohomology class cannot be read as
“absence of objects,” but only as “distortion of the global object relative to the local object.”
There are three applicability boundaries. First, H1 classifies G-torsors, not the universal
obstruction of arbitrary descent problems. Second, when G is non-abelian, H 1 is only a pointed
set, and group operations cannot be used for general arguments. Third, the existence obstruction
for the local objects themselves does not belong to this section; that obstruction rises to second
order in 2.3. The above three boundaries cannot be weakened, otherwise “twisted form” would
be misread as “gluing failure.”
2.3 Second-Order Obstructions: Banded Sheaves
When the existence of the local objects themselves is in question, the obstruction rises to second
order. A banded sheaf is a groupoid sheaf that is “locally nonempty everywhere and any two
objects are locally isomorphic.” When the banded sheaf is abelian, its existence obstruction is a
second-ordercohomologyclasswithcoefficientsinthebandedcenter Z(G), lyingin H 2(X, Z(G));
this is the content of Giraud’s theorem. Non-abelian banded sheaves are handled by banded
gerbes, whose numerical form is not developed in this paper.
The conditional completeness of this section depends on the commutativity of the banded
sheaf. The commutativity condition cannot be deleted: the finite theory of the defect factor
requires the banded sheaf to be abelian; when the banded sheaf is non-abelian, descent failure is
measured by the point-set-level long exact sequence, and no canonical numerical compensation
term exists. The working layer of the main theorem of this paper lies at first order; second-
order obstructions are treated separately in the boundary of Chapter 8. This yields the layer
demarcation: first order treats “objects exist but are twisted,” second order treats “the local
objects themselves may be absent.” The two cannot be directly added or directly identified at
the same numerical level.
2.4 Layer Calibration: Distortion Layer and Existence Layer
This section is a layer calibration and contains no new theorem. Descent failure occurs on two
different layers, and all subsequent quantitative statements of this paper must be read according
to their layer attribution.
The first layer is the distortion layer. Its hypotheses are: local objects exist, all descent
data are effective (2.1), and first-order non-abelian cohomology H 1 classifies the twisted forms
of the global object (2.2). The counting deviation of this layer is carried by the defect factor
Dr defined in Chapter 4. Dr is a conversion discrepancy produced entirely by nontriviality of
automorphisms: it measures the ratio between the weighted count in the isomorphism-class sense
4
Distortion layer
Objects exist and descent data are effective; H1
classifies twisted forms; failure is counting devia-
tion from automorphisms.
Weighted count W × de-
fect Dr = coarse count #H1
Existence layer
Local objects may be absent; obstruction rises to
second order; failure is a kernel measuring missing
global objects.
Tamagawa number τ × kernel size
#Sha = global cohomological count
Shared skeleton shape: counting-side invariant × defect = global cohomological count
Legend: The distortion layer defect Dr is a ratio produced by nontrivial automorphisms in a finite
groupoid count; the existence layer defect #Sha is a kernel cardinality measuring genuinely missing global
objects. The identical skeleton shape does not imply term-by-term numerical identification.
Figure 1: Two-layer calibration of local–global failure and the shared skeleton shape.
and the coarse count, and produces no absence of objects. The applicability boundary is: on
the distortion layer, a nontrivial class of H1 is not a missing object; the defect factor is not a
measure of existence-layer obstructions. If the defect factor of the distortion layer is read directly
as a “measure of gluing failure,” the boundary of this layer is crossed.
The second layer is the existence layer. Its hypotheses are: the local objects themselves
may be absent, and the obstruction rises to second order via banded-sheaf theory (2.3). On the
arithmetic side, Sha is the specimen of the existence layer: it is the kernel of the local–global
map, and what it measures is the genuinely missing global objects. The defect of the existence
layer is the cardinality of the kernel, not a ratio of automorphism weights. When the banded
sheaf is abelian, the existence obstruction lies in H2(X, Z(G)); when the banded sheaf is non-
abelian, this paper does not define its numerical form. The finiteness of Sha is supported by the
Poitou–Tate duality of Chapter 5; this chapter does not develop that arithmetic argument.
The two layers share the skeleton shape “count × defect = global cohomological count,”
but the carriers of the skeleton are not isomorphic on the two layers. The defect factor of
the distortion layer is a ratio of automorphism weights; the defect of the existence layer is the
cardinality of a kernel. This sharing is a formal correspondence at the skeleton level, not a term-
by-term numerical isomorphism. The main theorem of Chapter 4 belongs to the distortion layer.
The arithmetic anchor of Chapter 5 spans both layers: Sha belongs to the existence layer, and
the shape of the product identity belongs to the skeleton layer. The conditional framework of
Chapter 7 commits to neither layer before the debts are closed. The boundary of Chapter 8 treats
second-order obstructions and the numerical absence of non-abelian banded sheaves separately.
The boundary declaration is as follows. On the distortion layer, the statement “the defect
factor measures gluing failure” is invalid; the valid statement is “the defect factor measures the
deviation of the counting prediction caused by nontriviality of automorphisms.” The term “gluing
obstruction” in the title of this paper is read according to the calibration of this section: the
toy layer provides the shape of the dictionary, and only the existence layer provides the failure
semantics of the dictionary. This reading does not change the mathematical content of the main
theorem of Chapter 4; the proof of the main theorem is independent of this section, and this
section only registers its layer attribution.
Property statement and risk boundary. Sections 2.1 to 2.3 are proven standard theory; 2.4
is a registrational boundary declaration, not a theorem, and cannot be used to replace the
proof of Chapter 4. The layer attribution of the main theorem is an interpretive judgment, and
its mathematical content lies in Chapter 4. One cannot deduce the existence-layer Sha = 1
from Dr = 1; the two are only formally parallel, not numerically isomorphic. Special cases
and boundary cases include: when G is trivial, Dr = 1 is the equality characterization of the
counting layer; when Sha is trivial, the defect endpoint taking value 1 is only a parallel of the
5
skeleton shape; non-abelian banded sheaves have no canonical numerical compensation; when
the automorphism group is infinite, the finite defect factor fails and must be replaced by the
Tamagawa measure; before the three debts of the conditional framework of Chapter 7 are closed,
the candidate identity must not be treated as a theorem. Layer calibration does not replace
existence-layer computation, nor does it provide a channel from the identity to the counting
conjectures.
3 The Counting Side: Two Weighting Conventions and the Tam-
agawa Product
ThischaptertreatsthecountingsidewithinthelayerframeworkofSections2.1to2.4. Section2.4
has already distinguished the distortion layer from the existence layer; this chapter only registers
the counting constituents of the finite groupoid layer and their measure-theoretic endpoint. The
W and V of 3.1 are quantities of the finite groupoid layer, where W plays the denominator role of
the defect factor in the sequel and belongs to the counting constituents of the distortion layer; V
is registered only as an object-level comparison quantity and does not play the denominator role
of the defect factor. Section 3.2 only performs the skeleton positioning of the measure-theoretic
endpoint and does not generalize the identity of the finite side into a general transition theorem.
3.1 Groupoids and Two Weighting Conventions
Let X be a finite groupoid: the object set and the morphism set are finite, and the automorphism
group Aut(x) of each object x is finite. There are two different weighting quantities on the
groupoid X.
The first quantity takes weights per isomorphism class and is called the groupoid cardinality
in the isomorphism-class sense:
W (X ) =
∑︂
[x]
1
∥Aut(x)∥,
where the sum runs over all isomorphism classes [x] of X, and x is any representative of the
isomorphism class. Since isomorphic objects have isomorphic automorphism groups, ∥Aut(x)∥
is independent of the choice of representative.
The second quantity takes weights per object and is called the object-weighted sum:
V (X ) =
∑︂
x∈Ob(X )
1
∥Aut(x)∥ =
∑︂
[x]
∥[x]∥
∥Aut(x)∥,
where ∥[x]∥ is the number of objects in the isomorphism class [x]. The difference between V and
W liesonlyintherangeofsummation: W takesisomorphismclassesasunits, and V takesobjects
as units. V additionally records the size distribution of isomorphism classes. In general V ≥ W,
with equality if and only if each isomorphism class contains exactly one object. The reason for
this inequality is: each isomorphism class contributes ∥[x]∥/∥Aut(x)∥ to V and 1/∥Aut(x)∥ to
W, and ∥[x]∥ ≥ 1. Here G need not be finite; it is only required that each automorphism group
be finite and the set of isomorphism classes be finite; if the automorphism groups are infinite,
both W and V may diverge, and 3.2 treats this boundary.
The main theorem, the definition of the defect factor, and all machine-checked assertions of
this paper uniformly use the W convention. V is not a groupoid cardinality; any statement that
writes the summation form of V as a weighted cardinality, or cites the numerical value of V as
W, is inconsistent with the convention of this paper. This distinction is not a terminological
6
preference: only by taking weights per isomorphism class can W form an orbit–stabilizer expan-
sion with the orbit count of H1; V retains object-level repetition, and if used as the denominator
of the defect factor, it would repeatedly count the orbit-size distribution, causing the ratio of
Chapter 4 to lose the clean contrast between “coarse count and weighted count.”
Now take the quotient groupoid [X//G]. Let G be a finite group and X a nonempty finite
G-set. The quotient groupoid [X//G], with X as objects and the action of G as morphisms, is
defined as follows: the objects are the elements of X; for x, y ∈ X, a morphism x → y is the set
{g ∈ G | g · x = y}; composition of morphisms is given by the multiplication of G. Since G is
a group, every morphism is invertible, so [X//G] is a groupoid. The automorphism group of an
object x is the pointwise stabilizer
StabG(x) = {g ∈ G | g · x = x}.
For a G-orbit O of X, choose any representative xO ∈ O. If y ∈ O, then there exists g ∈ G
with y = g · xO, and StabG(y) = g StabG(xO) g−1, so ∥StabG(y)∥ = ∥StabG(xO)∥. Hence the
order of the pointwise stabilizer is independent of the choice of representative within the orbit.
Whenever StabG(xO) is written below, it refers to the pointwise stabilizer of an arbitrarily chosen
representative of the orbit O; its order does not depend on the representative.
Proposition 3.1 (Explicit forms of the two conventions for the quotient groupoid). Let G be a
finite group, X a nonempty finite G-set, O running over the G-orbits of X, and xO an arbitrarily
chosen representative of O. Then
W ([X//G]) =
∑︂
O
1
∥StabG(xO)∥ =
∑︂
O
∥O∥
∥G∥ = ∥X∥ ∥G∥ ,
V ([X//G]) =
∑︂
O
∥O∥
∥StabG(xO)∥ =
∑︂
O
∥O∥2
∥G∥ .
The proof is in three steps.
Step one, determine the automorphism groups of the quotient groupoid. For x ∈ X, the
morphisms x → xin [X//G]are {g ∈ G | g·x = x} = StabG(x). Hence Aut[X//G](x) = StabG(x).
The isomorphism classes are exactly the G-orbits: x and y are isomorphic if and only if there
exists g ∈ G with g · x = y.
Step two, compute W. By definition, W ([X//G]) takes one representative xO per or-
bit O, contributing 1/∥Aut(xO)∥ = 1/∥StabG(xO)∥. By the orbit–stabilizer theorem, ∥O∥ ·
∥StabG(xO)∥ = ∥G∥, i.e. ∥StabG(xO)∥ = ∥G∥/∥O∥. Hence 1/∥StabG(xO)∥ = ∥O∥/∥G∥. Sum-
ming over orbits,
W ([X//G]) =
∑︂
O
∥O∥
∥G∥ =
∑︁
O ∥O∥
∥G∥ = ∥X∥ ∥G∥ .
Step three, compute V. By definition, V ([X//G]) takes 1/∥Aut(x)∥ = 1/∥StabG(x)∥ for
each object x. Within the same orbit O, the stabilizers of all points are conjugate and have the
same order, namely ∥StabG(xO)∥. Hence the contribution of orbit O to V is ∥O∥/∥StabG(xO)∥.
Using ∥StabG(xO)∥ = ∥G∥/∥O∥ again gives ∥O∥/∥StabG(xO)∥ = ∥O∥2/∥G∥. Summing over
orbits gives V ([X//G]) = ∑︁ O ∥O∥2/∥G∥. This completes the proof.
The conditional completeness of Proposition 3.1 is as follows. The finiteness of G cannot
be deleted: the division ∥G∥/∥O∥ in the orbit–stabilizer theorem requires ∥G∥ to be finite; if
G is infinite while the stabilizers are finite, the definition of W may still be written term by
term, but ∥X∥/∥G∥ is no longer a finite rational number, and the formula must be changed to
a measure-theoretic form. The finiteness of X is used to ensure that W and V are finite sums;
the nonemptiness of X only excludes the empty action, and if X is empty both sums are 0
and the formula holds trivially, so the nonemptiness condition can be weakened. Faithfulness
of the G-action is not a necessary condition: if the action has kernel K, then the stabilizer of
7
every point contains K, but the orbit–stabilizer theorem still holds pointwise and the formula is
unchanged. The finiteness of Aut(x) cannot be deleted: if the stabilizer of some point is infinite,
1/∥StabG(x)∥ is undefined and both W and V fail, passing to the measure-theoretic discussion
of 3.2.
Two special cases can be read off directly from Proposition 3.1. First, if the G-action is
trivial, then every orbit has size 1, StabG(x) = G, and W = V = ∥X∥/∥G∥; here the two
conventions coincide. Second, if the G-action is free, then every nonempty orbit has size ∥G∥,
StabG(xO) = 1, W = the number of orbits, and V = ∥X∥; the two conventions generally differ.
More generally, from V − W = ∑︁ O ∥O∥(∥O∥ − 1)/∥G∥ ≥ 0 we see that V = W if and only if all
orbit sizes are 1, i.e. the action is trivial. This equality characterization involves only orbit sizes
and not the commutativity of G.
Thealgebraicpropertiesof W and V differ. W ismultiplicativewithrespecttofinitegroupoid
fibrations: if F → E → B is a finite groupoid fibration with isomorphic fibers, then W (E) =
W (F ) · W (B). The proof decomposes along the isomorphism classes of the base groupoid B,
multiplying 1/∥Aut(b)∥ fiber by fiber and then summing over B; this paper uses this property
only in the direct-product case, where the verification in the direct-product case can be read
off term by term from the direct product of isomorphism classes and automorphism groups. V
generally does not satisfy this multiplicativity, because V counts per object, and repetitions of
objects in fibers are counted again at the base-object layer. The multiplicativity of Corollary 4.3
in Chapter 4 belongs to W, not to V.
Boundary statement. Proposition 3.1 is a rigorous proof and depends neither on the main
theorem of Chapter 4 nor on the measure-theoretic statement of 3.2. W ([X//G]) = ∥X∥/∥G∥
is an identity of the finite groupoid layer, whose validity requires only that G be finite, X be
finite, and the stabilizers be defined pointwise. This identity cannot be read as “the defect factor
measures gluing failure”: according to the layer calibration of 2.4, W is a counting constituent
of the distortion layer, and the defect factor measures the deviation of the counting prediction
caused by nontriviality of automorphisms, producing no absence of objects. V only records
the orbit-size distribution; it is neither a measure of existence-layer obstructions nor a groupoid
cardinality.
3.2 The Tamagawa Product: General Form of the Measure-Theoretic Treat-
ment of Counting
The W of 3.1 presupposes that each automorphism group is finite. When the automorphism
groups are infinite, 1/∥Aut(x)∥ is undefined, W diverges, and finite counting must be replaced
by a measure. The Tamagawa measure is the standard form of this replacement: it relates the
product of local volumes to the global volume, so that the skeleton “count × defect = global
cohomological count” continues to survive at the measure end. This section only registers the
shape and applicability boundary of this skeleton, and does not carry out a general transition
proof.
Thecorrespondencebetweenthefiniteendandthemeasureendcanbesummarizedasfollows.
The finite end takes W as the counting-side invariant, W taking 1/∥Aut∥ per isomorphism class,
whose orbit–stabilizer expansion has been rigorously proved in 3.1; the defect end is the ratio Dr
defined later in Chapter 4, whose denominator is W; the global cohomological end is the coarse
count. The measure end replaces W by the Tamagawa measure τ: τ is the ratio of the global
volume to the product of local volumes in adelic volume theory, belonging to a measure quotient
rather than a finite weighting. On the arithmetic side, the defect end is carried by a Sha-type
kernel, Sha being the kernel of the local–global map, measuring the genuinely missing global
objects. The two ends share the skeleton shape “count × defect = global cohomological count,”
but the carriers are not isomorphic: the W of the finite end is a ratio of automorphism weights,
the τ of the measure end is a volume quotient; the defect of the finite end is an orbit-count ratio,
8
the defect of the measure end is a kernel cardinality. This sharing is a formal correspondence at
the skeleton level, not a term-by-term numerical isomorphism.
This skeleton has a proven deep form in the torus case: the Ono–Sansuc formula relates the
Tamagawa number, Sha, and the global cohomological count in a product identity; Poitou–Tate
duality provides the load-bearing support for the finiteness of Sha. This paper does not reprove
this formula, nor does it transplant the measure-theoretic techniques of the torus case to the
finite groupoid layer. The automorphism group of the torus case (the group of rational points of
the torus) is infinite, the groupoid cardinality diverges, and the repair by Ono–Sansuc replaces
the finite weighting by the Tamagawa measure; this is precisely the technical boundary between
the finite end and the measure end. Sansuc’s general formula under suitable connected linear
algebraic group conditions shows that the skeleton survives in a larger range; its proof uses tools
such as Brauer groups and Poisson summation, beyond the elementary layer of this paper.
There are three applicability boundaries. First, the skeleton correspondence of 3.2 is a posi-
tioning statement, not a theorem; it cannot be used to deduce the arithmetic-side identity from
the main theorem of Chapter 4, nor to deduce the counting conjectures from the arithmetic-side
identity. Second, the measure-theoretic replacement only treats the case where “infinite auto-
morphism groups cause W to diverge”; it does not treat the numerical absence of non-abelian
banded sheaves. When the banded sheaf is non-abelian, descent failure is measured by the
point-set-level long exact sequence, and no canonical numerical compensation term exists; this
boundary belongs to Sections 2.3 and Chapter 8. Third, there is no elementary transition proof
between the finite end and the measure end; any statement that directly writes the finite identity
of W as a measure identity of τ crosses the boundary of this section. Chapter 5 only positions
the Ono–Sansuc formula as an arithmetic anchor, and the conditional framework of Chapter 7
commits to neither layer before the debts are closed.
Risk and limitation statement. Proposition 3.1 of 3.1 is a rigorously established conclusion,
whose only non-weakenable hypotheses are that G be finite and the stabilizers be defined point-
wise; the representative-independence has been argued by conjugate stabilizers. The distinction
between W and V is rigorously established; V ≥ W and the equality characterization are read
off directly from orbit sizes. The direct-product multiplicativity of W can be verified term by
term from the definition; the multiplicativity for general fibrations is a standard fact, and this
paper uses it only in the direct-product case. The skeleton correspondence of 3.2 is a reason-
able but non-theorem formal positioning; its certainty comes from the proven external results of
Ono–Sansuc and Poitou–Tate, but this paper does not carry out its transition. Potential defects
are concentrated in two places: first, if V is mistakenly used as the denominator of the defect
factor, the orbit–stabilizer expansion of Chapter 4 no longer closes—this is a convention misuse,
not a mathematical counterexample; second, if the skeleton correspondence of 3.2 is read as a
numerical isomorphism, the ratio of automorphism weights at the finite end and the volume quo-
tient at the measure end are conflated. The boundary declarations of this chapter are precisely
designed to seal off these two types of transgressive readings.
4 Main Theorem
This chapter treats the counting structure of the distortion layer under the layer calibration of
Section 2.4. Section 4.1 registers the weighted identity, 4.2 states and proves the defect formula,
4.3 gives the class-size closed form of the defect factor and its spectral corollaries, and 4.4 reads
off the meaning of the main theorem according to its layer attribution. The counting convention
of the whole chapter is uniformly the groupoid cardinality W in the isomorphism-class sense
defined in Chapter 3; V appears only as an object-level comparison quantity and does not play
the denominator role of the defect factor.
9
4.1 The Weighted Identity
Theorem 4.1 (Weighted identity in the isomorphism-class sense). Let G be a finite group and X
a nonempty finite G-set. The quotient groupoid [X//G], with X as objects and the action of G
as morphisms, has groupoid cardinality
W ([X//G]) = ∥X∥ ∥G∥ = ∑︂ O ∥O∥ ∥G∥,
the sum running over the G-orbits O.
Proof. Chapter 3, Proposition 3.1 has already given, via the orbit–stabilizer theorem: for
an orbit O and a representative xO ∈ O, the pointwise stabilizer is StabG(xO) = {g ∈ G :
g · xO = xO}, whose order satisfies ∥StabG(xO)∥ = ∥G∥/∥O∥ and is independent of the choice
of representative. Hence the contribution of this orbit to W is 1/∥StabG(xO)∥ = ∥O∥/∥G∥.
Summing over orbits gives ∑︁ O ∥O∥/∥G∥ = ∥X∥/∥G∥. This computation is not repeated here.
Remark (comparison with the object-weighted sum). The object-weighted sum of the same
quotientgroupoidis V ([X//G]) = ∑︁ O ∥O∥2/∥G∥(Chapter3). V recordsthedistributionoforbit
sizes and is not a groupoid cardinality. The two are generally unequal: V −W = ∑︁ O ∥O∥(∥O∥−
1)/∥G∥ ≥ 0, with equality if and only if all orbit sizes are 1, i.e. the action is trivial. The machine-
check ledger MC-4 verifies the two conventions digit by digit on the four sample families.
Remark (the W identity for the conjugation action). Take X = G with G acting on itself by
conjugation. Then
W ([G//G]) =
∑︂
[g]
1
∥CG(g)∥ =
∑︂
[g]
∥cl(g)∥
∥G∥ = ∥G∥ ∥G∥ = 1.
This identity is independent of G and is the most elementary form of W being a local quantity.
The object-convention comparison reading V ([G//G]) = ∑︁ [g] ∥cl(g)∥2/∥G∥ varies with G and
does not bear this identity. This comparison is the precursor of the closed form of Section 4.3.
4.2 The Defect Formula (Main Theorem)
Theorem 4.2. Let X be a finite connected CW complex and G a finite group.
(i) The set of isomorphism classes of G-torsors over X is isomorphic to H 1(π1X, G) =
Hom(π1X, G)/conjugacy (Serre, Giraud; proven).
(ii)Weightedidentity(intheisomorphism-classsense): ∑︁ [φ] ∥CG(im φ)∥−1 = ∥Hom(π1X, G)∥/∥G∥,
where the sum runs over conjugacy classes [φ] and CG is the centralizer (i.e. the stabilizer of φ
under the conjugation action on Hom). The left-hand side is the orbit–stabilizer expansion of
the groupoid cardinality W of the action groupoid [Hom(π1X, G)//G], not the object-weighted
sum V.
(iii) If π1X = Fr is a free group of rank r, then ∥Hom(Fr, G)∥ = ∥G∥r, and the groupoid
cardinality W (Hom(Fr, G)//G) contracts to ∥G∥r−1—depending only on the order of G; defining
the defect factor Dr(G) = ∥H1(Fr, G)∥/W, Dr(G) is a rational number never less than 1, with
equality if and only if G is the trivial group.
Proof. (i) is standard content of torsor classification. For (ii), G acts on Hom(π1X, G) by
conjugation; the orbits are exactly the torsor isomorphism classes, and the stabilizers are exactly
CG(im φ). By the orbit–stabilizer theorem, each orbit contributes 1/∥stabilizer∥ to W; summing
over all orbits gives W = ∥Hom∥/∥G∥. This summation takes orbits (i.e. isomorphism classes)
as units, not objects. (iii) ∥Hom(Fr, G)∥ = ∥G∥r by the universal property of free groups;
W = ∥G∥r/∥G∥ = ∥G∥r−1. Proof that Dr ≥ 1: ∥Hom∥ = ∑︁∥orbit∥ ≤ (number of orbits) · ∥G∥,
so ∥H1∥ = the number of orbits ≥ ∥Hom∥/∥G∥ = ∥G∥r−1 = W. Equality requires that every
orbit have size exactly ∥G∥; taking φ to be the trivial representation, its conjugacy stabilizer is
all of G, so equality holds if and only if G is the trivial group. This completes the proof.
10
Input: finite group G and rank
r of Fr.
Hom(Fr, G) = Gr with conjuga-
tion action of G.
Orbits are H1(Fr, G) (torsor
isomorphism classes).
Weighted count: W = ∥G∥r−1
(isomorphism-class convention).
Coarse count: #H1(Fr, G)
(number of orbits).
Defect factor: Dr(G) = #H1(Fr, G)/W. It measures counting deviation caused by nontrivial automor-
phisms (distortion layer), not absence of objects.
Closed form (Burnside): Dr(G) = ∑︁ [g] ∥clG(g)∥1−r, determined only by the conjugacy-class-size list.
Spectrum: D1(G) = k(G), Dr decreases in r for non-abelian G, and limr→∞ Dr(G) = ∥Z(G)∥.
Legend: W is the groupoid cardinality in the isomorphism-class sense (one weight per orbit); the defect
factor Dr is the ratio between the orbit count and this weighted prediction, and its closed form is a mo-
ment of conjugacy-class sizes.
Figure 2: The finite-groupoid pipeline: from Hom(Fr, G) to the defect factor and its class-size closed
form.
Corollary 4.3 (Multiplicativity). For a direct product of finite groups, Dr(G × H) = Dr(G) ·
Dr(H).
Proof. Hom(Fr, G × H) = Hom(Fr, G) × Hom(Fr, H), the conjugation action decomposes
coordinatewise, the number of orbits is multiplicative, and the groupoid cardinality (∥G∥∥H∥)r−1
is multiplicative (the multiplicativity of W, Chapter 3), so the ratio is multiplicative. The
machine-check ledger MC-3 verifies with C2 × C2: ∥H1∥ = 16, W = 4, D2 = 16/4 = 4 = 2 × 2.
4.3 The Class-Size Closed Form of the Defect Factor
The defect factor Dr(G) of Theorem 4.2(iii) is completely determined by the conjugacy-class-size
list of G. This section gives its closed form and reads off the spectral structure.
Theorem 4.4 (Closed form of the defect factor). For any finite group G and integer r ≥ 1,
Dr(G) =
∑︂
[g]
∥clG(g)∥1−r = 1 ∥G∥r ∑︂ g∈G ∥CG(g)∥r,
the sum running over all conjugacy classes of G.
Proof. Let X = Gr = Hom(Fr, G). G acts on X by conjugation: g · (g1, . . . , gr) =
(gg1g−1, . . . , ggrg−1). The orbits of this action are exactly H1(Fr, G), by Theorem 4.2(i). For
g ∈ G, its fixed-point set is
Fix(g) = {(g1, . . . , gr) ∈ Gr : ggig−1 = gi for all i} = CG(g)r.
By Burnside’s lemma,
∥H1(Fr, G)∥ = ∥X/G∥ = 1 ∥G∥ ∑︂ g∈G ∥Fix(g)∥ = 1 ∥G∥ ∑︂ g∈G ∥CG(g)∥r.
By Theorem 4.2(iii), W = ∥G∥r−1. Hence
Dr(G) = ∥H1(Fr, G)∥ W = 1 ∥G∥r ∑︂ g∈G ∥CG(g)∥r.
11
Merging the sum by conjugacy classes: for g′ ∈ [g], ∥CG(g′)∥ is the same, and the conjugacy
class size is ∥clG(g)∥. By the orbit–stabilizer theorem, ∥clG(g)∥·∥CG(g)∥ = ∥G∥, i.e. ∥CG(g)∥ =
∥G∥/∥clG(g)∥. Hence
∑︂
g∈G
∥CG(g)∥r = ∑︂
[g]
∥clG(g)∥ ·
(︃ ∥G∥
∥clG(g)∥
)︃r
= ∥G∥r ∑︂
[g]
∥clG(g)∥1−r.
Substitution gives Dr(G) = ∑︁ [g] ∥clG(g)∥1−r. This completes the proof.
Conditional completeness: the finiteness of G is used for Burnside’s lemma and the orbit–
stabilizer theorem; r ≥ 1 ensures the exponent 1− r ≤ 0, so that ∥cl(g)∥1−r ∈ (0, 1]; if r = 0, the
closed form degenerates to ∥G∥, which is outside the scope of this paper. The rank r of the free
group Fr is unrestricted; for r = 1, H1(F1, G) = Hom(Z, G)/conjugacy = G/conjugacy, and the
number of orbits is the number of conjugacy classes k(G).
Remark (reading of the closed form). The defect factor is a moment family of the conjugacy-
class-size list: Dr is completely determined by the class-size list. This gives the passage between
the two conventions of Chapter 3. For the conjugation action X = G, W is identically 1 (Section
4.1), and V records the second moment of the class sizes ∑︁∥cl∥2/∥G∥; Dr traverses different
readings of the same distribution: for r = 1, D1 = ∑︁∥cl∥0 = k(G) is the number of conjugacy
classes; for r = 2, D2 = ∑︁∥cl∥−1; as r → ∞, Dr → ∥Z(G)∥ (see Corollary 4.5). The identity
of W, the second moment of V, and the moment family of Dr are different readings of the same
conjugacy-class distribution, and the family of weighting conventions closes on the defect factor.
Corollary 4.5 (Complete shape of the spectrum). Let G be a finite group and r ≥ 1.
(i) D1(G) = k(G) (the number of conjugacy classes).
(ii) Dr(G) is monotonically non-increasing in r; when Gis non-abelian it is strictly decreasing.
(iii) limr→∞ Dr(G) = ∥Z(G)∥. When G is non-abelian, Dr(G) > ∥Z(G)∥ for all finite r;
when G is abelian, Dr(G) ≡ ∥G∥ = ∥Z(G)∥ is constant.
(iv) Dr(G) = 1 if and only if G is the trivial group.
Proof. By Theorem 4.4, Dr(G) = ∑︁ [g] ∥cl(g)∥1−r. The identity class [1] has size 1 and
contributes 11−r = 1.
(i) For r = 1 the exponent is 0, and each class contributes 1, so D1 = ∑︁ [g] 1 = k(G).
(ii) For r′ > r ≥ 1, the exponent satisfies 1 − r′ < 1 − r ≤ 0. Since ∥cl(g)∥ ≥ 1 for each class,
∥cl(g)∥1−r′ ≤ ∥cl(g)∥1−r, and summing over classes gives Dr′ ≤ Dr. When G is non-abelian
there exists a noncentral element g with ∥cl(g)∥ ≥ 2, so ∥cl(g)∥1−r′ < ∥cl(g)∥1−r, and the sum
is strictly decreasing.
(iii) The conjugacy classes of central elements have size 1, each contributing 11−r = 1, for
a total of ∥Z(G)∥. The noncentral classes have size ≥ 2, and their contributions ∥cl∥1−r tend
to 0 as r → ∞. Hence the limit is ∥Z(G)∥. When G is non-abelian the noncentral classes are
nonempty, and for finite r their contributions are positive, so Dr > ∥Z(G)∥. When G is abelian
all class sizes are 1, and Dr = k(G) = ∥G∥ = ∥Z(G)∥ for all r.
(iv) The identity class contributes 1, and the remaining classes contribute ∥cl∥1−r > 0.
Dr = 1 if and only if there are no conjugacy classes other than the identity class, i.e. G = {1}.
This completes the proof.
Remark (connection with the equality characterization of Theorem 4.2(iii)). Corollary 4.5(iv)
gives the equality characterization of Dr = 1 via the closed form, which is two independent proof
routes to the same conclusion as the orbit-size comparison of Theorem 4.2(iii): the orbit-theoretic
route compares ∥H1∥ with the lower bound W = the number of orbits, and the closed-form route
reads it off class by class. Both routes are rigorously valid and do not depend on each other.
Remark (machine-check verification). The machine-check ledger MC-5 verifies all assertions
with exact arithmetic: for the four families (cyclic group of order two, symmetric group on three
letters, dihedral group of order eight, alternating group on four letters) and r = 1, 2, 3, 4, 16
readings in total, the closed form and the orbit brute-force enumeration agree digit by digit; the
12
closed-form values of D2, namely 2, 11/6, 7/2, 11/6, agree with the values registered in MC-2;
D1 = k(G) = 2/3/5/4 agrees with MC-1; the non-abelian families are strictly decreasing and
the cyclic group of order two is constant; the limit readings 1, 1, 2, 1 agree digit by digit with
∥Z(G)∥. Sample for the symmetric group on three letters at r = 3: the class sizes are 1, 2, 3,
and the closed form gives D3 = 1−2 + 2−2 + 3−2 = 1 + 1/4 + 1/9 = 49/36, the same value as
the enumeration. Verification method: for each family G, first exactly decompose the conjugacy
classes to obtain the class-size list, and independently compute Dr from the two sides of the
closed form; then independently compute ∥H1∥/W by decomposing the conjugation orbits of all
∥G∥r element tuples of Gr; the two outputs are reconciled digit by digit, with no interpolation or
floating-point approximation. All readings are registered as exact integers and rationals; floating
point serves only as a cross-check channel and not as evidence.
4.4 Reading of the Main Theorem
According to the layer calibration of Section 2.4, the reading of this section belongs to the
distortion layer. The working layer of Theorem 4.2 is first order: objects exist and the descent
data are effective, H1 classifies the twisted forms of the global object; the defect factor measures
the deviation of the counting prediction caused by nontriviality of automorphisms, and produces
no absence of objects. The failure semantics of the existence layer is carried by the Sha-type
kernel, not by the defect factor (Chapter 5).
Theorem 4.2 gives a completely solvable model of the local–global passage. The weighted
count W in the isomorphism-class sense depends only on ∥G∥ (a local quantity), the coarse
count ∥H1∥ depends on the global conjugacy structure of G (the gluing structure), and the
defect factor Dr is the complete dictionary between the two. W folds away all the orbit-size
distribution information and retains only the power of ∥G∥; the distribution information remains
in the object-convention V (Chapter 3), and the comparative use of the two conventions is the
organizing method of the machine-check readings of Chapter 6. The closed form of Section 4.3
further writes Dr as a moment family of the conjugacy-class-size list, rendering the algebraic
form of this dictionary completely transparent.
This dictionary has two uses. First, it converts the question “should the count equal the local
quantity?” into the decidable question “are the automorphisms trivial?”: Dr = 1 if and only if G
is trivial (Corollary 4.5(iv)), which is the exact response of the counting layer to nontriviality of
automorphisms. Second, it provides a metric standard for the deep instances on the arithmetic
side and the group-theoretic side: Chapter 5 positions the Ono–Sansuc formula as the measure-
theoretic endpoint of the same skeleton, and the conditional framework of Chapter 7 uses the
defect factor as the metric of the candidate form.
Boundary and risk. All theorems and corollaries of 4.1 to 4.3 are rigorously valid under
the stated conditions; 4.4 is an interpretive reading and adds no mathematical content. Three
transgressive readings must be sealed off. First, deducing the existence-layer Sha = 1 from
Dr = 1: the two are only formally parallel at the skeleton level, not numerically isomorphic.
Second, deducing the counting conjectures from the defect formula: the identity measures failure
and does not provide a mechanism for the disappearance of failure; before the three debts of
Chapter 7 are closed, the candidate identity must not be used as a theorem. Third, citing
the numerical value of V as W: V only records the orbit distribution and does not play the
denominatorroleofthedefectfactor(Chapter3). Thesethreeboundariescorrespondrespectively
to the layer declaration of Section 2.4, the distance declaration of Chapter 7, and the convention
clarification of Chapter 3; this chapter does not repeat their proofs.
13
5 Arithmetic Anchor: Existence-Layer Positioning of the Ono–
Sansuc Formula
Section 2.4 has divided descent failure into the distortion layer and the existence layer. The main
theorem of Chapter 4 belongs to the distortion layer: the defect factor measures the deviation of
the counting prediction caused by nontriviality of automorphisms, and produces no absence of
objects. This chapter registers a proven deep instance on the arithmetic side, whose function is
not to generalize the main theorem into an arithmetic theorem, but to fix the failure semantics
of the existence layer on a checkable external benchmark. The whole chapter only performs
positioning, not transition construction.
5.1 The Tamagawa Number and Sha of a Torus: Two Invariants of the Exis-
tence Layer
Let k be a number field, T an algebraic torus over k, X∗(T ) its character lattice, and ˆT =
Hom(T,Gm) the corresponding Galois module. The Tamagawa number τ(T ) of T is the ratio of
the global volume to the product of local volumes in adelic volume theory: it is a counting-side
invariant, but its value is a measure quotient rather than a finite weighting. The failure of the
existence layer is carried by Sha(T ):
Sha(T ) = ker
(︄
H1(k, T ) → ∏︂
v
H1(kv, T )
)︄
,
where v runs over all places of k. Sha(T ) is the kernel of the local–global map; its elements are
global objects that are locally trivial everywhere but globally nontrivial, i.e. genuinely missing
objects. In the terminology of Section 2.4, Sha is the specimen of the existence layer, not the
automorphism-weight ratio of the distortion layer.
Poitou–Tate duality gives the finiteness and duality structure of Galois cohomology over
number fields; one of its corollaries is that in the torus case Sha(T ) is finite, and is dual to the
dual of the character lattice. This finiteness is the prerequisite for the product identity below
to be written in the form of “cardinality multiplication”: if Sha were infinite, the right or left
side of the identity would have to be replaced by a measure or an order, the direction of the
product being unchanged but the numerical reading changed. This chapter uses only the torus
case where Sha is finite; arithmetic cases with non-abelian banded sheaves or non-finite Sha are
outside the scope of this chapter.
5.2 The Product Form of the Ono–Sansuc Formula
Theorem (Ono 1963; generalized by Sansuc 1981). Let T be an algebraic torus over a number
field k. Then
τ(T ) · #Sha(T ) = #H1(k, X∗(T )),
where X∗(T ) is the character lattice of T, and the right-hand side is the cardinality of the global
cohomological count.
Sansuc’s general form under suitable connected linear algebraic group conditions is
τ(G) = #Pic(G)/#Sha(G),
whose proof uses tools such as Brauer groups and Poisson summation, beyond the elementary
layer of this paper. This general form is algebraically homologous with the product identity of the
torus case, but the applicability conditions cannot be omitted: G must be a suitable connected
14
linear algebraic group and Sha(G) must be finite; outside the boundary of non-connected groups
or non-finite Sha, the right-hand side must be redefined.
The direction of the product identity is the core of the positioning of this chapter. It writes
counting-side invariant ×existence-layer defect = global cohomological count,
which agrees in direction with the skeleton shape of the main theorem of Chapter 4,
weighted count W ×distortion-layer defect Dr = coarse count ∥H1∥.
But the carriers at the two ends are not isomorphic. W is the automorphism-weight ratio of
the finite groupoid layer, τ(T ) is an adelic measure quotient; Dr is a moment of the conjugacy-
class-size list of a finite group, Sha(T ) is the cardinality of the kernel of the local–global map.
The same skeleton does not imply term-by-term equality, nor does it imply that one end can be
deduced from the other.
5.3 The Three-Row Mapping of the Skeleton Correspondence Table and Its
Row-by-Row Boundaries
The following table fixes the correspondence between the finite end and the arithmetic end. Each
row must be read according to the layer attribution of Section 2.4 and must not be identified
across layers.
First row: W and τ(T ). W takes 1/∥Aut∥ per isomorphism class, and its domain is a finite
groupoid; τ(T ) is the ratio of the global adelic volume to the product of local volumes, and its
domain is an algebraic torus. Their common point is “the counting-side invariant is replaced by a
measure when the automorphism group is infinite,” not numerical equality. The orbit–stabilizer
expansion of W (Chapter 3, Proposition 3.1) has no term-by-term counterpart on τ(T ); the
measure-theoretic repair of τ(T ) relies on Brauer groups and Poisson summation, and Chapter
3 has declared that this transition does not belong to the elementary layer.
Second row: Dr and #Sha(T ). This is the row of this chapter most easily read transgressively.
Dr belongs to the distortion layer: it is determined by the conjugacy-class-size list of G (Chapter
4, Theorem 4.4), measures the deviation of the counting prediction caused by nontriviality of
automorphisms, and produces no absence of objects. Sha(T ) belongs to the existence layer: it is
the kernel of the local–global map, measuring the genuinely missing global objects. Their formal
parallel lies in “the defect end takes value 1 if and only if failure disappears”: Dr = 1 if and only if
G is trivial (Chapter 4, Corollary 4.5(iv)); when Sha(T ) = 1 the existence-layer failure is trivial.
This parallel is a parallel of skeleton shape, not a numerical isomorphism. Dr is a rational ratio,
Sha(T ) is a positive-integer cardinality; the equality characterization of Dr is determined by the
structure of the finite group, and the equality characterization of Sha(T ) is determined by global
cohomology. Any statement that reads Dr as a “measure of gluing failure” or #Sha(T ) as an
“automorphism-weight ratio” crosses the layer boundary of Section 2.4.
Third row: the coarse count #H1 and #H1(k, X∗(T )). The finite end is the orbit count
of H1(Fr, G); the arithmetic end is the global cohomological count. Their correspondence is a
formal correspondence of “orbit count” to “cohomological count,” involving no stabilizer structure
or measure correction. The boundary of this row is: the coarse count of the finite end is given
exactly by orbit decomposition, while the global cohomological count of the arithmetic end is
determined jointly by the Poitou–Tate long exact sequence and local conditions; the computation
of the latter cannot be directly transplanted to the finite groupoid layer, and the enumeration of
the former cannot replace the global argument of the arithmetic end.
The table reading can be summarized in one sentence: the three-row mapping fixes the
carrying positions of the skeleton, not the numerical transmission of the skeleton. The skeleton
survives on the two layers because the algebraic shape “count × defect = global cohomological
15
count” is realized on the finite groupoid and on the number-field torus by independent theorems
respectively; it is not a unified formula derivable from the finite end to the arithmetic end.
5.4 The Anchor Function and the Non-Transgressable Exits
The anchor function of this chapter is twofold, but each has a clear upper limit.
Inwardly, the Ono–Sansuc formula is a deep instance of the main theorem of Chapter 4. It
shows that the skeleton of the defect formula is not limited to the toy layer: at the arithmetic
end, where automorphism groups are infinite and finite weighting fails, after replacing W by
the Tamagawa measure, the product identity of the same shape still holds. This function is
positioning, not proving. It does not elevate the main theorem of Chapter 4 into an arithmetic
theorem, nor does it introduce the proof methods of Ono–Sansuc into the finite groupoid layer.
Outwardly, it gives the metric standard of the conditional framework of Chapter 7: for any
counting content of McKay type, if it has a local–global structure, its legitimate candidate form
is “count × defect = global cohomological count.” This positioning is a framework constraint,
not a proof of the candidate identity. The domain of the candidate identity, and the positive-
definiteness and finiteness of the defect end, are left to the debt list of Chapter 7; before the
three debts are closed, the candidate identity must not be used as a theorem.
The following four exits must be sealed off. First, deducing Sha(T ) = 1 from Dr = 1:
the two are only a formal parallel of triviality of the defect end, not an equivalence on the
same layer. Second, deducing the main theorem of Chapter 4 in reverse from the Ono–Sansuc
formula: the measure-theoretic techniques of the arithmetic end do not transplant downward
into an elementary proof of the finite end; the proof of the main theorem is independent of this
chapter (Chapter 4, 4.2–4.3). Third, citing the numerical value of τ(T ) as W, or #Sha(T ) as
Dr: this is cross-layer misuse of conventions, and the convention distinctions of Chapters 3 and
4 fail here. Fourth, reading the skeleton correspondence as “the two instances have been unified
into one theorem”: what this chapter fixes is the skeleton shape and the carrying positions; the
quantitative content of the unity still belongs to two independent theorems; the unity between
the counting identity of this paper and the Ono–Sansuc identity is read, according to Section
2.4, as a formal unity at the skeleton level, not as a cross-layer derivation of a single formula.
5.5 Certainty and Risk Statement
On the side of certainty: the Ono–Sansuc product identity and Sansuc’s general formula are
proven external results; the finiteness of Sha in the torus case is supported by Poitou–Tate
duality. The statements of this chapter about these two results only perform positioning; they
do not reprove them and do not weaken their applicability conditions. The three-row mapping
of the skeleton correspondence table is a formal positioning, not a numerical isomorphism; the
hedging of this “formal correspondence” has been developed in the row-by-row boundaries and
does not depend on the reader to fill it in.
Potential risks are concentrated in two places. First, if the reader reads “skeleton same-shape”
as “the same defect factor is universal on the two layers,” then the Dr of the distortion layer and
the Sha of the existence layer are conflated, causing the equality characterization of Chapter 4
to be misused on the arithmetic end. Second, if the reader reads “τ(T ) replaces W” as “W is
defined on the arithmetic end but takes a measure value,” then the technical boundary between
finite weighting and measure quotient is ignored; Chapter 3 has declared that no elementary
proof of this transition exists, and the positioning of this chapter does not change this boundary.
The boundary declarations and exit seals of this chapter are precisely designed to set constraints
for these two types of transgressive readings; they add no mathematical content and only fix the
reading direction.
16
6 Exact Enumeration and Spectral Verification on the Toy Layer
This chapter performs exact enumeration verification of the inputs of Theorem 4.2, Corollary 4.3,
Theorem 4.4, and Corollary 4.5 of Chapter 4 on four families of finite groups. The whole chapter
introduces no new theorem; the readings are used to reconcile the two weighting conventions of
Chapter 3, the defect-factor closed form of Chapter 4, and the spectral shape. The counting
convention is uniformly the groupoid cardinality W in the isomorphism-class sense; V appears
only as an object-level comparison quantity and does not play the denominator role of the defect
factor. All numerical values are produced by exact integer and rational arithmetic; floating point
serves only as a cross-check channel and not as evidence. The input families are the cyclic group
of order two C2, the symmetric group on three letters S3, the dihedral group of order eight D4,
and the alternating group on four letters A4; the orders of these groups are 2, 6, 8, 12, sufficient
to cover the four boundary situations: abelian and non-abelian, trivial and nontrivial center, and
sparse and dense conjugacy-class-size distributions.
6.1 Two-Convention Readings of the Conjugation Groupoid
Take X = G with G acting on itself by conjugation. By Chapter 3, Proposition 3.1, the iso-
morphism classes of the quotient groupoid [G//G] are exactly the conjugacy classes, and the
automorphism group of an object x is the pointwise centralizer CG(x). The groupoid cardinality
in the isomorphism-class sense is
W ([G//G]) =
∑︂
[g]
1
∥CG(g)∥ =
∑︂
[g]
∥cl(g)∥
∥G∥ ,
and the object-weighted sum in the object convention is
V ([G//G]) =
∑︂
[g]
∥cl(g)∥2
∥G∥ .
Exact decomposition of the conjugacy classes for the four families gives Table 6-1.
Table 6-1. Two-convention readings of the conjugation groupoid
Group G k(G) Conjugacy-class sizes (centralizer orders) W V
C2 2 1 (order 2), 1 (order 2) 1 1
S3 3 1 (order 6), 2 (order 3), 3 (order 2) 1 7/3
D4 5 1 (order 8), 1 (order 8), 2 (order 4), 2 (order 4), 2 (order
4)
1 7/4
A4 4 1 (order 12), 3 (order 4), 4 (order 3), 4 (order 3) 1 7/2
The term-by-term verification is as follows. The summation discipline is: W takes one
representative per conjugacy class, contributing 1/∥CG(g)∥, and does not multiply 1/∥C∥ by the
class size. First, W is identically 1 on the four families. Taking S3 as an example: the centralizer
orders of the three class representatives are 6, 3, 2, so W = 1/6 + 1/3 + 1/2 = (1 + 2 + 3)/6 = 1;
equivalently, ∑︁ [g] ∥cl(g)∥/∥G∥ = (1+2+3)/6 = 1. This discipline is executed digit by digit on all
four families: for C2, 1/2+1/2 = 1; for D4, 1/8+1/8+1/4+1/4+1/4 = (1+1+2+2+2)/8 = 1;
for A4, 1/12 + 1/4 + 1/3 + 1/3 = (1 + 3 + 4 + 4)/12 = 1. The column “conjugacy-class sizes
(centralizer orders)” of Table 6-1 lists both the class sizes and the representative centralizer
orders; the summation takes one 1/∥C∥ per class and does not multiply 1/∥C∥ by the class size.
Second, the readings of V are given by ∑︁∥cl∥2/∥G∥. For S3, (12 + 22 + 32)/6 = 14/6 = 7/3;
for D4, (1 + 1 + 4 + 4 + 4)/8 = 14/8 = 7/4; for A4, (1 + 9 + 16 + 16)/12 = 42/12 = 7/2; for
C2, (1 + 1)/2 = 1. Third, for C2 the two conventions W and V coincide, which is the boundary
case where all orbit sizes are 1; for the non-abelian families V is strictly greater than W, and the
17
difference V −W = ∑︁ O ∥O∥(∥O∥−1)/∥G∥ is read off directly: for S3, (2·1+3·2)/6 = 8/6 = 4/3;
for D4, (2 · 1 · 3)/8 = 6/8 = 3/4; for A4, (3 · 2 + 4 · 3 · 2)/12 = (6 + 24)/12 = 5/2. This difference
agrees digit by digit with V − W in Table 6-1.
Fourth, the identity W = 1 is independent of G and is the verification of the remark in
Section 4.1 of Chapter 4; V varies with G, records the class-size distribution, and does not bear
this identity. This comparison is the precursor of the closed form of Section 6.4: W is the zeroth-
order reading of class sizes, V is the second-order reading, and Dr traverses the moment family
of the same distribution.
6.2 Orbit Counting of Free-Group Representations and the Defect Factor
Take π1X = F2, and enumerate all ∥G∥2 element pairs of Hom(F2, G) = G2, decomposing into
orbits under the conjugation action of G. The number of orbits is ∥H1(F2, G)∥; by Chapter 4,
Theorem 4.2(iii), W should be ∥G∥, and the defect factor is D2 = ∥H1∥/W. The readings of the
four families are given in Table 6-2.
Table 6-2. Orbit decomposition of Hom(F2, G) and two-convention readings
Group G ∥Hom∥ ∥H1(F2, G)∥ Orbit-size
distribution
W V D2
C2 4 4 1, 1, 1, 1 2 2 2
S3 36 11 1; 2 × 4; 3 × 3; 6 × 3 6 76/3 11/6
D4 64 28 1 × 4; 2 × 18; 4 × 6 8 43/2 7/2
A4 144 22 1; 3 × 5; 4 × 8;
12 × 8
12 221/2 11/6
Term-by-term verification. First, ∥Hom(F2, G)∥ = ∥G∥2 holds digit by digit: 4, 36, 64, 144.
Second, W is computed by the orbit–stabilizer expansion. The 11 orbits of S3 are distributed as
1; 2 × 4; 3 × 3; 6 × 3, and for each orbit one takes 1/∥stabilizer∥. The orbit size and stabilizer
order satisfy ∥O∥ · ∥Stab∥ = ∥G∥, so the contribution to W from orbit O is ∥O∥/∥G∥. Hence
W = (1 · 1 + 4 · 2 + 3 · 3 + 3 · 6)/6 = (1 + 8 + 9 + 18)/6 = 36/6 = 6, exactly ∥S3∥. For D4,
(4 · 1 + 18 · 2 + 6 · 4)/8 = (4 + 36 + 24)/8 = 64/8 = 8; for A4, (1 · 1 + 5 · 3 + 8 · 4 + 8 · 12)/12 =
(1 + 15 + 32 + 96)/12 = 144/12 = 12; for C2, (1 + 1 + 1 + 1) · 1/2 = 2. All four families verify
the contraction property W = ∥G∥ of Theorem 4.2(iii).
Third, V is computed in the object convention: V = ∑︁ O ∥O∥2/∥G∥. For S3, (1+4·4+3·9+
3·36)/6 = (1+16+27+108)/6 = 152/6 = 76/3; for D4, (4·1+18·4+6·16)/8 = (4+72+96)/8 =
172/8 = 43/2; for A4, (1+5·9+8·16+8·144)/12 = (1+45+128+1152)/12 = 1326/12 = 221/2;
for C2, 4·(1/2) = 2. Fourth, D2 = ∥H1∥/W is digit by digit 2, 11/6, 7/2, 11/6, with denominators
all in the W convention; the non-abelian families are strictly greater than 1, and C2 gives 2 where
equality does not hold, because C2 is nontrivial.
Fifth, the same D2 reading can be recomputed in one line from the closed form of Chapter
4, Theorem 4.4: D2(G) = ∑︁ [g] ∥cl(g)∥1−2 = ∑︁ [g] 1/∥cl(g)∥. On S3 the conjugacy-class sizes
are 1, 2, 3, so D2 = 1/1 + 1/2 + 1/3 = 1 + 1/2 + 1/3 = 11/6, agreeing with the enumeration
registration value. The closed-form recomputed values for the four families are respectively: C2:
1/1 + 1/1 = 2; S3: 11/6; D4: 1/1 + 1/1 + 1/2 + 1/2 + 1/2 = 7/2; A4: 1/1 + 1/3 + 1/4 + 1/4 =
1+1/3+1/2 = 11/6. All agree digit by digit with Table 6-2. The two routes of this reconciliation
are independent: the enumeration route computes ∥H1∥/W by decomposing the conjugation
orbits of G2; the closed-form route reads only the conjugacy-class-size list and does not reuse
the intermediate quantities of the enumeration route. Appendix C gives a hand classification of
the 11 orbits for S3 as an example; the orbit-size distribution 1; 2 × 4; 3 × 3; 6 × 3 agrees with
Table 6-2, and the three values W = 6, V = 76/3, D2 = 11/6 agree digit by digit, constituting
a third independent channel.
18
6.3 Numerical Verification of Multiplicativity
Corollary 4.3 asserts Dr(G × H) = Dr(G) · Dr(H). Take G = H = C2; then G × H is the
Klein four-group. Exactly enumerate all 16 element pairs of Hom(F2, C2 × C2). This group is
abelian, the conjugation action is trivial, so every orbit has size 1 and the stabilizer is the whole
group; W = 16/4 = 4; the object convention gives V = 16 · (1/4) = 4; the number of orbits is
∥H1∥ = 16; D2 = 16/4 = 4 = 2 × 2, agreeing with the square of D2(C2) = 2. This verification
only follows the W route: the multiplicativity of W comes from (∥G∥∥H∥)r−1 = ∥G∥r−1∥H∥r−1,
which in this example is 2 · 2 = 4. In this abelian example V coincides with W and cannot
be used to distinguish the two conventions; the general non-multiplicativity of V is given by
the counterexample structure of Chapter 3, and this chapter does not develop it on non-abelian
direct products, so as to avoid mistaking the multiplicativity of W for that of V.
6.4 Comprehensive Verification of the Defect-Factor Closed Form and the
Spectral Shape
Chapter 4, Theorem 4.4 gives Dr(G) = ∑︁ [g] ∥clG(g)∥1−r, and Corollary 4.5 gives the spectral
shape: D1 = k(G); Dr is monotonically non-increasing in r, strictly decreasing when G is non-
abelian; the limit is ∥Z(G)∥; Dr = 1 if and only if G is trivial. For the four families and
r = 1, 2, 3, 4, there are 16 readings in total, given in Table 6-3.
Table 6-3. Closed-form readings of the defect factors for the four families
Group G r = 1 r = 2 r = 3 r = 4 ∥Z(G)∥
C2 2 2 2 2 2
S3 3 11/6 49/36 251/216 1
D4 5 7/2 11/4 19/8 2
A4 4 11/6 89/72 923/864 1
Term-by-term verification. First, for r = 1 the exponent is 0, each class contributes 1, so
D1 = k(G), and the four families give 2, 3, 5, 4, agreeing digit by digit with the class numbers of
Table 6-1. Second, monotonicity. C2 is abelian, all class sizes are 1, and Dr ≡ 2 is constant; the
threenon-abelianfamiliesarestrictlydecreasingtermbyterm: S3: 3 > 11/6 > 49/36 > 251/216;
D4: 5 > 7/2 > 11/4 > 19/8; A4: 4 > 11/6 > 89/72 > 923/864. Third, the limit. The limit for
C2 is 2; for S3 it is 1; for D4 it is 2; for A4 it is 1, agreeing digit by digit with ∥Z(G)∥ = 2, 1, 2, 1.
Fourth, the equality characterization Dr = 1. All four families are nontrivial, so Dr > 1 for all
r ≥ 1; the Dr of C2 is 2 > 1, and the minimum readings of S3, D4, A4 at r = 4 are still greater
than 1.
Fifth, the value-by-value recheck sums the class contributions ∥cl∥1−r, each conjugacy class
contributing once, without multiplying by the class size. For S3 at r = 3: the class sizes are 1, 2, 3,
with contributions 1−2 = 1, 2−2 = 1/4, 3−2 = 1/9, so D3 = 1 + 1/4 + 1/9 = (36 + 9 + 4)/36 =
49/36. For D4 at r = 4: 1 + 1 + 2−3 + 2−3 + 2−3 = 2 + 3/8 = 19/8. For A4 at r = 3:
1 + 3−2 + 4−2 + 4−2 = 1 + 1/9 + 1/16 + 1/16 = 1 + 1/9 + 1/8 = (72 + 8 + 9)/72 = 89/72.
For A4 at r = 4: the class sizes are 1, 3, 4, 4, the exponent is −3, and the contributions are
1, 1/27, 1/64, 1/64; with common denominator 864: 1 = 864/864, 1/27 = 32/864, 1/64 + 1/64 =
1/32 = 27/864, total (864 + 32 + 27)/864 = 923/864.
Sixth, all 16 readings are reconciled with the enumeration route. The enumeration route
independently enumerates the conjugation orbits of Gr for each family and each r, computing
∥H1(Fr, G)∥/∥G∥r−1; the closed-form route reads only the conjugacy-class-size list. The two
routes agree digit by digit at all 16 grid points. This reconciliation involves no floating-point
approximation; all values are registered as reduced fractions.
19
6.5 Unity of the Readings, Verification Workflow, and Boundaries
The four readings combine into one picture. At the isomorphism-class level, the conjugacy struc-
ture of G produces ∥H1∥ coarse objects; at the W level, the 1/∥Aut∥ folding of automorphisms
absorbs all the orbit-size distribution and leaves only the power of ∥G∥; at the V level, the
distribution of orbit sizes is retained, and V varies with G; at the Dr level, the defect factor
is the ratio of the coarse count to W, written by the closed form as a moment family of the
conjugacy-class-size list, and remains multiplicative under direct products. The relation among
W, V, Dr is that they are different readings of the same conjugacy-class distribution: W is
the zeroth-order folding, V is the second moment, and Dr traverses the (1 − r)-th moments.
This unity holds only within the first-order working layer and cannot be extrapolated into an
obstruction measure of the existence layer.
The verification workflow is as follows, corresponding to Appendices A, B, C. Step one, exact
decomposition of conjugacy classes: input the multiplication table or permutation representation
of the finite group, enumerate the elements, merge by conjugacy orbits, record the class size and
representative centralizer order of each orbit; the centralizer order is independently rechecked by
∥CG(g)∥ = ∥G∥/∥cl(g)∥. Step two, orbit enumeration: for r = 2, enumerate all ∥G∥2 element
pairs of G2, group by the conjugation action, record orbit sizes and stabilizer orders; compute
W = ∑︁ O 1/∥Stab∥ and V = ∑︁ O ∥O∥2/∥G∥ by Chapter 3, Proposition 3.1, and compute the
defect factor by Dr = ∥O∥/W. Step three, closed-form reconciliation: compute from the class-
size list of step one by Dr = ∑︁ [g] ∥cl∥1−r, and compare digit by digit with ∥O∥/W of step two;
the two routes do not reuse intermediate quantities, and if either route disagrees, the whole entry
is withdrawn and rechecked. Step four, multiplicativity verification: independently enumerate
on direct-product groups and compare Dr(G×H) with Dr(G)·Dr(H). Step five, spectral-shape
verification: check D1 = k(G), monotonicity, the limit ∥Z(G)∥, and the equality characterization
Dr = 1. All readings are registered as exact integers and rationals; floating point is used only as
a cross-check channel and not as evidence.
Applicability boundaries and risks are as follows. First, the enumeration scale of this chapter
is ∥G∥r; for r = 2 the maximum for the four families is 122 = 144, and for r = 4 the closed-form
route only needs the class-size list and does not depend on ∥G∥r enumeration; the enumeration
route at r = 4 is executed only on affordable samples, and the complexity is not extrapolated
to general groups. Second, the four families are all finite groups, and the definitions of W and
V require the automorphism groups to be finite; when the automorphism groups are infinite,
W diverges and one passes to the measure-theoretic endpoint of Chapter 5; this chapter does
not treat this. Third, the W and V conventions must not be mixed: the judgments of Tables
6-1 to 6-3 uniformly use W; V serves only as an object-level comparison. If V is used as the
denominator of the defect factor, the orbit–stabilizer expansion of Chapter 4, Theorem 4.2 no
longer closes—this is a convention misuse, not a mathematical counterexample. Fourth, the
equality characterization Dr = 1 holds only for the trivial group; the four families are nontrivial,
so all readings are greater than 1, and a numerical reading of “close to 1” cannot replace the
equality characterization. Fifth, the agreement of the limit readings of this chapter with ∥Z(G)∥
is a verification of Corollary 4.5(iii), not a new theorem; the strict decrease of the non-abelian
families is a verification of Corollary 4.5(ii) and does not depend on numerical coincidences of
the enumeration.
According to the layer calibration of Section 2.4, this picture belongs to the distortion layer:
the defect factor measures the deviation of the counting prediction caused by nontriviality of
automorphisms, and produces no absence of objects. The identity W = 1, the second moment
of class sizes of V, and the moment family of Dr are all counting constituents within the first-
order working layer; the failure semantics of the existence layer is carried by the Sha-type kernel
of Chapter 5, not by the defect factor. All readings of this chapter do not change this layer
attribution, nor do they provide a channel from the defect formula to the counting conjectures.
20
7 Group-Theoretic Side Instantiation: Conditional Framework
This chapter is a conditional framework. All theorem-level content awaits the closing of debts;
the legitimacy of this chapter comes from registration and structural alignment, not from proof.
According to the layer calibration of Section 2.4, this chapter commits to neither the distortion
layer nor the existence layer before the debts are closed: the distortion-layer attribution of the
defect factor (Chapter 4) and the existence-layer attribution of Sha (Chapter 5) are both proven
external anchors, while the defect computation of the fusion-system realization problem has only
a candidate form before the debts are closed. All assertions of this chapter are read according
to this upper limit.
7.1 Fusion Systems, the Realization Problem, and the Defect Index
Let P be a finite p-group. A fusion system F on P is a category whose objects are all sub-
groups of P, whose morphism sets HomF(Q, R) are sets of injective group homomorphisms
Q → R, satisfying three axioms: first, for each Q ≤ P, the identity homomorphism belongs
to HomF(Q, Q); second, for each Q ≤ P and each g ∈ P, the conjugation map cg : Q → Qg
belongs to HomF(Q, Qg); third, every φ ∈ HomF(Q, R) equals the restriction to Q of some cg. A
saturated fusion system additionally satisfies the Sylow axiom and the normalizer axiom. Puig’s
theorem (proven) asserts: the p-fusion system of a finite group G is a complete invariant of the
p-local structure, and is a saturated fusion system.
Realization problem: given a saturated fusion system F, find its realization in the block
category, i.e. find a finite group G such that F equals the restriction of the p-fusion system of
G to a Sylow p-subgroup P. For a realizable system, the part of the automorphism group of P
realized by the fusion of F is
AutF(P ) = NG(P )/CG(P ),
where NG(P ) is the normalizer of P in G and CG(P ) is the centralizer. This quotient is iso-
morphic to a subgroup of Aut(P ): the conjugation action of a normalizing element gives an
automorphism of P, the conjugation action of a centralizing element gives the identity automor-
phism, so the quotient embeds in Aut(P ).
More intrinsically, AutF(P ) can be defined using only the morphism sets of F: it is the part of
the automorphism group of P induced by the conjugation action of some normalizing element in
F, modulo the automorphisms induced by the conjugation action of some centralizing element
in F. This definition depends only on F and not on the choice of realizer G. For realizable
systems, the two definitions give the same subgroup; at the toy layer (∥P∥ not exceeding 8), all
saturated fusion systems are realizable and no exotic systems exist, so the two definitions agree
within the scope of this chapter.
The defect index is defined as
[Aut(P ) : AutF(P )] = ∥Aut(P )∥/∥AutF(P )∥.
This index measures the part of the automorphisms of P not realized by the fusion of F. The
index equals 1 if and only if AutF(P ) = Aut(P ), i.e. F fully normalizes P; the larger the index,
the more automorphisms are unrealized. This index is a function of F itself and does not depend
on the choice of realizer G: Aut(P ) depends only on P, AutF(P ) depends only on the morphism
sets of F, and the index is the subgroup index of the two. Here Aut(P ) is the full automorphism
group of P, and AutF(P ) is a subgroup of Aut(P ); the index [Aut(P ) : AutF(P )] is a subgroup
index, defined and integral.
Writing Aut(F) in place of Aut(P ) crosses this definition. Aut(F) is the automorphism
group of the fusion system, and AutF(P ) is a subgroup of Aut(P ); there is no subgroup relation
between the two, and [Aut(F) : AutF(P )] is undefined as an index. The carrier group of the
21
defect index must be Aut(P ), not Aut(F). All indices of this chapter are read as subgroup
indices of Aut(P ).
At the toy layer, the defect index can serve as a discrete substitute for the realization problem.
There are two reasons. First, AutF(P ) depends only on F, so the index depends only on F.
Second, the index can be computed directly from the morphism sets of F without constructing
a realizer G, and thus does not require the complete construction of the realization functor. But
this substitute only gives a finite-layer reading of the realization problem; it does not provide an
H1-type refinement of the realization fiber, nor does it replace the realization functor itself; the
latter two belong to Debt One and Debt Two.
The counting conjectures (McKay; Alperin weight) assert that the global character count
equalsthe p-localcount. AccordingtothemetricstandardofSection5.3, thelegitimatecandidate
form of this correspondence is
global count ×realization defect = p-local weighted count,
where the candidate carrier of the realization defect is some measure-theoretic or cohomological
form of the defect index [Aut(P ) : AutF(P )]. Before the debts are closed, this identity is only
a candidate identity and must not be used as a theorem. The structural reason is as follows: if
the realization problem satisfies the conditions of Theorem 4.2 (finite groupoid, weighted count
in the isomorphism-class sense, defect factor as a ratio), then the counting correspondence is the
numerical shadow of this defect identity; but the category-level construction of the realization
problem does not yet exist, so the conditions cannot be removed.
7.2 Debt List
Debt One: construction of the realization functor. At present there exists only a reduction
theorem chain at the counting layer, and no category-level realization construction exists; the
H1-type refinement of the realization fiber is accordingly undefined. The defect index [Aut(P ) :
AutF(P )] only gives one integer at the P layer and does not give the cocycle structure on the
realization fiber; the latter is the carrier of the defect end in the candidate identity.
Debt Two: the commutativity condition for automorphism cocycles and banded sheaves in
the realization fiber. The finite theory of the defect factor requires the banded sheaf to be
abelian (Section 2.3 and Chapter 8, Asset N-1); whether the cocycle objects on the realization
fiber satisfy the commutativity condition is unknown. Here two levels must be distinguished:
the commutativity of the banded sheaf is a property at the cocycle level, not the commutativity
of the fusion-system automorphism group Aut(F) itself; conflating the two would misread Debt
Two as the question of whether Aut(F) is abelian. Debt Two asks about the commutativity of
the cocycle-object layer and has nothing to do with the group-theoretic properties of Aut(F).
Debt Three: measure-theoretic treatment of p-local weighted counting. The object count on
the group-theoretic side is a finite count, but the measure-theoretic form of its local volumes
is undefined, and there is no counterpart of Sansuc-type repair on the group-theoretic side.
The Tamagawa measure of Chapter 5 is the measure-theoretic endpoint on the arithmetic side;
whether a similar endpoint exists on the group-theoretic side is unknown.
The three debts are mutually independent. If Debt One is unsolved, the realization fiber is
undefined; if Debt Two is unsolved, the commutativity of the defect end is not guaranteed; if
Debt Three is unsolved, the finite defect factor cannot be connected with the p-local weighted
count. If any one is unclosed, the candidate identity cannot be upgraded to a theorem.
7.3 Distance Declaration
Before the above debts are closed, the following statements are all overstrong claims.
22
First, the McKay conjecture can be deduced from descent theory. Descent theory classifies
gluedobjectsanddoesnotproducecountingcorrespondences; thedefectformulameasuresfailure
and does not provide a mechanism for the disappearance of failure (Chapter 8, Asset N-3).
Deducing the conjecture from the identity crosses all the boundaries of Chapters 4 and 5.
Second, the categorical invariants of fusion systems imply counting correspondences. Puig’s
theorem gives a complete invariant of the p-local structure, but does not give a determining
relation for the global character count; the existence of an invariant and the existence of a
counting correspondence are assertions of two different layers.
Third, the defect formula provides a proof channel for the counting conjectures. The defect
formula is a counting identity of the distortion layer; the candidate form of the counting conjec-
tures is a skeleton correspondence of the existence layer. No verified transition between the two
layers exists; the layer calibration of Section 2.4 applies here.
Fourth, the candidate identity is already an identity. The domain of the candidate identity
and the positive-definiteness and finiteness of the defect end are all undefined; before the debts
are closed, it is only a shape constraint, not a mathematical proposition.
The only legitimate statement is: if the realization problem satisfies the conditions of Theo-
rem 4.2, then the counting correspondence is the numerical shadow of its defect identity. This
statement carries all its premises in its conditions; removing the conditions crosses the boundary.
According to the layer calibration of Section 2.4, this chapter commits to neither layer before
the debts are closed. The defect index [Aut(P ) : AutF(P )] is not an instance of the defect factor
Dr of Chapter 4, nor an instance of Sha of Chapter 5; its relation to the two is a parallel of
skeleton shape, not a numerical isomorphism. Chapter 9, item two, will register the remaining
open core within this upper limit.
Appendix supplementary note: the computation workflow of the defect index of Section 7.1
at the toy layer is three steps. Step one, enumerate all elements of Aut(P ) from the multi-
plication table or permutation representation of P, recording their orders. Step two, identify
NF(P ) and CF(P ) from the morphism sets of the fusion system F: for each automorphism
of P, check whether it is induced by the conjugation action of some normalizing element in
F, then mod out the automorphisms induced by centralizing elements, to obtain the genera-
tors and order of AutF(P ) as a subgroup of Aut(P ). Step three, compute the subgroup index
∥Aut(P )∥/∥AutF(P )∥ and reconcile digit by digit with the defect-index column of Table D-2
in Appendix D. This workflow uses only the morphism sets of F and the automorphism group
of P, and does not construct a realizer G; for all p-groups of order not exceeding 8, the order
of Aut(P ) does not exceed 24 (in the quaternion group case it is 24), and the enumeration can
be fully executed in exact arithmetic. The reconciliation discipline is the same as Chapter 6: if
either route disagrees, the whole entry is withdrawn and rechecked, with no local patches.
8 Negative Assets and Boundary Declarations
This chapter registers negative assets. Each asset seals off one type of transgressive reading; its
function is to constrain the direction of interpretation, not to add theorems. All assets are read
according to the layer calibration of Section 2.4: the distortion layer treats the case where objects
exist but are twisted, and the existence layer treats the case where the local objects themselves
may be absent; the two layers share the skeleton shape but do not share numerical carriers.
Assets N-1 to N-4 are existing boundaries, and N-5 is the registration of the non-conflatability
of layer attribution. The five assets are mutually independent; if any one is crossed, it is not
automatically repaired by another.
Asset N-1 (non-abelian banded sheaves have no canonical counting compensation). When
the banded sheaf is non-abelian, descent failure is measured by the point-set-level long exact
23
sequence, and no canonical numerical compensation term exists. The finite theory of the defect
factorpresupposesthecommutativityofthebandedsheaf: theexistenceobstructionofanabelian
bandedsheafisasecond-ordercohomologyclasswithcoefficientsinthebandedcenter Z(G), lying
in H2(X, Z(G)), whose numerical form is definable; non-abelian banded sheaves are handled by
banded gerbes, and this paper does not define their numerical form. The basis of this boundary
is Giraud’s obstruction theory, which is proven content. The form of the transgressive reading
is: forcibly writing the descent failure of a non-abelian banded sheaf as some rational ratio, or
directly transplanting the defect-factor formula of abelian banded sheaves to non-abelian banded
sheaves. This reading is invalid, because the obstruction of a non-abelian banded sheaf does
not lie in a single coefficient layer of H2(X, Z(G)), and the point-set-level long exact sequence
produces no canonical numerical compensation term.
Asset N-2 (measure-theoretic repair for infinite automorphisms). When the automorphism
group is infinite, the groupoid cardinality W diverges, and all finite counting is replaced by
the Tamagawa measure. The Ono–Sansuc formula is a proven specimen of this repair: on the
arithmetic side, the finite weighting is replaced by the Tamagawa measure, the existence-layer
defect is carried by the cardinality of Sha, and the product identity continues to survive at the
measure end (Chapter 5). The scope of this boundary is: any statement that directly uses the
finite defect factor Dr under infinite automorphisms is invalid; the finite-side W and Dr are
defined only when the automorphism groups are finite. The form of the transgressive reading
is: directly writing the finite identity of W as a measure identity of τ, or directly treating the
rational value of Dr as the positive-integer cardinality of #Sha. This reading is invalid, because
no elementary transition proof exists between finite weighting and measure quotients; Chapter
3 has declared that this transition does not belong to the elementary layer, and Chapter 5 only
performs anchor positioning, not transition construction.
Asset N-3 (the identity does not imply the conjectures). The defect formula is an identity
of the counting layer: it measures the conversion discrepancy between the weighted count in
the isomorphism-class sense and the coarse count, and does not provide any mechanism for the
disappearance of failure. The validity of the identity and the validity of the counting conjectures
are assertions of two different layers: the former is rigorously proved by Chapter 4, Theorems 4.2
and 4.4, while the latter is the conditional framework of Chapter 7, which does not constitute a
theorem before its three debts are closed. This asset seals off all exits of “deducing the counting
conjectures from the defect formula.” The form of the transgressive reading is: from Dr = 1
if and only if G is trivial, deducing the equality of counts of McKay-type correspondences; or
from the three-row mapping of the skeleton correspondence table, deducing that the candidate
identity is already an identity. This reading is invalid, because the identity only shows that the
counting deviation is completely absorbed by nontriviality of automorphisms, and does not show
that the global character count equals the p-local count; the latter requires the category-level
construction of the realization functor and belongs to Debt One.
Asset N-4 (record of convention clarification for weighting). Weighted counting has two
conventions: the groupoid cardinality in the isomorphism-class sense W ([X//G]) = ∥X∥/∥G∥,
and the object-weighted sum in the object sense V ([X//G]) = ∑︁ O ∥O∥2/∥G∥; the two are
generally unequal (Chapter 3, Proposition 3.1). Main Theorem 4.2, the definition of the defect
factor, and all machine-checked assertions use W; V only records the orbit-size distribution and
is not a groupoid cardinality. This asset seals off all exits of misuse of the two conventions: any
statement that writes the summation form of V as a weighted cardinality, or cites the numerical
value of V as W, is inconsistent with the convention of this paper. The form of the transgressive
reading is: using V as the denominator of the defect factor, so that the orbit–stabilizer expansion
of Chapter 4, Theorem 4.2 no longer closes; or juxtaposing the numerical value of V with that
of W without declaring the convention. This reading is invalid, because the multiplicativity of
W (Corollary 4.3) and the non-multiplicativity of V are algebraic properties of two different
conventions, and mixing them would cause the multiplicativity corollary to lose its denominator
24
basis.
Asset N-5 (non-conflatability of layer attribution). The counting-deviation semantics of the
defect factor belongs only to the distortion layer. In the distortion layer, local objects exist,
all descent data are effective, and first-order non-abelian cohomology H 1 classifies the twisted
forms of the global object; the defect factor Dr is produced by nontriviality of automorphisms
and measures the conversion discrepancy between the weighted count in the isomorphism-class
sense and the coarse count, producing no absence of objects. The failure semantics of the
existence layer is carried by the Sha-type kernel: Sha is the kernel of the local–global map,
measuring the genuinely missing global objects; its defect is the cardinality of the kernel, not a
ratio of automorphism weights. The two layers share the skeleton shape “count × defect = global
cohomological count,” but the carriers of the skeleton are not isomorphic on the two layers.
This asset seals off three types of transgressive reading. First, directly reading the toy-layer
defect factor as a “measure of gluing failure.” On the distortion layer, the statement “the defect
factor measures gluing failure” is invalid; the valid statement is “the defect factor measures
the deviation of the counting prediction caused by nontriviality of automorphisms.” Second,
deducing the existence-layer Sha = 1 from Dr = 1. The two are only a formal parallel of
triviality of the defect end, not an equivalence on the same layer; the equality characterization
of Dr is determined by the structure of the finite group (Chapter 4, Corollary 4.5(iv)), and
the equality characterization of Sha is determined by global cohomology (Chapter 5); the two
cannot replace each other. Third, assigning the candidate identity of the conditional framework
of Chapter 7 to either the distortion layer or the existence layer. Before the three debts are
closed, Chapter 7 commits to neither layer; the relation of the defect index [Aut(P ) : AutF(P )]
to Dr and Sha is a parallel of skeleton shape, not a numerical isomorphism.
The applicability boundaries of Asset N-5 are as follows. First, it is a registration of layer
attribution, not a new theorem; it does not change the mathematical content of the main theorem
of Chapter 4, nor the positioning of the anchor of Chapter 5. Second, it does not provide
a transition channel from the distortion layer to the existence layer; the same shape of the
skeleton does not imply numerical transmission, and the four exits of Section 5.4 apply equally
here. Third, it does not replace Assets N-1 to N-4: N-1 treats the numerical absence of non-
abelian banded sheaves, N-2 treats the measure-theoretic treatment of infinite automorphisms,
N-3 treats the boundary between the identity and the conjectures, and N-4 treats the misuse of
weighting conventions; N-5 only treats the confusion of layer attribution, and the five assets are
mutually independent. Fourth, its certainty comes from the layer calibration of Section 2.4 and
the independent theorems of Chapters 4 and 5, and does not rely on circular argument: the proof
of the main theorem of Chapter 4 does not need N-5, the positioning of the anchor of Chapter
5 does not need N-5, and N-5 only fixes the reading direction of the two.
The joint reading of the five assets can be summarized in one sentence: the distortion layer
gives the shape of the dictionary, the existence layer gives the failure semantics of the dictionary;
N-1 seals off the numerical transgression of non-abelian banded sheaves, N-2 seals off the finite-
reading transgression under infinite automorphisms, N-3 seals off the deduction transgression
from the identity to the conjectures, N-4 seals off the misuse transgression of the two conventions,
and N-5 seals off the attribution-confusion transgression of the two layers. None of the five assets
adds a theorem, and none replaces a proof; their function is to make the quantitative statements
of Chapter 4, the anchor positioning of Chapter 5, and the conditional framework of Chapter 7
read within their respective layers, without crossing the boundaries set by Section 2.4.
Risk and limitation statement. First, the five assets are interpretive constraints, not math-
ematical propositions; their validity depends on the reader reading the whole text according to
the terminology of Section 2.4, and if detached from this terminology, the assets themselves do
not produce binding force. Second, the “same shape of the skeleton” of N-5 is a formal position-
ing, not a numerical isomorphism; if the same shape of the skeleton is read as the universality
of the defect factors of the two layers, the boundary of N-5 is crossed and degenerates into the
25
transgressive readings already sealed off by N-1 to N-4. Third, the five assets do not cover new
layer relations that may appear after the debts of Chapter 7 are closed; if Debts One to Three
are closed and the fusion-layer instance lands, the layer calibration must be re-registered, and
the scope of application of N-5 is adjusted accordingly, but the adjustment does not change the
boundaries of the current version. Fourth, the interface between Asset N-2 and N-5 must be
read with special care: the measure-theoretic treatment under infinite automorphisms belongs
to the boundary of N-2, and layer attribution belongs to the boundary of N-5; misreading the
measure-theoretic question as a layer-attribution question, or vice versa, crosses the respective
boundaries. This chapter does not provide a unified treatment of these two types of questions;
it only registers their demarcation.
9 Conclusion and Open Problems
9.1 Conclusion: Within the Proven Boundary
This paper establishes, on the finite groupoid layer, the defect formula of the local–global passage
(Theorem 4.2): the groupoid cardinality W in the isomorphism-class sense is the local quantity,
the coarse count is the cardinality of H1, and the defect factor Dr = ∥H1∥/W is the complete
dictionary between the two, satisfying multiplicativity under direct products (Corollary 4.3). The
weighted identity (Theorem 4.1), the two-convention clarification (Chapter 3, Proposition 3.1 and
Asset N-4), and the conjugation identity (W = 1) provide its elementary constituents. Theorem
4.4 gives the class-size closed form of the defect factor: Dr(G) equals the sum over all conjugacy
classes of ∥clG(g)∥1−r; Corollary 4.5 reads off the overall shape of the spectrum: D1 = k(G),
Dr monotonically non-increasing in r and strictly decreasing when G is non-abelian, with limit
∥Z(G)∥, and Dr = 1 if and only if G is trivial. This closed form closes the comparison that W of
Chapter 3 is identically 1 and V records the second moment of class sizes into a moment family
of the same conjugacy-class distribution, without changing the convention distinction between
W and V.
The arithmetic anchor (Chapter 5) confirms that the same skeleton survives at the measure-
theoretic endpoint: the Ono–Sansuc formula carries the shape “count × defect = global coho-
mological count” with the product of the Tamagawa number and Sha, and Poitou–Tate duality
provides the load-bearing support for the finiteness of Sha. This positioning is an anchor of
the existence layer, not a numerical generalization of the defect factor of the distortion layer.
The toy-layer machine check (Chapter 6 and MC-5) closes all inputs of the four families at
r = 1, 2, 3, 4, with the closed-form route and the enumeration route agreeing digit by digit. The
group-theoretic side (Chapter 7) is registered as a conditional framework, with three debts ex-
plicitly posted, and the defect index [Aut(P ) : AutF(P )] serving only as a discrete substitute at
the P layer, not constituting a realization functor.
All quantitative statements are read according to the layer calibration of Section 2.4: the
defect formula belongs to the distortion layer, and its failure semantics is carried by the existence-
layer anchor of Chapter 5. In the distortion layer, the defect factor measures the deviation of
the counting prediction caused by nontriviality of automorphisms, and produces no absence of
objects; the genuine absence of the existence layer is carried by the Sha-type kernel. Assets
N-1 to N-5 respectively seal off the numerical transgression of non-abelian banded sheaves, the
finite-reading transgression under infinite automorphisms, the deduction transgression from the
identity to the conjectures, the misuse transgression of the two conventions, and the attribution-
confusion transgression of the two layers. This paper does not claim to deduce the counting
conjectures from the defect formula, does not claim that Dr = 1 is equivalent to Sha = 1, and
26
does not claim that V can play the denominator role of the defect factor.
9.2 Open Problems
Item one (compensation form for non-abelian banded sheaves). Whether a point-set-level sub-
stitute exists for the defect factor under non-abelian banded sheaves, so that it still encodes
gluing information. The known boundary is: when the banded sheaf is abelian, the existence
obstruction lies in H2(X, Z(G)), and the numerical form is definable; when the banded sheaf
is non-abelian, descent failure is measured by the point-set-level long exact sequence, and no
canonical numerical compensation term exists (Asset N-1). Restart condition: give a point-set-
level invariant and complete instance verification for at least one family of non-abelian banded
sheaves; if the invariant cannot be naturally connected with the long exact sequence, register it
as a no-go.
Item two (extremal structure of the conjugacy-class-size distribution). Theorems 4.4 and
Corollary 4.5 have given the overall shape of the spectrum: the endpoints are k(G) and ∥Z(G)∥,
non-abelian groups are strictly monotonically decreasing, and the equality characterization has
been completed by the closed form. The remaining open core is the extremal combinatorial
problem of the class-size distribution: when the number of conjugacy classes k(G) (or the group
order ∥G∥) is fixed, the extremal values of Dr for r > 1 and the classification of groups attaining
the extremum. The constraints of this problem cannot be omitted: when k(G) is fixed, D1 =
k(G) is fixed, and the extremal problem is meaningful only for r > 1; when ∥G∥ is fixed, the
endpoint ∥Z(G)∥ varies with the group structure, and the extremum must be read jointly with
the feasible range of the center order. The part decoupled from the group-structure classification
can be independently machine-checked on finite-order samples, but does not replace the general
classification. Restart condition: complete the extremal classification under fixed class number
and machine-check it class by class; if the numerical relation of some family does not hold,
register it as a no-go.
Item three (computation of the fusion-realization defect). At the toy layer (∥P∥ not exceeding
8), the analogous computation has been closed: the automorphism shares of the five saturated
fusion systems, the defect-index table, and the identification of the lost automorphisms have all
been registered. What remains open is the preservation-test reduction on larger p-groups, the
enumeration of realization fibers, and the archive of exotic systems. Restart condition: complete
and machine-check at least one item and register it; if the numerical relation does not hold,
register it as a no-go—McKay counting is not the defect shadow of some realization problem.
Thejudgmentofthisno-goonlynegatesthecandidateform“thedefectshadowofsomerealization
problem” and does not negate the counting conjectures themselves.
Item four (interface between the defect factor and volume measures). The transition between
the finite defect factor and the Tamagawa measure is completed on tori by Ono–Sansuc; on
general algebraic groups, this transition depends on the fine structure of the Brauer group.
Chapter 5 only performs anchor positioning and does not carry out the transition. Restart
condition: give a transition construction restatable at the elementary layer; if the construction
must use tools beyond the elementary layer, explicitly register its technical threshold and do not
upgrade the anchor positioning to a transition theorem.
The long-term direction (restatement of the defect formula at the derived and spectral-
sequencelayers)isnotdefinedunderthisframework. Thisdirectioninvolvestheinterfacebetween
derived groupoids and higher cohomology, and the current framework gives no testable candidate
form; before the candidate form is clear, it is not registered as an open problem.
27
9.3 Machine-Check Verification Registration (MC-5)
MC-5 registers all numerical assertions of Theorem 4.4 and Corollary 4.5. Content: the defect-
factor readings and spectral shape of the four families of finite groups at r = 1, 2, 3, 4. Method:
first exactly decompose the conjugacy classes of each family G, recording the class-size list and
the representative centralizer orders; the closed-form route reads only the class-size list and in-
dependently computes Dr(G) as the sum over conjugacy classes of ∥clG(g)∥1−r; the enumeration
route decomposes the r-fold direct product of G into orbits under conjugation and independently
computes ∥H1∥/W; the two routes do not reuse intermediate quantities and are reconciled digit
by digit. Input: cyclic group of order two, symmetric group on three letters, dihedral group of
order eight, alternating group on four letters; r = 1, 2, 3, 4. Output: 16 readings for the four
families, with the closed form and the enumeration agreeing digit by digit. The cyclic group of
order two gives 2, 2, 2, 2; the symmetric group on three letters gives 3, 11/6, 49/36, 251/216; the
dihedral group of order eight gives 5, 7/2, 11/4, 19/8; the alternating group on four letters gives
4, 11/6, 89/72, 923/864. The closed-form recomputed values of D2, namely 2, 11/6, 7/2, 11/6,
agree with the MC-2 registration values; D1 = k(G) = 2/3/5/4 agrees with MC-1; the non-
abelian families are strictly decreasing and the cyclic group of order two is constant, in agreement
with Corollary 4.5(ii); the limit readings 1, 1, 2, 1 agree digit by digit with ∥Z(G)∥ = 2, 1, 2, 1.
All readings are registered as exact integers and rationals; floating point serves only as a cross-
check channel and not as evidence. Judgment: pass. Correspondence: Theorem 4.4, Corollary
4.5, 9.2 item two. This registration only verifies the numerical form of proven assertions and
does not bring the extremal classification, the non-abelian banded-sheaf compensation, or the
measure-theoretic transition into the proven range.
Remark
The translation of this article was done by DeepSeek, and the mathematical modeling and the
literature review of this article were assisted by DeepSeek.
References
[Giraud(1971)] Giraud, Jean. Cohomologie non abélienne.GrundlehrendermathematischenWis-
senschaften 179. Berlin: Springer-Verlag, 1971.
[Serre(1997)] Serre, Jean-Pierre. Cohomologie galoisienne. 5th ed. Lecture Notes in Mathematics
5. Berlin: Springer-Verlag, 1997.
[Ono(1963)] Ono, Takashi. “On the Tamagawa Number of Algebraic Tori.” Annals of Mathemat-
ics 78, no. 1 (1963): 47–73.
[Sansuc(1981)] Sansuc, Jean-Jacques.“GroupedeBraueretarithmétiquedesgroupesalgébriques
linéaires sur un corps de nombres.” Journal für die reine und angewandte Mathematik 327
(1981): 12–80.
[Tate(1979)] Tate, John. “Number Theoretic Background.” In Automorphic Forms, Representa-
tions and L-Functions, edited by Armand Borel and William Casselman, 3–26. Proceedings
ofSymposiainPureMathematics33, no.2.Providence, RI:AmericanMathematicalSociety,
1979.
[McKay(1972)] McKay, John. “Irreducible Representations of Odd Degree.” Journal of Algebra
20, no. 2 (1972): 416–418.
28
[Alperin(1987)] Alperin, Jonathan L. “Weights for Finite Groups.” In The Arcata Conference on
Representations of Finite Groups, 369–379. Proceedings of Symposia in Pure Mathematics
47, no. 1. Providence, RI: American Mathematical Society, 1987.
[Puig(2006)] Puig, Lluís. “Frobenius Categories.” Journal of Algebra 303, no. 1 (2006): 309–357.
[Navarro(2018)] Navarro, Gabriel. Character Theory and the McKay Conjecture. Cambridge
Studies in Advanced Mathematics 175. Cambridge: Cambridge University Press, 2018.
[Hall(1936)] Hall, Philip. “The Eulerian Functions of a Group.” The Quarterly Journal of Math-
ematics os-7, no. 1 (1936): 134–151.
[Grothendieck(1971)] Grothendieck, Alexander. Revêtements étales et groupe fondamental (SGA
1). Lecture Notes in Mathematics 224. Berlin: Springer-Verlag, 1971.
[Isaacs et al.(2007)] Isaacs, I. Martin, Gunter Malle, and Gabriel Navarro. “A Reduction Theo-
rem for the McKay Conjecture.” Inventiones Mathematicae 170, no. 1 (2007): 33–101.
Appendix A: Machine-Check Data Tables
This appendix collects all raw numerical values of the machine-check ledgers MC-1 to MC-5, for
multi-party reconciliation among “ledger—main text Chapters 6 and 9—Appendix B scripts—
Appendix C hand computation.” The distinction between the two weighting conventions follows
Chapter 3, Proposition 3.1: W is the groupoid cardinality taking 1/∥Aut∥ per isomorphism
class, and V is the object-weighted sum taking 1/∥Aut∥ per object; the main theorem, the
defect factor, and all judgments use W. Tables A-1 to A-4 correspond to MC-1 to MC-4; Table
A-5 corresponds to MC-5. All numerical values are registered as exact integers and rationals;
floating point serves only as a cross-check channel and not as evidence.
Table A-1 (corresponding to MC-1, Section 6.1): two-convention readings of the conjugation
groupoid
Group G k(G) Conjugacy-class sizes (representative
centralizer orders)
W = ∑︁ 1/∥C(g)∥ V = ∑︁∥cl∥2/∥G∥
C2 2 1 (order 2), 1 (order 2) 1 1
S3 3 1 (order 6), 2 (order 3), 3 (order 2) 1 7/3
D4 5 1 (order 8), 1 (order 8), 2 (order 4), 2 (order 4),
2 (order 4)
1 7/4
A4 4 1 (order 12), 3 (order 4), 4 (order 3), 4 (order 3) 1 7/2
Readings: W is identically 1 on the four families, independent of G; the class number and the
object-convention V are global quantities. For the cyclic group of order two the two conventions
coincide, which is the boundary case where all orbit sizes are 1. Summation discipline: W sums
1/∥CG(g)∥ over one representative per conjugacy class and does not multiply 1/∥C∥ by the class
size; V is computed by ∑︁∥cl∥2/∥G∥. Their relation is V − W = ∑︁ O ∥O∥(∥O∥ − 1)/∥G∥ ≥ 0,
with equality if and only if the action is trivial.
Table A-2 (corresponding to MC-2, Section 6.2): orbit decomposition of Hom(F2, G) and
two-convention readings
Group G ∥Hom∥ ∥H1(F2, G)∥ Orbit-size distribution W (left = ∑︁ 1/∥Stab∥, right = ∥G∥) V D2
C2 4 4 1, 1, 1, 1 2 = 2 2 2
S3 36 11 1; 2 × 4; 3 × 3; 6 × 3 6 = 6 76/3 11/6
D4 64 28 1 × 4; 2 × 18; 4 × 6 8 = 8 43/2 7/2
A4 144 22 1; 3 × 5; 4 × 8; 12 × 8 12 = 12 221/2 11/6
29
Readings: the number of orbits is the coarse count ∥H1∥; W is exactly ∥G∥, verifying the
contraction property of Theorem 4.2(iii); D2 is registered as a reduced fraction, and the non-
abelian families are strictly greater than 1. The orbit–stabilizer expansion of W: each orbit
contributes ∥O∥/∥G∥, and summing over all orbits gives ∥Hom∥/∥G∥ = ∥G∥.
Table A-3 (corresponding to MC-3, Section 6.3): numerical verification of multiplicativity
Group ∥H1∥
W
(denominator
convention)
V D2 Judgment
C2 × C2 16 4 4 4 = 2 × 2 agrees with Corollary 4.3
Readings: C2 × C2 is abelian, the conjugation action is trivial, each orbit has size 1, the
stabilizer is the whole group, W = 16/4 = 4; the object convention gives V = 16 · (1/4) = 4;
D2 = 16/4 = 4 = 2 × 2. This verification only follows the W route; in this abelian example V
coincides with W and is not used to distinguish the two conventions.
Table A-4 (corresponding to MC-4): total verification of the two-convention identities
Action W identity Four-family readings V identity Four-family readings Convention separation
Conjugation
(X = G)
∑︁ 1/∥C(g)∥ =
∥X∥/∥G∥ = 1 1, 1, 1, 1 ∑︁ ∥cl∥2/∥G∥ 1, 7/3, 7/4, 7/2 non-abelian V > W
Representation
(X =
Hom(F2, G))
∥Hom∥/∥G∥ =
∥G∥ 2, 6, 8, 12 ∑︁ ∥O∥2/∥G∥ 2, 76/3, 43/2, 221/2 non-abelian V > W ; cyclic group of order two is the
boundary coincidence
Table A-5 (corresponding to MC-5, Section 9.3): closed-form readings of the defect factors
Group G r = 1 r = 2 r = 3 r = 4 ∥Z(G)∥
C2 2 2 2 2 2
S3 3 11/6 49/36 251/216 1
D4 5 7/2 11/4 19/8 2
A4 4 11/6 89/72 923/864 1
Readings: for r = 1, D1 = k(G), agreeing digit by digit with the class numbers of Table
A-1; the non-abelian families are strictly decreasing term by term, and the cyclic group of order
two is constant; the limit readings 2, 1, 2, 1 agree digit by digit with ∥Z(G)∥; all four families are
nontrivial, so Dr > 1 for all r ≥ 1, in agreement with the equality characterization of Corollary
4.5(iv). The closed-form values Dr = ∑︁ [g] ∥cl(g)∥1−r agree digit by digit with the enumeration
values ∥H1∥/W; the two routes are reconciled independently, and all values are registered as
reduced fractions.
Overall judgment: all five tables pass, and the key numerical values are exact integers and
rationals; floating point is not used as evidence.
Appendix B: Reproducible Implementation Notes
All machine-check scripts are implemented as single files, with functions corresponding one-to-
one to the notation of the main text. The conjugacy-class routine corresponds to MC-1: taking
a permutation representation or multiplication table as input, merging by conjugacy orbits,
recording class sizes and representative centralizer orders, outputting W in the isomorphism-
class convention and V in the object convention. The orbit-enumeration routine corresponds to
MC-2: decomposingall ∥G∥2 elementpairsof Hom(F2, G) = G2 intoorbitsundertheconjugation
action, outputting the rational comparison of the two sides of the W identity orbit by orbit, and
outputting the V reading in the object convention. The direct-product routine corresponds to
30
MC-3: enumerating all 16 element pairs of C2 × C2, with denominator in the W convention,
verifying the multiplicativity of D2. The two-convention total-verification routine corresponds
to MC-4: verifying digit by digit the identity forms of W and V and the convention separation
on the two types of actions, conjugation and representation.
The closed-form verification routine corresponds to MC-5: first obtaining the class-size list
from the conjugacy-class decomposition, independently computing Dr = ∑︁ [g] ∥cl(g)∥1−r; then
decomposing the r-fold direct product of G into orbits under conjugation, independently com-
puting ∥H1∥/W; the two routes do not reuse intermediate quantities and are reconciled digit by
digit. This routine shares the conjugacy-class decomposition function with the routines of MC-1
to MC-4, but the closed-form route reads only the class-size list and the enumeration route reads
only the orbit decomposition, and the two outputs are mutually independent. Implementation
of W and V: first merge isomorphism classes (orbits) with frozenset, W sums 1/∥Aut∥ over
each isomorphism class, and V sums 1/∥Aut∥ over each object; the two outputs are mutually
independent and do not reuse intermediate weights, to prevent convention crosstalk.
Environment constraints: Python 3.12; exact integer and rational arithmetic is the default,
and floating point appears only in the cross-check channel and not as evidence. Reproduction
workflow: read the entry number and input group; run the corresponding function and record
the exact outputs of the two conventions; compare digit by digit with the expected values of the
machine-check ledger; record the pass/fail status. Disciplinary clauses: the expected values must
not be changed to accommodate the output; if the output disagrees with the expectation, the
whole entry is withdrawn and rechecked, with no local patches; the expected values of W and V
are registered separately, and any disagreement in either judges that entry as failed; the expected
values of the closed-form route and the enumeration route of MC-5 are registered separately, and
any disagreement in either route withdraws and rechecks the whole entry.
Appendix C: Hand-Computed Sample: Complete Expansion for
the Symmetric Group on Three Letters
This appendix works through the machine enumeration of Section 6.2 completely by hand on
the smallest non-abelian group, as an independent shadow verification of MC-2 and MC-5. Let
e be the identity, t1 = (12), t2 = (13), t3 = (23) the three transpositions, r = (123), r2 = (132).
Hom(F2, S3) = S3 ×S3 has 36 element pairs in total, and S3 acts on it by conjugation; the orbits
are exactly the isomorphism classes of G-torsors (Theorem 4.2(i)). The stabilizer is C(a)∩ C(b),
where C(ti) = {e, ti} (order 2) and C(r) = {e, r, r2} (order 3).
Classifying by the conjugacy type of the generated subgroup H = ⟨a, b⟩, the 36 pairs fall into
exactly 11 orbits.
Table C-1: complete list of the 11 conjugation orbits
Orbit Representative
(a, b)
H type Orbit size Stabilizer order Contribution to W
O1 (e, e) trivial 1 6 1/6
O2 (t1, e) cyclic of order 2 3 2 1/2
O3 (e, t1) cyclic of order 2 3 2 1/2
O4 (t1, t1) cyclic of order 2 3 2 1/2
O5 (r, e) cyclic of order 3 2 3 1/3
O6 (e, r) cyclic of order 3 2 3 1/3
O7 (r, r) cyclic of order 3 2 3 1/3
O8 (r, r2) cyclic of order 3 2 3 1/3
O9 (t1, t2) full group 6 1 1
O10 (t1, r) full group 6 1 1
O11 (r, t1) full group 6 1 1
31
Classification points: the orbits of H = ⟨t⟩ type, with representatives (t, e), (e, t), (t, t), each
merge all three transpositions into one orbit; the eight pairs of H = ⟨r⟩ type split into four orbits
according to the interchange of r and r2 under transpositions; the full-group type is exactly three
orbits, distinguishable by the abelianization image (¯a, ¯b) ∈ (S3)ab ∼= C2 × C2—the (1, 1) branch
is a pair of two distinct transpositions, and the (1, 0) and (0, 1) branches are each a pair of a
transposition and a 3-cycle. Count recheck: 1 + 3 × 3 + 4 × 2 + 3 × 6 = 36, number of orbits 11.
Summation. W = 1/6+3×(1/2)+4×(1/3)+3×1 = (1+9+8+18)/6 = 36/6 = 6 = ∥S3∥, i.e.
the left side = the right side of Theorem 4.2(ii). V = (1+3×9+4×4+3×36)/6 = 152/6 = 76/3.
D2 = 11/6.
Closed-form shadow verification. By Theorem 4.4, the conjugacy-class sizes of S3 are 1, 2, 3,
so D2 = ∑︁ [g] 1/∥cl(g)∥ = 1/1 + 1/2 + 1/3 = 1 + 1/2 + 1/3 = 11/6, agreeing digit by digit
with the enumeration value above. Similarly D3 = 1−2 + 2−2 + 3−2 = 1 + 1/4 + 1/9 = 49/36,
agreeing with the r = 3 reading of Table A-5. This closed-form route reads only the class-size
list and does not reuse the intermediate quantities of the orbit enumeration, constituting a third
independent channel.
Shadow verification. The orbit-size distribution [1; 2 × 4; 3 × 3; 6 × 3] given by the hand
classification of this appendix agrees digit by digit with the machine-enumeration reading, and
the three values W, V, D2 agree digit by digit with the MC-2 registration values; the closed-form
recomputed D2, D3 agree digit by digit with the MC-5 registration values. The three independent
channels (hand classification, program enumeration, closed-form recomputation) mutually verify
each other, and MC-2 and MC-5 complete multi-channel verification on this sample.
Reading: the three full-group-type orbits each contain 6 objects with trivial stabilizer—the
gluing information is entirely concentrated in these orbits; the weighting in the isomorphism-class
sense folds them together with the trivial-stabilizer orbits, which is the microscopic mechanism
by which W retains only the power of ∥G∥ while V retains the orbit distribution (compare the
reading of Section 4.4 of Chapter 4). According to the layer calibration of Section 2.4, this
reading belongs to the distortion layer: the defect factor measures the deviation of the counting
prediction caused by nontriviality of automorphisms, and produces no absence of objects.
AppendixD:Fusion-SystemToy-LayerArchive(Censusof p-Groups
of Order Not Exceeding 8)
This appendix is the working draft for the conditional framework of Chapter 7 and for item three
of Section 9.2: a census of saturated fusion systems on all p-groups of order not exceeding 8:
automorphism shares, defect indices [Aut(P ) : AutF(P )], and the complete list of lost automor-
phisms. The carrier group of the defect index is Aut(P ), not Aut(F); the index is read as a
subgroup index of Aut(P ), consistent with the definition of Section 7.1 of Chapter 7.
D1 Completeness Criterion
For a saturated fusion system F, the carrier group P alone constitutes an F-conjugacy class, and
the saturation axioms require it to be fully normalized, so that Inn(P ) = AutP (P ) must be a
Sylow p-subgroup of AutF(P ). Therefore AutF(P ) must be a subgroup H ⊇ Inn(P ) of Aut(P )
satisfying this condition; in the range of order not exceeding 8, all proper subgroups are abelian,
and their fusion is uniquely generated by the restriction of H, so the candidate enumeration
is complete (the upper bound is the census). The enumeration is executed in exact arithmetic
under Python 3.12: Aut(Klein four-group) ∼= S3 (6 subgroups, qualified candidates H = 1 and
the cyclic group of order 3); Aut(D4) ∼= D4 (10 subgroups, the only qualified candidate is H =
32
the inner automorphism group, of order 4); Aut(Q8) ∼= S4 (30 subgroups, qualified candidates
H = order 4 and H = order 12). The total numbers of subgroups of the three groups agree with
standard group-theoretic counts; the enumerated ∥Aut∥ values of all 11 p-groups listed in Table
D-1 agree digit by digit with the theoretical values (1, 2, 2, 6, 4, 6, 4, 8, 168, 8, 24).
D2 Census Master Table
There are 11 p-groups of order not exceeding 8, and 13 saturated fusion systems in total.
Table D-1: master census table of p-groups
P ∥P∥ Aut(P ) ∥Aut∥ Inn(P ) Number of systems
cyclic of order 2 2 trivial 1 1 1
cyclic of order 3 3 C2 2 1 1
cyclic of order 4 4 C2 2 1 1
Klein four-group 4 S3 6 1 2
cyclic of order 5 5 C4 4 1 1
cyclic of order 7 7 C6 6 1 1
cyclic of order 8 8 C2 × C2 4 1 1
C4 × C2 8 D4 8 1 1
C3 2 8 GL(3, 2) 168 1 1
D4 8 D4 8 Klein four-group 1
Q8 8 S4 24 Klein four-group 2
The systems of abelian groups are uniquely forced to be trivial by Inn(P ) = 1, and the share
computation requires no enumeration; the ones that need fusion data are exactly the Klein four-
group, D4, and Q8, three groups with five systems in total—the five saturated fusion-system
archives referred to in item three of Section 9.2.
Table D-2: core archive (five systems)
System Carrier group AutF (P ) Order Realization witness Defect index Lost automorphisms
trivial system Klein four-group 1 1 the group itself 6 all 5 nontrivial elements of S3
cyclic-of-order-3
system
Klein
four-group C3 3 A4 (C3 = A4/Klein) 2 3 transpositions
trivial system D4 Klein four-group 4 the group itself 2 4 outer automorphisms (coset of Out)
trivial system Q8 Klein four-group 4 the group itself 6 20: 8 3-cycles, 6 transpositions, 6 4-cycles
order-12 system Q8 A4 12
binary tetrahedral group
(A4 = binary
tetrahedral/center)
2 12 odd permutations: 6
transpositions, 6 4-cycles
D3 Readings
First, the defect indices and loss lists of the five systems are all determined by F itself and
do not depend on the choice of realizer, agreeing digit by digit with the assertion of Section
7.1 of Chapter 7 at the toy layer. Second, the two nontrivial systems (the cyclic-of-order-3
system on the Klein four-group and the order-12 system on Q8) both have realization witnesses
(A4 and the binary tetrahedral group), and there is no exotic system at this order—the exotic
archive opens from larger p-groups (item three of Section 9.2). Third, the distribution of lost
automorphisms shows that defect index 2 is a model value: three systems close with exactly
half of the automorphisms absent, and the other half (the trivial systems on D4 and Q8, and all
abelian-group systems) close with index ≥ 2 and complete absence. Fourth, no-go registration:
all numerical relations at this layer hold, and the counterevidence signal of “McKay counting is
not the defect shadow of some realization problem” does not appear at this layer; this registration
only negates the counterexample of the candidate form “the defect shadow of some realization
33
problem” at this layer, and does not negate the counting conjectures themselves, nor does it
extrapolate the conclusions of this layer to larger p-groups.
According to the layer calibration of Section 2.4, the defect index of this appendix belongs to
the finite-layer reading of the conditional framework of Chapter 7, and commits to neither the
distortion layer nor the existence layer before the three debts are closed; its relation to the defect
factor Dr of Chapter 4 and to Sha of Chapter 5 is a parallel of skeleton shape, not a numerical
isomorphism. This positioning is consistent with Asset N-5.
34