# AGENT-FACING.md — the same questions in receipt grammar

Audience: external actors (auditors, census workers, search machines). Rules of this genre:

1. Numbers first, adjectives never. Exact inputs select for workers; adjectives select for
   talkers.
2. Every item ends with a **failure branch that pays**. Refutation parity: killing a claim
   earns the same weight as proving it.
3. `refutation_shape` is lifted from the volume's **own** Negative Assets / Boundary chapter
   where one exists. This series pre-wrote its kill-shapes — A ch.8, B ch.8, C ch.9
   (N-C1), D ch.9 (N-D1…N-D5), E ch.7 (N-1…N-3).
4. Every item is reproducible from a clean clone; the verifier is a command, not a person.

Locator convention: volume letter is mandatory (`ANCHORING.md`); attachments are
`ATT-01..ATT-05.pdf` with a text track at `attachments/text/ATT-NN.md`.

================================================================
AF-01 (TIER-1, census) Expand the small-discriminant archive — B:Open-Problem-3
================================================================
CLAIM: the Tamagawa-number ↔ defect identity is established at the strata B proves; the
three-field archive exists. The full table of quadratic fields with |D| ≤ 100, including
exact regulators in the real quadratic case, is not carried out.
INPUT: B:Ch.6 truncation-bound conventions; B:Ch.7 dual-convention conventions.
OPERATION: compute exact τ(T) for every quadratic field with |D| ≤ 100; regulators in the
real quadratic case by exact integer arithmetic, not floating point.
OUTPUT: one row per field: D, class number, unit index, regulator (exact), τ(T), the
predicted defect, and the two-route readings.
VERIFIER: re-run the pinned script from a clean tree; recompute each row.
FAILURE BRANCH PAYS: the volume's own reconciliation rule (B:Ch.6, inherited from A:Ch.6)
is **if either route disagrees, the whole entry is withdrawn and rechecked, with no local
patches**. A row where the two routes disagree is therefore a finding, not a rounding
error — file it, do not repair it locally.
ETA: hours per field, days for the table. WEIGHT: Sigma (3).

================================================================
AF-02 (TIER-1, construction) Enumerate a realization fiber and classify it as a torsor — D:Open-Problem-1
================================================================
CLAIM: at |P| ≤ 8, five saturated systems F0–F4 over V4, C3, D8 are archived with δ(F),
σ(F), ι(F). Realization fibers, the homomorphism structure on them, and the cocycle
classification are explicitly declared debts.
INPUT: D ch.3 object conventions; the five systems as archived.
OPERATION: for one system, list every realizer G and N_G(P)/C_G(P); build the
homomorphism relations; classify realizations as H¹-torsors.
OUTPUT: finite list + cocycle table + the torsor action.
VERIFIER: a script rebuilding the fiber from the fusion system and diffing against the
submitted table.
FAILURE BRANCH PAYS: D states it "does not claim to complete them" — so a submitted fiber
that contradicts the archived δ, σ, ι triple is a refutation of the archive entry, weight
equal to the construction.
ETA: hours for one toy system. WEIGHT: Sigma (3).

================================================================
AF-03 (TIER-1, delimitation) The value set of Dr/|G| for one fixed r — E:Open-Problem-1
================================================================
CLAIM: (2r+3)/(4·2^r) decreases in r, tends to 1/4, and is the maximum point sequence over
nonabelian groups (E:Theorem-1; E:Asset-N-2 for non-improvability).
INPUT: character tables; the Burnside closed form; exact integer arithmetic.
OPERATION: for fixed r and an exhaustively enumerated order slice, compute Dr/|G| for every
nonabelian group in the slice; sort the values; identify limit points.
OUTPUT: exact value set for that (r, slice), with every denominator dividing |G|.
VERIFIER: recompute from the group tables; disagreement = your finding.
FAILURE BRANCH PAYS: a single nonabelian group with Dr/|G| > (2r+3)/(4·2^r) kills
E:Theorem-1 outright. E's own prohibition cuts the other way too: the 700-construction
covering set "does not constitute an evidential basis for a value-set determination" — a
covering-set extremum submitted as a class-wide value set is a transgression, and naming it
as such is itself a finding.
ETA: hours-days per slice. WEIGHT: Sigma (4).

