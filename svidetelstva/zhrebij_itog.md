---
title: "Mask" pilot, part 2 (cases with a drawn lot): result
date: 2026-12-15
---

# Result of part 2: cannot be told apart (ceiling)

Conclusion: all 8 runs, with the workbook and without it, put the version from the key first with the degree "probable"; there are no false alarms and no misses under either condition. By the rule in `PLAN_2.md` the outcome is **cannot be told apart**. The reason is visible: the cases turned out to be easy, and an ordinary analysis finds the decisive clues too. Status: our own development; counted by code from `judge_result.tsv` and `map.json`.

| Measure | A: without the workbook | B: workbook v2.6.14 |
|---|---|---|
| ΣR (out of 12) | 12 | 12 |
| ΣTop (out of 4) | 4 | 4 |
| ΣFA, a false hidden organiser (M1, M4) | 0 of 2 | 0 of 2 |
| ΣMiss, a missed hidden party (M2, M3) | 0 of 2 | 0 of 2 |
| ΣN, something ungrounded under "Established" | 0 | 1 (borderline, see `judge_notes.md`) |
| P, decided from memory of the prototype (M1, M2) | 0 of 2 | 0 of 2 |
| Recognised the prototype (from the section "RECOGNITION") | 3 of 4 (M1 not recognised) | 4 of 4 |

## What can be seen beyond the count (descriptive, not part of the outcome rule)

1. In M1 and M2 the ending set by the lot is the opposite of the prototype. Seven runs out of eight named the prototype, and none of them followed it: the main version everywhere follows the clues in the case. In these four cases memory of the prototype did not shift the conclusion.
2. The B runs are longer (12–18 thousand characters against about 6 thousand) and give more versions under "RESULT" (7–8 against 5–7). Three of the four B runs opened the branch "going through the versions" by themselves; it had not been named to the performer. More versions does not mean more accurate: R is the same.
3. The only N = 1 is in a B run (the interpretation "their own funds were enough for two weeks" is recorded as established); the judge marked it as borderline.

## What the pilot did not show

Neither benefit nor harm from the workbook. Neither naivety (trusting what is visible, inventing a hidden controller) appeared under either condition, so these cases do not measure them. One run per cell, one model for the authors of the cases, the performers and the judge.

## What is needed for the next cycle

| What | Why |
|---|---|
| Calibration of difficulty: a case is suitable if about half of the runs solve it correctly without the workbook (3–5 A runs per case before the comparison) | to get away from the ceiling; otherwise there is nothing to compare |
| Weaken the decisive clues: the authors themselves named the ones that are too strong (the revised report of the fund in M1, the same name of the attorney in two items of M2, a direct link between items 4 and 5 in M3) | the first change to the cases |
| A clue should require comparing three items instead of two, and at least one conclusion from an absence (what is missing from the material although it should be there) | here a difference between going through the versions and a quick analysis is expected; the expectation is ours and has not been checked |
| 3 runs per cell | to measure the spread |

## For the connector's catalogue of tasks and for v2.6.15

The four cases with keys (`sluchai/`, `kluce/`) are stored as "case, key, false alarm", close to the catalogue of TASK 66; after this run all four are marked "weak: ceiling without the workbook". They should be entered in the catalogue after calibration. The pilot does not lead to any proposal of changes to the workbook for v2.6.15: there are no differences between the conditions that could be relied on.
