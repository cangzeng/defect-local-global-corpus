#!/usr/bin/env python3
"""gen_rows.py — emit rows-proposed/ from the triage table.

Why this file exists: the rows are mechanical. Writing 18 JSON files by hand invites
the exact failure this corpus is built to catch — a field that looks filled and is not.
So the table lives here, once, and the rows are emitted from it.

Two rules this generator enforces:
  1. No invented row ids. `row_id` is `ROW-2026-TBD-<n>` and the generator refuses to
     guess the registrar's counter. The registrar allocates the final id.
  2. No invented commands. A row whose command has not been run carries
     `"pinned_command": null` and a named debt; it never carries a command-shaped string
     that would look runnable.

Usage: python3 docs/gen_rows.py   (from the repository root)
"""
import json
import os

# id, volume:locator, proposition, decidable part, restart condition, debt, budget
PROBLEMS = [
    ("M03", "B:Open-Problem-3",
     "Exact tau(T) for every quadratic field with |D| <= 100, including exact regulators in the real quadratic case.",
     "the identity is established at the strata B proves; the three-field archive exists",
     "produce deterministic exact-integer machine-check entries and register cross-check readings under B:Ch.6 truncation conventions",
     "no vendored exact-arithmetic number-field table; needs an external exact-arithmetic implementation plus a frozen data slice",
     (7200, 12, 1, "python3 >=3.8, exact rational arithmetic; no floating point")),
    ("M04", "D:Open-Problem-1",
     "Enumerate the realization fiber of at least one of F0-F4, with the cocycle classification of realizations as torsors.",
     "five saturated systems over V4, C3, D8 are archived at |P| <= 8 with delta, sigma, iota tabulated",
     "complete the enumeration for one toy system and give an explicit cocycle table on that fiber",
     "no fusion-system harness in this corpus; the fiber is not vendored",
     (7200, 12, 1, "python3 >=3.8; fusion-system construction not yet implemented")),
    ("M05", "D:Open-Problem-4",
     "Whether delta(F) behaviour for non-group-realizable saturated systems differs from the group-realization case.",
     "subgroup property, tower and product decomposition hold for arbitrary fusion systems; Theorem-3.2 does not apply in the exotic case",
     "construct a toy candidate exotic saturated system, compute delta, sigma, iota, verify the product decomposition",
     "no exotic candidate exists yet; the construction is the open work itself",
     (14400, 24, 2, "python3 >=3.8; requires an exotic-system construction")),
    ("M06", "E:Open-Problem-1",
     "The value set of Dr/|G| over nonabelian groups for fixed r, and its limit-point structure.",
     "the constant sequence (2r+3)/(4*2^r) is the maximum point sequence; PSL(2,q) gives the lower approach",
     "complete the value-set determination for at least one fixed r, or classify the limit points",
     "needs a group library or an explicit class-boundary declaration; a covering set is not sufficient (E:§9.1) and is already shipped as DLG-M02",
     (28800, 48, 2, "python3 >=3.8 plus a group census up to a stated order bound")),
    ("M07", "C:Open-Problem-2",
     "A lower-bound theorem for Dr - |Z| parameterized by the minimal centralizer index.",
     "the decay coefficient (n*cp - |Z|) is governed by the overall moments of the centralizer distribution",
     "complete the parameterization and machine-check it",
     "no candidate inequality has been proposed; the parameterization is the work",
     (14400, 24, 2, "python3 >=3.8")),
    ("M08", "C:Open-Problem-1 == E:Open-Problem-2",
     "Necessary AND sufficient conditions for a rho-spectrum (or a moment sequence Dr) to come from a finite group.",
     "values lie in (0,1]; multiplicity of 1 equals |Z(G)|; every value is |C_G(g)|/|G|; Dr is completely monotone in r",
     "exhibit a family of unrealizable spectral data and prove non-realizability",
     "no unrealizable family has been constructed; this is the work",
     (28800, 48, 2, "python3 >=3.8")),
    ("M09", "E:Open-Problem-3",
     "A structural formula for t, or the building-block description of the equality groups, fixing the eta-channel vector.",
     "S3, Q8, D4 attain equality (t = 2, 3, 3); the degree-weighted identity sum_{eta!=1} eta(1)c_eta = |G| - k(G)",
     "complete the building-block description of the equality groups, or establish a structural formula for t",
     "the degree-weighted identity is not sufficient; the structural formula is the work",
     (14400, 24, 2, "python3 >=3.8; character tables for the covering families")),
    ("M10", "D:Open-Problem-2",
     "Whether the stratification along iota = Out/delta exhausts every form of delta > 1.",
     "Out(F) > 1 is necessary for delta(F) > 1; the archive contains iota = 1 (F0) and iota = 3 (F1)",
     "give a criterion in the language of essential-subgroup generating data that determines the index of Aut_F(P) in Aut(F)",
     "no criterion written; requires the generating-data language to be implemented",
     (14400, 24, 2, "python3 >=3.8")),
    ("M11", "C:Open-Problem-3",
     "The value set inside a fixed-order slice, and the fine spectral form inside one isoclinism class.",
     "raw Dr is not an isoclinic invariant; isoclinic invariance of the normalized Dr/|G| is already in the literature and is therefore NOT registered as open",
     "complete an explicit spectral table for at least one isoclinism class",
     "no explicit isoclinism-class table built; needs a class enumeration",
     (14400, 24, 2, "python3 >=3.8")),
    ("M12", "A:Open-Problem-2",
     "For fixed k(G) and r > 1: the extremal values of Dr, and the classification of attaining groups.",
     "endpoints are k(G) and |Z(G)|; nonabelian groups decrease strictly; equality characterization is closed",
     "not stated as one sentence by the volume; the two constraint regimes (fixed k(G), fixed |G|) are its stated boundary",
     "needs a group census; and the register must carry both constraint regimes separately or the row is ill-posed",
     (28800, 48, 2, "python3 >=3.8 plus a group census")),
    ("M13", "C:Open-Problem-4",
     "The corollaries of the inner-product identity inner(|chi|^2,|psi|^2) = inner(chi x chi, psi x psi) for tensor multiplicities.",
     "C:Theorem-7.1 gives the inner-product matrix and the identity holds",
     "not stated by the volume; the identity is registered as stated and the corollaries are undeveloped",
     "no corollary proposed; this is a theory debt, not a computation debt",
     (14400, 24, 2, "python3 >=3.8; character tables")),
    ("M14", "B:Open-Problem-4",
     "The explicit Poitou-Tate duality on quadratic norm-one tori, identifying Sha(T) with its dual.",
     "the main instance Z- is self-dual and the two dual formulations coincide there",
     "complete the explicit computation and machine-check it, conventions fixed per B:Ch.7",
     "conventions X* vs X_* must be fixed before any checker is written; for a general torus they do not coincide",
     (14400, 24, 2, "python3 >=3.8; exact arithmetic over a number field")),
    ("M15", "A:Open-Problem-1",
     "A point-set-level invariant for non-abelian banded sheaves, or a registered no-go.",
     "abelian case: the obstruction lies in H2(X, Z(G)) and the numerical form is definable (A:Asset-N-1)",
     "give a point-set-level invariant and instance verification for one family; if it cannot be connected to the long exact sequence, register a no-go",
     "no family selected; the volume PRE-AUTHORIZES the negative outcome, so a no-go is a first-class receipt",
     (28800, 48, 2, "no toolchain assumed; a no-go needs a written argument, not a programme")),
    ("M16", "B:Open-Problem-1",
     "The minimal-discriminant non-Galois cubic instance with #Sha(T) > 1 and the corresponding shift of tau(T).",
     "for quadratic K/k the norm-one torus is norm-cyclic and Sha(T) is trivial by Hasse's norm theorem",
     "complete the exact computation of the knot group over a concrete number field and substitute it into the Ono-Sansuc identity",
     "needs a concrete S3-closure field and exact tau; no such instance is vendored",
     (28800, 48, 2, "python3 >=3.8 with exact arithmetic; number-field data must be supplied")),
    ("M17", "B:Open-Problem-2",
     "A function-field form of the Ono-Sansuc identity.",
     "the number-field form is established at B's strata",
     "state the identity for tori over function fields, fix the measure normalization, give replacement conditions for finiteness of Sha, and one constant-field instance",
     "no function-field statement exists; measure normalization is the open work",
     (28800, 48, 2, "python3 >=3.8; the statement precedes any checker")),
    ("M18", "D:Open-Problem-3",
     "A criterion, in Alperin generating data, deciding whether outer automorphisms are preserved.",
     "D8 has kernel C2 (sigma(F4)=2); the V4 ladder and the C3 archive have trivial kernel",
     "complete the archive of at least one larger p-group with more than one essential subgroup and a form of loss different from D8",
     "needs a larger p-group archive; the essential-subgroup data must be built first",
     (28800, 48, 2, "python3 >=3.8; p-group construction")),
]