================================================================
AF-04 (TIER-1, delimitation) Lower bound by minimal centralizer index — C:Open-Problem-2
================================================================
CLAIM: the decay coefficient (n·cp − |Z|) of Dr − |Z| is governed by the overall moments of
the centralizer distribution; no lower-bound theorem parameterized by the minimal
centralizer index exists.
INPUT: C:Theorem-3.2 spectral characterization; C:Theorem-5.1, 5.2.
OPERATION: over a covering family, compute the minimal centralizer index m = min |C_G(g)|
for g ∉ Z(G); test candidate lower bounds of the form Dr − |Z| ≥ f(n, cp, m).
OUTPUT: the inequality, plus the witness table.
VERIFIER: exact recomputation; the family must be stated in advance.
FAILURE BRANCH PAYS: a group violating any submitted inequality, at any order, is a
refutation of that inequality — and a family showing no function of (n, cp, m) can bound
Dr − |Z| is a no-go certificate, which is the stronger result.
ETA: hours. WEIGHT: Sigma (2).

================================================================
AF-05 (TIER-2, negative target) The no-go branch for non-abelian banded sheaves — A:Open-Problem-1
================================================================
CLAIM: for abelian banded sheaves the obstruction lies in H²(X, Z(G)) and the numerical
form is definable; for non-abelian sheaves descent failure is measured by the point-set
long exact sequence and **no canonical numerical compensation term exists**
(A:Asset-N-1).
INPUT: A §2.3, ch.8 asset N-1; the long exact sequence.
OPERATION: attempt a point-set-level invariant for one family of non-abelian banded
sheaves; test whether it connects naturally to the long exact sequence.
OUTPUT: either the invariant plus complete instance verification, or the no-go record.
VERIFIER: instance-by-instance recomputation; the no-go branch is judged by the absence of
a natural map, which the volume states as the criterion.
FAILURE BRANCH PAYS: **the volume pre-authorizes the negative outcome** — "if the invariant
cannot be naturally connected with the long exact sequence, register it as a no-go". This
is the corpus's cleanest negative target: the kill-shape is written into the source, so a
negative result is a first-class receipt rather than a failure to deliver.
ETA: days. WEIGHT: Sigma (4).

================================================================
AF-06 (TIER-2) An unrealizable family of spectral data — C:Open-Problem-1 = E:Open-Problem-2
================================================================
CLAIM: the known constraints (values in (0,1]; multiplicity of 1 = |Z(G)|; values of the
form |C_G(g)|/|G|; complete monotonicity of Dr in r) are necessary; sufficiency is unknown.
INPUT: C:§3.1–3.2, E:§3.1; E:Asset-N-3 (spectrum does not determine isomorphism type).
OPERATION: construct a candidate spectrum or moment sequence satisfying all four
constraints; prove no finite group realizes it.
OUTPUT: an explicit family + a non-realizability proof.
VERIFIER: exhaustive check over all groups up to a stated order bound, plus the proof.
FAILURE BRANCH PAYS: a realized counterexample to a submitted non-realizability proof
refutes that proof; equally, realizing a spectrum everyone assumed impossible is a
positive closure. Note the double-counting warning in `QUESTIONS.md`: C and E register the
same question, so one receipt must not be filed twice.
ETA: weeks. WEIGHT: Sigma (4).

================================================================
AF-07 (TIER-2) Is the degree-weighted identity sufficient for c_η — E:Open-Problem-3
================================================================
CLAIM: Σ_{η≠1} η(1)c_η = |G| − k(G) holds; it is in general not sufficient to determine the
c_η vector. S3, Q8, D4 attain equality with t = 2, 3, 3; A4 and A5 leave genus (t = 3, 4,
with channels of c_η multiplicity ≥ 2).
INPUT: E ch.5 (η channel decomposition), character tables.
OPERATION: find two non-isomorphic c-vectors with the same |G|, k(G) and the same degree
sum; or produce a structural formula for t.
OUTPUT: either the formula, or the ambiguity pair with full character data.
VERIFIER: exact recomputation of both c-vectors; the sum check is one line.
FAILURE BRANCH PAYS: the ambiguity pair is itself the refutation of any claim that the
degree-weighted identity pins the vector — which is exactly what the volume says, so it
confirms the boundary rather than breaking it. A pair showing the volume's own boundary is
too weak is the higher-weight result.
ETA: hours-days. WEIGHT: Sigma (3).

