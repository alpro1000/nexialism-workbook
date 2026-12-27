# Instruments and forms: when to use which (cards M01–M15)

**When to open.** You need one of the cards M01–M15, a calculating or external instrument, a stopping rule, or work with agents.

The workbook was measured in versions v0.5 to v2.6.18; the comparisons showed no advantage over ordinary analysis.

---

<span id="instruments-and-forms"></span>

# Workbook. Instruments and forms: when to use which

The original section was prepared as a *návrh* (proposal) of the unified edition on 24 November 2026. This is an index: the cards are not repeated here, and every row refers to the place where the instrument is described. You can go through the [worksheet](LIST.md#workbook) without a single instrument; take one when a question of the worksheet does not fit into one cell.

The code paths in this chapter lead to the author's working repository. The files there are in Russian and are not part of this edition.

<span id="1-cards-m01m15"></span>

## 1. Cards M01–M15

There are fifteen cards, all in `docs/v0.5/NASTROJE/`. None was carried over into R4 whole: eleven were compressed into questions of the worksheet, four are absent (`docs/sjednoceni/CO_ZMIZELO.md`, section 5). The workbook brings them back by reference.

| Card | When to use it | Worksheet question | Status |
|---|---|---|---|
| M01 log of grounds | there are more facts than fit into a cell; the kind and source of each has to be seen | 2 | working |
| M02 matrix “three models × sides” | you need to see where nobody has looked yet; an empty cell is a question | 1a, 6 | working; was not in R4 |
| M03 record of a link | the link is disputed and its conditions, ground and check are needed | 3 | working |
| M04 table of competing explanations | for one spoke or branch that matters, the versions lead to different steps, or the comparison does not fit into a line. [Table M04 and the return to the branch](vetve/M04_navrat.md#m04-return) | 5 | working |
| M05 wheel forwards | see section 2, futures wheel | 6 | working |
| M06 wheel backwards | see section 2, reverse wheel | 2, 3, 5 | working |
| M07 log of interpretations | the dispute is about a person's intention and not about a fact | 5 | working; was not in R4 |
| M08 check of execution | the plan is long, several people carry it out, there is a failure and a fallback | 9 | working |
| M09 profile of an option | there are more than two options and the comparison in a cell cannot be read | 6 | working |
| M10 stopping rule | several questions are open and you have to decide which are still worth finding out | 7, “stop” | working |
| M11 log of shifts | you have to show what exactly changed against the usual decision and which link it rests on | 8 | working |
| M12 forecast in advance | there will be an action and a check after the deadline; a forecast “without action” is needed | 1, 10 | working |
| M13 check of exclusions | something was deliberately left outside the analysis; who will check what was excluded | 1a, 2 | working; was not in R4 |
| M14 “participant × participant” table | see section 3 | 8a | candidate, not tested |
| M15 combining runs | see section 6 | after the worksheet | candidate |

The order of the cards by the steps of the earlier workbook: `docs/v0.5/NASTROJE/README.md`.

<span id="2-forms-of-display"></span>

## 2. Forms of display

There are eight forms, and each is taken for a question. The table “when to use which”, the notation and the cards of the forms are in one place: `docs/formy/FORMY.md` (decision 72). Below is only the first suitable row.

| What you need to see | Form | Card in `FORMY.md` | Status |
|---|---|---|---|
| why one and the same thing repeats | reverse wheel of conditions | 1 | working |
| how an event that happened once unfolded | sequence of a single event | 7 | there is a form, no example |
| what stands between the causes and one event, and what will soften the consequences | “bow-tie” | 8 | candidate, not tested (decision 75) |
| what an option for action will lead to | futures wheel | 2 | working |
| what drives itself or damps itself | diagram of causal loops | 5 | there is a form: the table of form 5 and `docs/tetrad/vizual/blank_smycky.svg`; no completed example was found in the folder of the version |
| how to get from information to the fork and the first step | decision sheet with a flow | 6 | working (decision 71) |
| whom the decision concerns and who knows it | map of links | 3 | working |
| who bears and who does not see, for every link | “participant × participant” table | 4 | candidate, not tested |

Three rules for the forms.

1.  In the map of links the rings W / P / A are mandatory (decision 74): the side says whom a quantity concerns, the ring says what it is about.
2.  In the second ring of the reverse wheel there are eight types of what keeps a condition in place. Two of them are new and have not been tested on cases: “information” and “nobody's” (decision 73).
3.  Above every form there are three lines in words: what we are deciding, what matters most, what to do first.

No form has been tested on people (`docs/formy/FORMY.md`, section 5).

<span id="3-who-decides-who-pays-who-sees"></span>

## 3. Who decides, who pays, who sees

This is the mandatory worksheet question 8a and not the essence of the method (decision 69). An answer in one line is usually enough.

| You need to | What to take | Where |
|---|---|---|
| answer for the decision as a whole | worksheet question 8a | the [worksheet](LIST.md) |
| mark every link: who controls, who bears, who sees | the “participant × participant” table, marks A, B, B? | `docs/v0.5/NASTROJE/M14.md`; `docs/formy/FORMY.md`, card 4 |
| write down why nobody changes a condition | the types “information” and “nobody's” | `docs/formy/FORMY.md`, card 1 |

Marks A and B remain a candidate: they were not carried over into R4 and have not been checked by marking up cases.

<span id="4-calculating-and-external-instruments"></span>

## 4. Calculating and external instruments

A calculating instrument is chosen by the question and the data; there is no mandatory set (decision 63).

| You need to | What to take | Where |
|---|---|---|
| find the value at which the choice changes | the threshold of a change of choice, step II.4 | the [method](METODIKA.md) |
| write down a calculation and check it: number and threshold, data and code, comparison with a known case, the strongest variable | the form of calculation, *návrh* (addition 4 to TASK 33) | [form of calculation](vetve/forma_vypoctu.md); the [method](METODIKA.md#when-to-calculate), “When to calculate and how to check a calculation” |
| choose between several options by conflicting criteria, where the scales have a meaning | TOPSIS, an optional card, the assistant's working edition | `docs/sessions/2026-11-23-nexialismus/method/topsis_card.md` |
| choose the kind of model for the question | six families of models | `docs/v0.5-navrh/MAT_MODELY/` |
| decide whether a piece of information is worth obtaining | the stopping rule | M10; the [method](METODIKA.md), “When to stop” |

A record of any calculation: name and source, question, inputs and assumptions, result, what the instrument does not establish. A calculation does not turn a version into a fact.

<span id="5-stopping-rules"></span>

## 5. Stopping rules

There is one rule: go on looking only if the answer can change the next move. The five conditions for stopping, and what is handed over under each, are written in the [method](METODIKA.md), “When to stop”. A table for every open question: M10. Stopping with an empty result is allowed (decision 68).

<span id="6-work-with-agents-and-combining-runs"></span>

## 6. Work with agents and combining runs

When you turn to a single person or agent, use the [request and the return of the answer](vetve/vorota.md#gate-returns). A specialist or an AI may propose making the question more precise. The coordinator compares what was received with the original condition and decides what changes in the overall analysis.

Several runs are combined by a rule written down before the runs; agreement between runs of one model does not confirm a finding.

| You need to | What to take | Where |
|---|---|---|
| combine N independent runs into a core, candidates and what was dropped | M15 | `docs/v0.5/NASTROJE/M15.md`; script `docs/v0.5/overeni/svedeni/svedeni.py` |
| start an agent without access to the repository and the key | an isolated run | examples: `docs/r4/detektiv/detektiv.py`, `docs/formy/proba/spust.py` |
| separate a finding from noise before handing over the work | the three fates of a remark; the owner sets the importance | the [method](METODIKA.md), last section |
| test the method itself | the ladder and the techniques of an honest test | `docs/METODIKA_PROVERKI.md` |

<span id="7-what-was-added-after-task-29"></span>

## 7. What was added after the runs were combined in TASK 29

The table `docs/sjednoceni/ELEMENTY.md` was compiled before the assignments TASK 30 and TASK 31, so the five findings of 24 November 2026 are not in it. They were brought into the workbook from here.

| Finding | Where in the workbook | Source |
|---|---|---|
| the question “which fields of knowledge does the event touch, and whom from each shall I ask” before choosing the questions | the [worksheet](LIST.md), question 1a; the [method](METODIKA.md), step I.1 | `docs/r4/detektiv/promachy/REPORT.md`, question 1; decision 75 |
| eight forms and the table of choice | section 2 | `docs/formy/FORMY.md`; decision 72 |
| the rings W / P / A are mandatory in the map of links | section 2; `TEORIE.md`, concepts | decision 74 |
| the types “information” and “nobody's” | section 2 and section 3; `TEORIE.md`, concepts | decision 73 |
| the “bow-tie” as a candidate | section 2 | decision 75 |

Source: the repository, snapshot 261e536.
