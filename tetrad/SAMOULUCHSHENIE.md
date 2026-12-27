# How the workbook itself is improved

**The workbook is itself an object of testing: after it is used, not only the answer is assessed but also the rules and the very way of improving them.** This file is for the editor and the owner, not for the one who carries out an analysis. Not tested by measurement. It rests on the design of a cycle in `docs/arhitektura/NEXIALISMUS_MCP_proekt_i_cikl_2026-12-09.md` (one to three edits per cycle, `check_edit`, a held-out set, earlier passes as a check, the owner accepts).

## Four levels of analysing a mistake

| Level | Question |
|---|---|
| I decision | what shortcomings the answer has |
| II analysis | why they were not noticed |
| III method | which question, principle or order to change |
| IV recursion | how well the workbook finds and corrects its own shortcomings; have earlier edits created new ones |

Questions after use: what was missed and why; how to notice it earlier; which question did not work; did the workbook itself lead onto a false path; what an independent analyst found and the workbook did not; does the mistake carry over to other fields; what is the smallest edit that will prevent a repetition; will it create new mistakes; can something be simplified at the same time.

## The fate of every edit

When assembling a version, assign to every earlier edit: keep, refine, merge, move to a branch, replace with a general principle, delete, or bring back what was deleted. In every cycle propose at least one deletion or merger; delete only what has never changed a conclusion. An improvement may be a reduction.

**A chain that serves as a warning.** Naivety is treated by looking for hidden interests, and suspicion appears; it is treated by mechanisms of mistake and chance (N1), and the versions become many; elimination is introduced, and the question arises whether it cuts off unusual versions that are right. After every edit check the next step of this chain: on problems without a hidden side and on problems with an unusual right version at the same time.

## A test with three answers

One case is analysed by a public analyst, an AI without the workbook and an AI with the workbook; judges count separately the depth (items of the key) and the unfounded conclusions ([traps in reasoning](vetve/lovushki.md)). Events after the model's training date or masked cases are needed (the “mask” pilot gave recognition in 12 of 12; famous events run into a ceiling). All three give forecasts with a deadline and a sign of a mistake, and the conditions are not changed afterwards.

## Constraints

1. The owner approves a version; the result at level IV is given by outside judges and not by the editor: otherwise the system sets the criteria itself and itself confirms its own superiority.
2. A cycle has a cost (time, use of the subscription); it is written beside the result, and the cycle stops when the expected benefit is less than the cost (the owner sets the threshold before the cycle).
3. Every edit is checked on earlier and on new independent problems; a return to the previous version is kept possible.

**An honest record for v2.6.16.** Version v2.6.16 was assembled contrary to the item “one edit per check”: three waves of calibration (TASK 73, 77) gave no problems that tell the versions apart, and on 17 December 2026 the owner decided to assemble the queue as a whole. So at the next measurement it will not be possible to say which of the edits changed what; the version will have to be compared as a whole with v2.6.15 and v2.6.14.
