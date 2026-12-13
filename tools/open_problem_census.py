# -*- coding: utf-8 -*-
"""open_problem_census.py — a first machine read of the volumes' open-problem lists.

B3 of 交接单-未做清单-2026-12-13.md: the number "17 open problems" was a HUMAN count with
no machine criterion. This script is the first machine read, and it is deliberately
conservative: it counts enumerated items ("One (...)", "Item one (...)", "First (...)") in
the best-scoring open-problems window of each volume and prints every hit, so duplicates
(an item restated in a later chapter) are visible instead of being silently summed.

    python3 tools/open_problem_census.py            # per volume, with the matched words
    python3 tools/open_problem_census.py --total    # totals only

It does NOT decide that two hits are the same question: that is the merge judgement in
QUESTIONS.md (C:Open-Problem-1 = E:Open-Problem-2), and a text scan cannot make it.
A volume with no ordinal-in-parentheses list prints NO-PATTERN rather than 0 — a zero
that silently joins a total is how a fake census gets published.
"""
import os
import re
import sys

ORD = (r"(?:Item\s+(?:one|two|three|four|five)"
       r"|One|Two|Three|Four|Five|Six|First|Second|Third|Fourth|Fifth|Sixth)")
ITEM = re.compile(r"\b" + ORD + r"\s*\(")
HEAD = re.compile(r"(Open problems?|Conclusion and Open)", re.I)
VOLS = {"ATT-01": "A", "ATT-02": "B", "ATT-03": "C", "ATT-04": "D", "ATT-05": "E"}


def census(path):
    with open(path, encoding="utf-8") as f:
        txt = f.read()
    best, bn = None, 0
    for m in HEAD.finditer(txt):
        win = txt[m.start():m.start() + 8000]
        k = len(ITEM.findall(win))
        if k > bn:
            best, bn = win, k
    if not bn:
        return []
    return [m.group(0).rstrip(" (").strip() for m in ITEM.finditer(best)]


def main():
    total_only = "--total" in sys.argv
    root = "attachments/text"
    files = sorted(f for f in os.listdir(root) if re.match(r"ATT-0\d\.md$", f))
    total, bad = 0, []
    for name in files:
        vol = VOLS[name[:6]]
        hits = census(os.path.join(root, name))
        if not hits:
            bad.append(vol)
            if not total_only:
                print("%s  %-10s NO-PATTERN" % (vol, name))
            continue
        total += len(hits)
        if not total_only:
            print("%s  %-10s %2d   %s" % (vol, name, len(hits), ", ".join(hits)))
    print()
    print("TOTAL enumerated items: %d%s" % (total, "  (NO-PATTERN: %s)" % ",".join(bad) if bad else ""))
    print("MERGE DISCLOSED: C:Open-Problem-1 = E:Open-Problem-2 is one question registered "
          "in two volumes; the register counts it once. This script counts text, not questions.")
    if bad:
        print("RESULT: PARTIAL — the total is a lower bound; %s print no ordinal list" % ",".join(bad))
        return 1
    print("RESULT: CENSUS COMPLETE — %d enumerated items across %d volumes" % (total, len(files)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
