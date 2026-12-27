# Nexialism. The Coordinator's Workbook, v2.6.19

An order of work for a problem that needs knowledge from several fields. The workbook helps a coordinator (a person, or an AI agent supervised by a person) to write down the first answer, find the place where the conclusion rests on an assumption, pass a precise question to someone who can answer it, and check what the answer changes in the decision.

This repository holds the complete workbook in English as separate files, with the records of its tests. An AI agent can open only the file it needs, and an outside reader can check every statement, link and calculation.

**Author:** Oleksandr Prokopov, independent author, ORCID [0009-0006-2378-0937](https://orcid.org/0009-0006-2378-0937). **Contact:** alpro1000@gmail.com. **Version:** v2.6.19, 24 December 2026. **Licence:** [CC BY-SA 4.0](LICENSE.txt). **DOI of this English edition:** [10.5281/zenodo.25688522](https://doi.org/10.5281/zenodo.25688522). **Original:** Russian, [DOI 10.5281/zenodo.25640111](https://doi.org/10.5281/zenodo.25640111).

## Where to start

1. [Core](tetrad/JADRO.md): the whole order of work in a few pages.
2. [Worksheet](tetrad/LIST.md): the form for your own problem.
3. [Start and finish](tetrad/A0_G2.md): questions before you begin and before you hand over.
4. [Index](tetrad/UKAZATEL.md): which branch to open when you are stuck.

You do not need to read everything. For a simple problem the core and the worksheet are enough. If an AI agent does the work, give it [AGENTS.md](AGENTS.md) first.

## What exactly is in the workbook

| Part | How many | Where |
|---|---|---|
| Steps | 11, from A0 to D2, and a question about dependence on a model | [core](tetrad/JADRO.md) |
| Worksheet questions | 15, of which 7 are mandatory | [worksheet](tetrad/LIST.md) |
| Branches | 27, opened only for a named difficulty | [index](tetrad/UKAZATEL.md), files in [`tetrad/vetve/`](tetrad/vetve) |
| Forms of display | 8, with 5 blanks to print | [`tetrad/formy/`](tetrad/formy/README.md), [`tetrad/prilohy/blanki/`](tetrad/prilohy/blanki) |
| Instrument cards | 15, M01 to M15 | [instruments](tetrad/NASTROJE.md), in full in the [handbook](tetrad/prilohy/Spravochnik.md) |
| Additional questions | 67, E1 to E67 | [additions](tetrad/DOPLNKY.md) |
| Diagrams | 11 | [`tetrad/schemy/`](tetrad/schemy) |
| Library of checked consequences | 2 rules, 2 applications | [`lean/`](lean/README.md) |
| Records of the tests | 21 files, and 5 files of a calculation of a flight to Mars | [`svidetelstva/`](svidetelstva) |

[CONTENTS.md](CONTENTS.md) lists every file with its title. A script counts these numbers from the text.

## What has been measured

The workbook was measured in versions v0.5 to v2.6.18; v2.6.19 repeats the questions and rules of v2.6.18. The tasks were carried out by language models. The next stage is a trial with people; its [plan](svidetelstva/plan_ispytaniya_s_lyudmi.md) is included.

| Test | Result |
|---|---|
| Seven comparisons with work without the workbook, 28 November to 21 December 2026 | no advantage over ordinary analysis; some of the tasks turned out to be too easy |
| Pilot on six live situations, 24 December 2026, v2.6.16 | 19 findings that change the decision with the workbook, 22 after a request to deepen the analysis, by ChatGPT's marks; the two ways cannot be told apart |
| Whether the route can be completed, v2.6.17 and v2.6.18 | all 15 passes on teaching tasks reached the last step |
| The question about dependence on a model (MDO), teaching tasks | 30 omissions with it and 27 without it, out of 320 |

The aim of the workbook is a repeatable record of how a decision was reached, which another person can check.

## Which records are here

The numbers follow the list of sources in the appendix with test results to the [article](https://nexialism.org/article). Every result belongs to the version of the workbook named in the record.

| Source | Where |
|---|---|
| 1. Pilot of v2.6.9 | [report](svidetelstva/pilot_v2.6.9/report.html), [scores](svidetelstva/pilot_v2.6.9/scores.csv) |
| 2. The `agent-ramka` run | [result](svidetelstva/agent-ramka_itog.md), without the protocol |
| 5. Four groups | [tasks, key, answers, protocol](svidetelstva/chetyre_gruppy/README.md) |
| 6. Cases with a draw of lots | [result](svidetelstva/zhrebij_itog.md) |
| 8. Trial of v2.3, workshops | [record](svidetelstva/masterskie_v2.3.html) |
| 9. Three runs, Mladá Boleslav | [record](svidetelstva/mlada-boleslav_tri_progona.html) |
| 10. D6, Karlovy Vary | [record](svidetelstva/d6/D6_Karlovy_Vary_231.html), three worksheets beside it |
| 12. Paired trials of question B1 | [records](svidetelstva/b1/README.md) |
| 16. Plan of a trial with people | [plan](svidetelstva/plan_ispytaniya_s_lyudmi.md) |
| 3, 4, 7, 11, 17, 18, 19 | not included: working reports with service notes, a study presentation, an overview of working folders. Their numbers are given in the appendix |

In the test with four groups the answers were written and scored in Russian. The Russian file is kept unchanged, and an English translation stands beside it. Keys to tasks that are still used in tests are not published.

## How to check it yourself

Python 3 is enough for the first two commands.

```sh
python3 -I tools/check.py                                # links, anchors, list of files, checksums
python3 -I svidetelstva/mars/polet/skripty/raschet.py    # repeats the calculation of the flight to Mars
python3 -I lean/check.py                                 # needs Lean 4.8.0; checks the two rules and rejects two false ones
```

The inputs of the flight are in [`vstupy.json`](svidetelstva/mars/polet/data/vstupy.json). The marks P1 to P18 there are the source numbers of the appendix "A Flight to Mars and Back".

## File names

File names are the same as in the Russian original, so that the two can be compared line by line and old references keep working. They mix transliterated Russian and Czech.

| Name | Meaning |
|---|---|
| `tetrad` | workbook |
| `vetve`, `sopernik` | branches, opponent |
| `formy`, `schemy`, `prilohy`, `blanki` | forms, diagrams, appendices, blanks |
| `svidetelstva` | evidence |
| `JADRO`, `LIST`, `UKAZATEL` | core, worksheet, index |

Some marks remain from the working project.

| Mark | Meaning |
|---|---|
| "owner" | the author of the project; in the steps, also the person responsible for the decision |
| "decision 132", "TASK 35", "PR" | a number in the working log, not needed for reading |
| "proposal" | something suggested and not yet accepted |
| "not checked in runs" | the rule has not been measured |
| paths such as `docs/…`, `mcp/…`, `PERENOS.md`, `ISTORIYA.md`, `zdroj/…` | files of the working repository, not included here |

## How to propose a change

Open an [issue](https://github.com/alpro1000/nexialism-workbook/issues/new/choose) or a pull request. The most useful report is a case where the workbook helped, got in the way or said nothing. The author accepts or rejects proposals, and your name stays in the list of changes unless you object. The order is described in [CONTRIBUTING.md](CONTRIBUTING.md).

You may publish your own changed version: name the author of the original, mark your changes and keep the licence.

## About this translation

The translation was made by Claude, a language model by Anthropic. A native speaker has not proofread it. If the English and the Russian text differ, the Russian one applies. Please report mistakes in the translation as issues.

Letters were adapted to English. The parts of the original, named by the first four Cyrillic letters, are A, B, C and D here, and the additional questions are numbered E1 to E67.

## Participation of AI

Part of the text of the workbook and of the test records was prepared with language models by Anthropic (Claude) and OpenAI (ChatGPT, Codex) on the author's assignments. The models also carried out tasks in the tests, prepared some of the tasks and keys, and assessed answers. They are not authors. The idea, the aim of the method and the decisions about its versions belong to the author, who is responsible for the content.

## The name

The word "nexialism" comes from A. E. van Vogt's novel *The Voyage of the Space Beagle*. It was used before this work, and the author does not claim the name as a contribution. The techniques for influencing people in the novel are not part of the method.

## How to cite

Prokopov, O. (2026). *Nexialism. The Coordinator's Workbook, v2.6.19 (English edition)*. Zenodo. https://doi.org/10.5281/zenodo.25688522

The Zenodo record holds a ZIP of these files and the workbook as one PDF book. The ZIP was made before the record had its DOI, so its README and CITATION.cff name only the Russian original.

Related works: [Russian original of the workbook](https://doi.org/10.5281/zenodo.25640111); [article in English](https://doi.org/10.5281/zenodo.25640188); [handbook with diagrams and the flight to Mars, in five languages](https://doi.org/10.5281/zenodo.25640279).
