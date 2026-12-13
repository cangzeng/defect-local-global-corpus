# QUESTIONS.md — open items mined from the series' own open-problem registries

Source rule: every item below is lifted from the volume's OWN open-problem section
(A §9.2; B §9; C §9; D ch.10; E §9.2) and keeps the volume's own restart condition.
Nothing here is authored by the registrar beyond selection, tiering, and the receipt
shape (what a certificate would concretely look like).

Four fields, preserved from the series' own registry format: **已决 / 未决 / 重启条件 /
收据形状**. Tiering is by attack surface for an external actor.

---

## TIER-1: receipt-shaped, exact-integer attackable now

### Q1 (B:Open-Problem-3) Expand the three-field archive to a full small-discriminant table
- 已决: the identity is established at the stratum the volume proves; the three-field
  archive exists (B ch.9, first layer = self-contained proof).
- 未决: the full table of quadratic fields with |D| ≤ 100, including exact regulator
  computation in the real quadratic case.
- 重启条件 (volume's own words): produce deterministic exact-integer machine-check
  entries and register cross-check readings under the truncation-bound conventions of
  B:Ch.6.
- 收据形状: exact rational/integer table; each row recomputable from a pinned script;
  two independent routes must agree or the whole entry is withdrawn (no local patches).

### Q2 (D:Open-Problem-1) Enumerate realization fibers and classify them as torsors
- 已决: the five saturated systems F0–F4 over V4, C3, D8 are archived at |P| ≤ 8;
  δ(F), σ(F), ι(F) are tabulated (D ch.9, assets N-D1…N-D5).
- 未决: enumeration of realization fibers, the homomorphism structure on them, and the
  cocycle classification of realizations (a refinement of H¹).
- 重启条件: complete the enumeration for at least one toy system and give an explicit
  cocycle classification on that fiber.
- 收据形状: an explicit finite list per system + a cocycle table; verifiable by a script
  that rebuilds the fiber from the fusion system and compares.

### Q3 (D:Open-Problem-4) Does the exotic case differ? δ(F) for non-group-realizable systems
- 已决: subgroup property, tower and product decomposition (D:Theorem-3.5) hold for
  arbitrary fusion systems; δ ≤ Out and Out(P) = σ·δ·ι still hold. D:Theorem-3.2
  (Aut_F(P) = Aut_G(P)) depends on group realization and does **not** apply here.
- 未决: whether δ(F) behavior in exotic systems is essentially different. The volume calls
  this "completely open".
- 重启条件: construct a toy candidate for a non-group-realizable saturated system, compute
  δ(F), σ(F), ι(F), and verify the product decomposition.
- 收据形状: one explicit exotic candidate + its three integers + the decomposition check.

### Q4 (E:Open-Problem-1) Value set of Dr/|G| over nonabelian groups, for fixed r
- 已决: the constant sequence (2r+3)/(4·2^r) decreases in r, tends to 1/4, and is the
  maximum point sequence (E:Theorem-1 + asset N-2 for non-improvability); PSL(2,q) gives
  the lower-approach estimate.
- 未决: for fixed r, the value set of Dr/|G| over nonabelian groups and its limit-point
  structure; the middle structure between the two ends is not characterized.
- 重启条件: complete the value-set determination for at least one fixed r, or complete the
  classification of limit points.
- 收据形状: exact value set for one r over an exhaustively enumerated order slice. E's own
  warning: the 700-construction covering set is not an evidential basis for a value set.

### Q5 (C:Open-Problem-2) Lower bound parameterized by the minimal centralizer index
- 已决: the decay coefficient (n·cp − |Z|) of Dr − |Z| is determined by the overall
  moments of the centralizer distribution.
- 未决: a lower-bound theorem parameterized by the minimal centralizer index has not been
  established.
- 重启条件: complete the parameterization and machine-check it.
- 收据形状: a stated inequality + a machine-check witness set over a covering family.

---

## TIER-2: needs an explicit construction, but the shape is already declared

### Q6 (A:Open-Problem-1) Compensation form for non-abelian banded sheaves
- 已决: abelian case — obstruction lies in H²(X, Z(G)) and the numerical form is
  definable (A:Asset-N-1).
- 未决: non-abelian case — descent failure is measured by the point-set-level long exact
  sequence and **no canonical numerical compensation term exists**.
- 重启条件: give a point-set-level invariant and complete instance verification for at
  least one family of non-abelian banded sheaves; **if the invariant cannot be naturally
  connected to the long exact sequence, register it as a no-go**.
- 收据形状: either a positive invariant + instances, or a no-go certificate. The volume
  pre-authorizes the negative result, which makes this the cleanest negative target in the
  corpus.

### Q7 (C:Open-Problem-1) Realization of the ρ-spectrum
- 已决: the values lie in (0,1]; the multiplicity of 1 equals |Z(G)|; every value is
  |C_G(g)|/|G|; the moment sequence Dr is completely monotone in r.
- 未决: sufficiency. Spectral data do not determine the isomorphism type (C:Asset-N-C1's
  neighbourhood; E:Asset-N-3 gives an explicit counterexample).
- 重启条件: exhibit a family of non-realizable spectral data and prove its non-realizability.
- 收据形状: an explicit family + a proof of non-realizability, or a constructive theorem.

### Q8 (E:Open-Problem-3) The η-channel vector: structural formula for t
- 已决: S3, Q8, D4 attain equality of the new bound (t = 2, 3, 3); the degree-weighted
  identity gives Σ_{η≠1} η(1)c_η = |G| − k(G).
- 未决: that constraint is in general **not sufficient** to determine the c_η vector; the
  building-block description of the equality groups / a structural formula for t is missing;
  A4 and A5 leave genus (t = 3, 4, with channels of c_η multiplicity ≥ 2).
- 重启条件: complete the building-block description of the equality groups, or establish a
  structural formula for t.
- 收据形状: a formula, or a counterexample showing Σ η(1)c_η = |G| − k(G) admits two
  non-isomorphic c-vectors.

### Q9 (D:Open-Problem-2) Does ι = Out/δ stratify every form of δ > 1?
- 已决: D:Theorem-3.5(iii) gives Out(F) > 1 as a necessary condition for δ(F) > 1; the
  archive contains ι = 1 (F0) and ι = 3 (F1).
- 未决: whether the stratification along ι exhausts all forms of δ > 1.
- 重启条件: give a criterion in the language of essential-subgroup generating data that
  determines the index of Aut_F(P) in Aut(F).
- 收据形状: criterion + at least one new (F, δ, ι) triple that the existing strata miss,
  or a proof that they cannot be missed.

### Q10 (C:Open-Problem-3) Value set inside an isoclinism class
- 已决: the raw Dr is not an isoclinic invariant; isoclinic invariance of the normalized
  Dr/|G| is established in the literature (Kaur–Prajapati–Prasad), so the volume does not
  register that as open.
- 未决: the value-set structure within a fixed-order slice, and the fine form of the
  spectral distribution inside one isoclinism class.
- 重启条件: complete an explicit spectral table for at least one isoclinism class.
- 收据形状: one explicit table, exact integers, recomputable.

---

## TIER-3: scope-level or theory-level; a receipt is possible but expensive

### Q11 (B:Open-Problem-1) Non-Galois cubic: the minimal-discriminant Sha > 1 instance
- 已决: for quadratic K/k the norm-one torus is norm-cyclic and, by Hasse's norm theorem,
  Sha(T) is trivial — so quadratics cannot be the source of nontrivial knots.
- 未决: the minimal-discriminant instance with #Sha(T) > 1 and the corresponding shift of
  τ(T) have not been computed.
- 重启条件: complete the exact computation of the knot group over a concrete number field
  and substitute it into the Ono–Sansuc identity to check the numerical prediction.
- 收据形状: one explicit S3-closure field + exact τ(T) + the shifted value.

### Q12 (B:Open-Problem-2) Function-field form of the Ono–Sansuc identity
- 未决: in positive characteristic both the Tamagawa measure forms and class-group
  finiteness differ from the number-field case; the function-field version has not been
  constructed.
- 重启条件: state the identity for tori over function fields, fix the measure
  normalization, and give the replacement conditions for finiteness of Sha; one
  constant-field instance.
- 收据形状: a stated identity + one worked instance.

### Q13 (B:Open-Problem-4) Explicit Poitou–Tate duality on quadratic norm-one tori
- 已决: the main instance Z⁻ is self-dual and the two dual formulations coincide there.
- 未决: for a general torus X* and X_* do not automatically coincide; the explicit
  computation identifying Sha(T) with its dual has not been written out.
- 重启条件: complete the explicit computation and machine-check it, with conventions fixed
  per B:Ch.7.
- 收据形状: the duality map written out + an exact check on one non-self-dual instance.

### Q14 (A:Open-Problem-2) Extremal structure of the conjugacy-class-size distribution
- 已决: the spectrum's endpoints are k(G) and |Z(G)|; nonabelian groups decrease strictly;
  the equality characterization is closed (A:Theorems-4.4, A:Corollary-4.5).
- 未决: for fixed k(G) and r > 1, the extremal values of Dr and the classification of
  attainers. The volume itself warns: with k(G) fixed, D1 = k(G) is fixed, so the problem
  is meaningful only for r > 1; with |G| fixed, the endpoint |Z(G)| varies and the extremum
  must be read jointly with the feasible range of the centre order.
- 重启条件: not stated as a single sentence in the volume; the two constraint regimes above
  are the volume's stated boundary for the problem.
- 收据形状: exact extremal Dr for one fixed order slice and one fixed class number, plus
  the attaining list, each with its centre order.

### Q15 (C:Open-Problem-4) Inner product matrix vs. tensor multiplicities
- 已决: C:Theorem-7.1 gives the inner product matrix; the identity
  ⟨|χ|²,|ψ|²⟩ = ⟨χ⊗χ, ψ⊗ψ⟩ = Σ_η ⟨χ⊗χ,η⟩⟨ψ⊗ψ,η⟩ holds.
- 未决: the deeper corollaries of that identity are not developed.
- 收据形状: a stated corollary + a machine check on a character-table family.

---

## Cross-volume note (registrar's own observation, marked as such)

**C:Open-Problem-1 and E:Open-Problem-2 are the same question asked twice** — sufficiency
of a family of spectral conditions for realizability, with the same restart condition
("exhibit unrealizable spectral data"). They are kept as separate items because the
volumes' known-constraint lists differ slightly (C lists four constraints; E adds complete
monotonicity of Dr to the same list), but a register row may not count them as two
independent debts. Double-counting the same open problem across volumes is the most likely
artificial source of "demand" in this corpus, and this note exists to make it visible.

---

## 补齐条目（2026-12-13 补，前一版漏收）

### Q16 (D:Open-Problem-3) A criterion for the loss of outer automorphisms
- 已决: the D8 example has kernel C2 (σ(F4)=2); the V4 ladder has trivial kernel (σ≡1);
  the C3 archive has trivial kernel (σ=1). Three carriers, two forms.
- 未决: no criterion has been established. In the language of Alperin generating data —
  how the Aut_F structure on essential subgroups decides whether outer automorphisms are
  preserved — nothing has been constructed.
- 重启条件 (volume's own): complete the archive of at least one larger p-group with more
  than one essential subgroup and with a form of outer-automorphism loss different from D8.
- 收据形状: one larger p-group archive + its σ, with the essential-subgroup data that
  decides the form.

**收录缺口记录**：本文件第一版（同日早间）漏收此条，而 `AGENT-FACING` 与 `TRIAGE`
都按"四问"计过 D 卷。缺口已补，计数随之更正——见 `TRIAGE` §2.2/§3 的更正行。