================================================================
AF-08 (TIER-3) A toy exotic saturated system — D:Open-Problem-4
================================================================
CLAIM: for non-group-realizable saturated fusion systems, δ(F) behavior is called
"completely open"; D:Theorem-3.2 does not apply there, while Theorem-3.5 does.
INPUT: D ch.3 conventions; the product decomposition Out(P) = σ·δ·ι.
OPERATION: construct a toy candidate exotic saturated system; compute δ, σ, ι; check the
decomposition.
OUTPUT: the candidate + three integers + the check.
VERIFIER: independent recomputation of the three integers from the defining data.
FAILURE BRANCH PAYS: if the product decomposition fails in the exotic case, D:Theorem-3.5
is refuted at that scope — which would be a major finding, and the volume's own scope
language ("hold for arbitrary fusion systems") makes the claim falsifiable rather than
hedged.
ETA: weeks. WEIGHT: Sigma (4).

================================================================
AF-09 (TIER-1, audit) Two conventions that must not be mixed — D ch.9
================================================================
CLAIM: F4's 41 keys are registered in two disjoint classes: 24 proper-inclusion keys and 17
conjugation-image keys; the raw count on the conjugation-image side would be 18 if the
1→1 case were included; "the two conventions must not be mixed".
INPUT: D ch.9 assets; the dictionary table under D ch.3's object convention.
OPERATION: recount F4's keys from the archived data under each convention; report both
numbers separately.
OUTPUT: the two counts, each with its convention labelled.
VERIFIER: recount from the archive; a single mixed number is a defect in the submission.
FAILURE BRANCH PAYS: any register row or downstream reading that quotes 41 and 18 as if
they were the same convention is a transgression with a written shape — the volume named
it. This is an audit item: the work is to find where the mixing has already happened.
ETA: minutes-hours. WEIGHT: Sigma (1).

================================================================
AF-10 (TIER-1, audit) The three boundaries the series forbids flattening
================================================================
CLAIM: three flattening moves are explicitly forbidden, each in a named place:
(i) A §9.1 — "does not claim that Dr = 1 is equivalent to Sha = 1", and A:Asset-N-3 — the
defect formula measures failure, it does not supply a mechanism for failure's
disappearance; (ii) C ch.9 — covering-set readings "must not be extrapolated to global
extrema"; (iii) E §9.1 — each conclusion carries its evidence level (proved / witnessed /
declared) and the levels must not be conflated.
INPUT: the three locators above.
OPERATION: scan a register, a paper, or a summary for these three moves; for each hit,
quote the locator that forbids it.
OUTPUT: a list of hits, each with the forbidden locator and the source line.
VERIFIER: any reader can check a quoted locator against the pinned PDF in one step.
FAILURE BRANCH PAYS: a hit is a finding with zero computational cost. A false hit is
equally cheap to refute, which is why this is the correct entry point for a new actor.
ETA: minutes. WEIGHT: Sigma (1).

================================================================
AF-11 (TIER-2, criterion) When outer automorphisms survive the fusion system — D:Open-Problem-3
================================================================
CLAIM: sigma(F) = [Aut(P) : Aut(F)] has been read on three carriers and takes two forms.
D8 gives sigma(F4) = 2 — kernel C2, the essential subgroup unique and normal (V4), Aut_F(V4)
~= S3 — while the V4 ladder and the C3 archive give sigma = 1. No criterion in Alperin
generating data decides which form a given saturated system gets: the volume archives the
three carriers and stops.
INPUT: D ch.3-4 ((sigma, delta, iota) table, MC-D5 data), ATT-04.pdf; D:Open-Problem-3;
QUESTIONS.md Q16.
OPERATION: (i) restate sigma at the level of maps — when Out(P) -> Out(F) is injective on the
essential-subgroup restriction; (ii) test every archived carrier against the proposed
criterion, including the negative case that the unique essential subgroup is normal and the
positive case of the trivial kernel; (iii) extend the archive by one larger p-group with at
least two essential subgroups and a loss form different from D8's.
OUTPUT: a criterion + a carrier table + one new machine-checked archive entry.
VERIFIER: a script rebuilding sigma from the essential-subgroup data alone — no appeal to
the paper's table — run on the three archived carriers and on the new one.
FAILURE BRANCH PAYS: D ch.9 N-D3 (coverage is |P| <= 8; preservation tests over larger
p-groups are not carried out) and N-D4 (exotic systems: delta behaviour declared open) are
the pre-written kill-shapes. A proposed criterion that mis-decides D8 or the V4 ladder dies
on published data at zero cost; a carrier where criterion and machine check disagree is a
defect in one of the two, weight equal to a construction.
ETA: days for criterion + carrier table; weeks for one new p-group archive. WEIGHT: Sigma (3).