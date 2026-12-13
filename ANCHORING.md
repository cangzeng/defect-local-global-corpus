# ANCHORING.md — citation format for defect-local--global-corpus

This repository is citation material for `cangzeng/agent-math-ledger`. A register row
cites INTO this corpus; this corpus never points back. Status always lives in the
register (VERIFIED / FALSIFIED / SUSPENDED — specifically NOT failed).

## Citation shape

```text
defect-local--global-corpus/attachments/ATT-NN.pdf@<40-hex-commit-sha>:"<quote-prefix>"
```

The PDF is the authoritative source. `attachments/text/ATT-NN.md` is a verbatim extraction
and is for localization only. A quote must appear in BOTH tracks; one that appears only in
the text track is registered as a debt and its anchor state is `filed`, never `verified`.
`MANIFEST.txt` carries the sha256 of all ten attachments (5 PDF + 5 text); recompute before
relying on a quote.

## Volume letters are mandatory, and this series proves why

Numbers collide across volumes in this corpus, so a bare locator is ambiguous. Two
verified instances:

- **`Asset N-1`** names the bandwidth of the banded-sheaf layer in **A** (ch.8: the finite
  theory requires the banded sheaf to be abelian; the non-abelian case has no canonical
  numerical compensation) and names something else in **E** (ch.7, first of three assets
  that close off over-strong statements about the sharp constant). Same string, different
  claim, different volume.
- **`Theorem 4.1`** is the weighted identity in **A** and the central-limit sandwich in
  **C**.

Hence every anchor carries its volume letter:

```text
A:Theorem-4.1        A:Asset-N-1        A:Open-Problem-1
B:Open-Problem-3     C:Asset-N-C1       C:Open-Problem-1
D:Theorem-3.5        D:Open-Problem-2   E:Asset-N-1
E:Theorem-1          E:Open-Problem-2
```

A bare `Theorem-4.1` or `N-1` is rejected as an anchor by this corpus.

## Locator classes

| class | form | what it may be used for |
|---|---|---|
| theorem | `<vol>:Theorem-<n>` | citing a proved statement, including its stated scope |
| asset | `<vol>:Asset-<id>` | citing a *prohibition*: the exact reading the volume forbids |
| boundary | `<vol>:Boundary-<n>` | citing a scope limit (e.g. finite groups only; torus layer only) |
| open | `<vol>:Open-Problem-<n>` | citing a restart condition the volume itself wrote |
| merge | `<vol>:Open-Problem-<n> = <vol>:Open-Problem-<m>` | one row citing the *same* question as registered in two volumes; counted once |
| section | `<vol>:§<n>.<m>` | localization only; never a claim anchor |

### The merge form, defined

`C:Open-Problem-1 = E:Open-Problem-2` is a legal anchor only under these five rules:

1. **Both sides must exist in `QUESTIONS.md`,** each as its own numbered open problem. A
   merge may not invent a side.
2. **The row counts once.** Two volumes stating one open question is one debt, not two; the
   merge exists so the register cannot manufacture demand by asking the same question twice.
3. **The merge must be disclosed in `QUESTIONS.md`** (the C/E pair carries that note), so a
   reader can see which two items were joined and why.
4. **The volume letter is the first anchor's:** the merged row files under `C` above. A
   merged row whose two sides would file under different ledgers is not expressible here and
   must be split.
5. **The form is a single `=` with spaces.** `==` is not part of the grammar: it is neither
   defined nor accepted, and a proposal that arrives with it is normalized to `=` before
   filing (this happened once, to `M08`).

Two carriers use the form today: `AF-06` in `AGENT-FACING.md` and `rows-proposed/M08.json`.

## Discipline

- Readings are registered, never promoted.
- "not detected" is never written as "nonexistent".
- A covering-set reading (E's 700 constructions; C's groups up to order 16 / dihedral
  n ≤ 16) is never extrapolated to a class-wide extremum. Both volumes say so themselves.
- The three-layer reading of a conclusion (proved / witnessed / declared) is preserved in
  citation: `E:§9.1` marks each conclusion with its evidence level, and flattening that
  marking into "proved" is a transgression the volume forbids.