FINISHED = [
    ("M01", "C:§3.1 + E:§3.1 + C:Theorem-3.2",
     "The Burnside closed form for Dr(G) equals the brute-force simultaneous-conjugacy count.",
     "tools/defect_spectrum.py", "RESULT: DEFECT IDENTITY EXACT",
     "data/run-proof-DLG-M01.json",
     "identity only; the sharp constant (2r+3)|G|/(4*2^r) is NOT checked because its exponent is lossy in extraction"),
    ("M02", "E:Open-Problem-1 (covering slice only)",
     "The value set of Dr(G) for r = 1,2,3 over all 14 groups of order <= 8.",
     "tools/defect_value_set.py", "RESULT: VALUE SET (covering |G|<=8) EXACT",
     "data/run-proof-DLG-M02.json",
     "covering set, not the class; E:§9.1's warning is inherited and printed in the output"),
]


def row(rid, locator, prop, decidable, restart, debt, budget, ceiling):
    t, L, k, E = budget
    return {
        "row_id": "ROW-2026-TBD-%s" % rid,
        "proposal_id": rid,
        "ledger": "agent-math-ledger",
        "note": "PROPOSAL ONLY. The registrar's counter allocates the final row id; this file must not be merged with an invented id.",
        "object_registration": {
            "status": "constructed" if rid in ("M01", "M02") else "registered",
            "text": prop,
            "source_anchor_zh": "defect-local--global-corpus/attachments/ATT-%s.pdf" % {
                "A": "01", "B": "02", "C": "03", "D": "04", "E": "05"}[locator[0]],
            "locator": locator,
        },
        "proposition_registration": {
            "status": "author_claimed",
            "text": prop,
            "claim_ceiling": ceiling,
            "decidable_part": decidable,
            "restart_condition": restart,
        },
        "certificate_status": {
            "state": "VERIFIED" if rid in ("M01", "M02") else "SUSPENDED",
            "certificates": ([{"type": "U", "checker": None, "run_record": None}] if rid in ("M01", "M02") else []),
            "alignment": {"L0": "located: ATT-NN at pinned commit + sha256 in MANIFEST",
                          "L1": "mapped: locator -> volume section",
                          "L2": "open: independent recomputation absent" if rid not in ("M01", "M02")
                                else "closed: see data/run-proof-*.json",
                          "L3": "advisory: none"},
        },
        "protocol_slots": [{"id": locator, "status": "open" if rid not in ("M01", "M02") else "closed",
                            "missing_reason": None if rid in ("M01", "M02") else debt}],
        "budget": {"t": t, "L": L, "k": k, "E": E},
        "history": [{"timestamp": "2026-12-13T10:20:00Z", "event": "proposal_filed",
                     "actor": "registrar-desk",
                     "note": "filed from docs/TRIAGE-2026-12-13.md; not yet registered"}],
    }


