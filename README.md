# defect-local--global-corpus — 缺陷局部—整体系列语料仓 / Defect Local–Global corpus

**导航框 / Navigation frame**: this repository is CITATION MATERIAL for the
[agent-math-ledger](https://github.com/cangzeng/agent-math-ledger) register, not a claim
board. Every claim's status lives in the register (VERIFIED / FALSIFIED / SUSPENDED —
specifically NOT failed). One-way dependency: register rows cite INTO this corpus
(`attachments/<file>@<commit-sha>:"<quote-prefix>"`); this corpus never points back.

**收录 / Contents**: the Defect Local–Global series, volumes A–E (Zhou Changzheng,
Zhou Ziqing; English; 34 / 38 / 27 / 45 / 41 pages). The series studies two failure
modes of the local–global principle — *distortion* (local objects exist, descent data
are effective, the global object is distorted) and *obstruction* (a layer fails) — and
builds a quantitative defect factor on the layers where the passage can be counted.

| vol | attachment | title | layer it works on |
|---|---|---|---|
| A | `ATT-01` | Gluing Obstructions and Weighted Dictionaries in the Local–Global Passage | finite groupoid layer; defect formula, two weighting conventions |
| B | `ATT-02` | Tamagawa Numbers, and Norm-One Tori | norm-one tori over number fields; Tamagawa number ↔ defect identity |
| C | `ATT-03` | Fine Theory of the Defect Factor — Spectral Characterization, Central Limit, Unboundedness | finite groups; ρ-spectrum, CLT sandwich, duality, unboundedness |
| D | `ATT-04` | Automorphisms and Realization Defects — A Complete Archive of Three Saturated Fusion Systems | fusion systems at \|P\| ≤ 8; δ(F), σ(F), ι(F) archive |
| E | `ATT-05` | The Spectral Gustafson Theorem and the η Channel Decomposition of the Defect Factor | finite groups; sharp constant (2r+3)\|G\|/(4·2^r), η channels |

**Dual track**: every volume ships twice — `attachments/ATT-NN.pdf` (authoritative, hashed)
and `attachments/text/ATT-NN.md` (verbatim extraction, localization only). A quote must
appear in BOTH tracks or it is registered as a debt, and its anchor state is `filed`, not
`verified`.

**共同对象 / Shared object**: the defect factor `Dr(G) = ‖H¹(Fr,G)‖ / |G|^{r−1}`, the
ratio of the number of conjugacy classes of r-tuples to `|G|^{r−1}`. A, C and E all work
on it at different depths; B reaches it through Tamagawa numbers; D keeps it adjacent and
explicitly declines to identify it with δ(F).

**Integrity**: `MANIFEST.txt` = sha256 of all ten attachments (5 PDF + 5 text track). Recompute before
relying on any quote; the PDF is authoritative and extracted text is localization only.

**Questions**: `QUESTIONS.md` — open items lifted from each volume's OWN open-problem
registry, each carrying the restart condition the volume itself wrote, tiered by attack
surface. `AGENT-FACING.md` — the same shelf in receipt grammar, each item ending in a
failure branch that pays.

**为什么这个仓值得接 / Why this one is attackable**: every volume in this series ships
its own **Negative Assets and Boundary Declarations** chapter (A ch.8; B ch.8; C ch.9
asset N-C1; D ch.9 N-D1…N-D5; E ch.7 N-1…N-3). Those chapters pre-write the exact shape
of a reading the volume forbids. A refutation can therefore be built out of the volume's
own words, which is the most economical kill-surface a corpus can offer.

纪律继承自系列本身：readings registered only, never promoted; load-bearing anchors serve
localization only; "not detected" is never written as "nonexistent"; a covering-set
reading is never extrapolated to a class-wide extremum.

## What this repository does not do

- It does not adjudicate. No row here has a status; status lives in the register.
- It does not claim the series' theorems are true. It claims only that the volumes say
  what they say, at the pinned hashes.
- It does not merge volumes. A theorem number or asset number without a volume letter is
  ambiguous in this series and is rejected as an anchor — see `ANCHORING.md`.