def main():
    out = "rows-proposed"
    os.makedirs(out, exist_ok=True)
    made = []
    for rid, locator, prop, decidable, restart, debt, budget in PROBLEMS:
        r = row(rid, locator, prop, decidable, restart, debt, budget,
                "open problem as stated by the volume; see QUESTIONS.md")
        p = os.path.join(out, "%s.json" % rid)
        open(p, "w", encoding="utf-8", newline="\n").write(json.dumps(r, ensure_ascii=False, indent=2) + "\n")
        made.append((rid, locator, "SUSPENDED"))
    for rid, locator, prop, cmd, expect, receipt, ceiling in FINISHED:
        r = row(rid, locator, prop, "closed by the receipt named below", "none (closed)",
                None, (0, 1, 1, "python3 >=3.8, stdlib only"), ceiling)
        r["object_registration"]["status"] = "constructed"
        r["certificate_status"]["certificates"] = [{"type": "U", "checker": cmd, "run_record": receipt}]
        r["pinned_command"] = "python3 %s" % cmd
        r["expected_output"] = expect
        p = os.path.join(out, "%s.json" % rid)
        open(p, "w", encoding="utf-8", newline="\n").write(json.dumps(r, ensure_ascii=False, indent=2) + "\n")
        made.append((rid, locator, "VERIFIED"))

    roster = ["# rows-proposed — 未提交的行提案", "",
              "**状态**：未入册。三册的写权限（`POST /git/blobs`）与行号计数器都不在本侧，",
              "`row_id` 一律为 `ROW-2026-TBD-<n>`，由登记官分配。**不要把这里的 id 当已登记。**", "",
              "| id | locator | 拟入册 | 状态 |", "|---|---|---|---|"]
    for rid, loc, st in made:
        roster.append("| %s | %s | agent-math-ledger | %s |" % (rid, loc, st))
    roster += ["", "## 另外两册：0 行，理由写在 TRIAGE §1", "",
               "- `agent-physics-ledger`：本系列无测量量、无方向/容差切片，落不进 §1.2 的四件必备。",
               "- `falsification-ledger`：本系列无依赖未释放观测的赌注，落不进 §1.3 的三要素。",
               "  硬塞会当场变成假闸，故不开行。", "",
               "## 计数更正（2026-12-13）", "",
               "前一版 TRIAGE 写「13 条半成品」，表格列了 14 行，而 QUESTIONS 漏收 `D:Open-Problem-3`。",
               "三处不一致。现在的事实：**17 个开放问题，1 对合并（C:OP-1 = E:OP-2），共 16 条半成品行**",
               "（M03–M18），另有 2 条成品行（M01、M02）不来自该清单。合计 **18 行提案**。"]
    open(os.path.join(out, "_ROSTER.md"), "w", encoding="utf-8", newline="\n").write("\n".join(roster) + "\n")
    print("emitted", len(made), "rows + _ROSTER.md")


if __name__ == "__main__":
    main()
