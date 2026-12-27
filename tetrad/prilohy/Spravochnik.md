<!-- Conversion of `zdroj/Spravochnik.html` to markup without edits to the text (TASK 35, skripty/prilohy.py). Links to the diagram blanks and to the start page of the package were rewritten to their place in the repository. -->

> **Note v2.6.13 (decision 128).** The text of the handbook below was carried over without edits; two of its lines are out of date. Card 5, the line "Blank and example": there is a blank for the causal loop diagram, it is the table of form 5 (`formy/5_smycka.md`) and `docs/tetrad/vizual/blank_smycky.svg` (TASK 33); no filled-in example was found in the folder of the version. Section 4 "Calculation and external tools", the line "record a calculation and check it": there is no file `VYPOCET.md` in the version, the form of calculation is in `vetve/forma_vypoctu.md`.

<div role="main">

<span id="top"></span>

<div>

For the v2.5 set

# Handbook of forms and tools

> **About this edition.** Texts of earlier editions, for reference. Where they differ, workbook v2.6.19 applies. Paths of the form `docs/…` lead to the working repository; those files are not part of the set. The working report on mathematical models, except for the table of families, and the history of joining the earlier editions are omitted.

The texts of the project's earlier editions are collected for reference. The working wording of the workbook in force is in the v2.5 file. The repository materials keep their dates and statuses.

</div>

## Contents

- [Blanks and an example diagram](#shemy)
- [Theory](#teoriya)
- [Eight forms and the grounds for choosing them](#formy)
- [How to choose a tool](#instrumenty)
- [Form of calculation](#raschet)
- [How to choose mathematical models](#matematika)
- [M01. Log of grounds](#m01)
- [M02. Matrix "three models × pillars"](#m02)
- [M03. Record of a link](#m03)
- [M04. Table of competing explanations](#m04)
- [M05. Wheel forwards](#m05)
- [M06. Wheel backwards](#m06)
- [M07. Log of interpretations](#m07)
- [M08. Check of execution](#m08)
- [M09. Profile of an option](#m09)
- [M10. Stopping rule](#m10)
- [M11. Log of shifts](#m11)
- [M12. Forecast in advance](#m12)
- [M13. Check of what was excluded](#m13)
- [M14. Table "participant × participant" (candidate, not tested)](#m14)
- [M15. Bringing the runs together (candidate, not tested)](#m15)
- [Edition R4 in the history of the method](#r4)

<div class="section">

<span id="shemy"></span>

## Blanks and an example diagram

- ["Bow-tie" · blank](blanki/babochka_blank.svg)
- "Bow-tie" · example
- [Causal loops · blank](blanki/blank_smycky.svg)
- [Flow of a decision · blank](blanki/blank_tok.svg)
- [Map of links · blank](blanki/KARTA_SVAZI_blank_a.svg)
- [Participant × participant · blank](blanki/TABULKA_ucastniku_blank.svg)

</div>

<span id="teoriya"></span>

## Theory

<span id="teoriya--tetrad-teoriya"></span>

### Workbook. Theory

Stage of the document: a proposal (návrh) of a single edition, 24. 11. 2026. Compiled by the performer of TASK 32 from R4 (`docs/r4/`) and the owner's decisions 57–75. The owner did not approve it line by line; what did not enter the workbook is shown in `CO_NEVOSLO.md`. The effectiveness of the method has not been shown.

<span id="teoriya--1-chto-eto"></span>

## 1. What it is

The method helps a coordinator prepare one decision when the knowledge needed lies in several fields and the coordinator is not a specialist in any of them. The coordinator goes through three phases: understand the causes, choose a move, plan the execution.

The coordinator does not replace the specialist. The coordinator asks the same questions in any task, finds who knows each link, and brings the answers into one picture. The outcome may also be the ordinary decision, or the record "the method added nothing" (decision 68).

The object of the method is one decision in a specific situation, not a system as a whole. The name is taken from a novel by A. E. van Vogt; the techniques are not described in the novel and were derived in the project.

<span id="teoriya--2-chto-metod-utverzhdaet"></span>

## 2. What the method claims

There are eight claims. For each it is recorded what it rests on; none has been shown by experience with people.

| № | Claim | What it rests on |
|---|---|---|
| 1 | Correct conclusions of separate specialists may be insufficient, because the outcome also depends on the links between fields | the project's initial statement; an assumption |
| 2 | A field of knowledge that the event does not point to directly easily drops out even before the questions are chosen: it is not among the versions, and there is nobody to ask about it | analysis of the misses of TASK 30 on four invented tasks (`docs/r4/detektiv/promachy/PROMACHY.md`, conclusions 3 and 4); the cause was not established by counting |
| 3 | Only a link able to change the decision is taken into the analysis | decision 21 |
| 4 | It is worth searching further while the next piece of information may change the next move | the stopping rule of R4; the notion of the value of information from the literature (`docs/v0.5/ZDROJE.md`) |
| 5 | A correct decision may fail to reach execution if one decides, another pays and a third sees the consequences | a mandatory question of the sheet, not the essence of the method (decision 69) |
| 6 | A change of a decision is not yet an improvement; an improvement is shown only by observation after the action | rule of R4 |
| 7 | Agreement of several agents of one model does not confirm a fact | general rule 26 |
| 8 | The form of display is chosen by the question that has to be answered | decision 72; the usefulness of the forms has not been tested |

<span id="teoriya--3-ponyatiya"></span>

## 3. Terms

There are fourteen terms; each is named by one word throughout the workbook.

| Term | What it means |
|---|---|
| connection | a statement about the case under analysis: "if X is changed, Y will change through mechanism M, given condition Z". The mechanism names who or what acts |
| link | one connection in the chain backwards from the goal. For a link it is recorded what fact it rests on and who knows it |
| field of knowledge | a profession, science or practice that knows the link. Answers the question "who knows this" |
| side | one of four: the people the decision will affect; rules; environment; money. Answers the question "whom it concerns" (decision 71) |
| three models W / P / A | what the record is about: W the world (what depends on what), P the participants (how those who act understand it), A action (who will do it and with what powers). On the map of links these are three rings, they are mandatory (decision 74) |
| phase of a decision | a part of the work on one decision: I causes, II choice, III plan of execution |
| degree of development of a document | how ready the material under analysis is: an idea or a study work, a proposal for approval, a project for execution, a system in operation |
| ordinary decision | what an ordinary specialist, or the coordinator before the analysis, would do. It is written down first and not changed afterwards |
| norm and known solution | a requirement or a ready solution that already answers the question of the link |
| versions and a distinguishing observation | at least two explanations of a disputed link and one observation that will show which of them is right |
| outcome | one of five forms: act; a small reversible trial; obtain what is missing; keep the ordinary decision; stop |
| shift | the recorded difference between the outcome and the ordinary decision; "nothing" is an answer too |
| "information" and "nobody's" | two types of what keeps a condition of the problem in place: the one who can change it does not know about the problem; nobody is responsible for the condition (decision 73, not tested on cases) |
| nobody's connection | a mark on a connection: one decides while another bears or sees. A candidate, not tested; it is not the same as "nobody's" (`docs/formy/FORMY.md`, card 1) |

<span id="teoriya--4-roli"></span>

## 4. Roles

The coordinator keeps the overall picture and passes the subject questions to those who know. The coordinator reconciles words, units, dates and constraints and analyses the places where the conclusions of different fields collide.

To a specialist or an agent the coordinator gives a specific question and context. The origin of each conclusion is visible: an external fact or norm; a person's proposal (who and when); an agent's proposal; a calculation; the coordinator's conclusion. A participant's disagreement is information, not an obstacle.

<span id="teoriya--5-chego-metod-ne-utverzhdaet-i-chto-o-nem-izvestno"></span>

## 5. What the method does not claim and what is known about it

The method does not claim that it is more effective than an ordinary good analysis, that its questions find the necessary norms more often, or that the success of the novel's hero confirms anything. The accelerated learning, hypnosis and hidden influence on people from the novel are not part of the method.

What has already been measured, one line per check; the numbers live in the files named.

| Check | Outcome | Where |
|---|---|---|
| the R4 sheet on four invented investigations, performed by models | three of the four expectations do not agree with the data; cannot be told apart from the arm without the sheet | `docs/r4/detektiv/SCHET.md` |
| analysis of the misses of the same series | all the misses fall on the second field of knowledge | `docs/r4/detektiv/promachy/PROMACHY.md` |
| the table for choosing forms, on three readers of one model | matched the compiler's key; the trial is an easy one | `docs/formy/proba/SCHET.md` |
| measurements of this workbook | the plan and the scripts were written down before the runs; the runs have not been carried out | `zamery/REPORT.md` |

How to test the method itself is described separately: `docs/METODIKA_PROVERKI.md`. The current goal of testing is applicability and stability, not superiority (decision 66).

The disputed points of earlier versions were settled as follows.

| Question | What is adopted in the workbook | Ground |
|---|---|---|
| what counts as the essence | help to a coordinator in preparing one decision; the three questions "who decides, who pays, who sees" are a question of the sheet | decisions 68 and 69 |
| what the task is divided into | four sides and three rings W / P / A | decisions 71 and 74 |
| how many forms of outcome | five, as in R4 | there is no decision of the owner; the choice of the performer of TASK 32 |
| which edition is in force | the owner decides; until the owner says so, v0.5 is listed as in force in the log | decision 68 |

[Back to the contents](#top)

<span id="formy"></span>

## Eight forms and the grounds for choosing them

<span id="formy--formy-metoda-chto-kazhdaya-pokazyvaet-i-kogda-kakuyu-brat"></span>

### Forms of the method: what each shows and when to take which

Stage of the document: a finished section for the single text (TASK 29, stage B); 24. 11. 2026. This section does not change the R4 sheet. No form has been tested on people; the table of choice was tried only on three readers of one model and six tasks by the compiler (`proba/SCHET.md`).

The method uses eight forms of display, and each is taken by the question that has to be answered. The problem recurs: the reverse wheel. The event happened once: the sequence, and if what matters is what could have stopped it, the "bow-tie". There is an option of action: the futures wheel. The other four forms answer the questions "whom does it concern", "who bears and who sees", "what drives itself" and "how to get to the first step".

Statuses of the statements. The structure of the forms is taken from the files named in the line "Blank and example" of each card (from a file). The owner's decisions are marked with a date or a number (our own development). What the compiler of TASK 31 added and the owner did not decide is marked with the words "proposal" or "the compiler's reading" (an assumption).

<span id="formy--1-spisok-form"></span>

## 1. List of the forms

Eight forms of display and ten related records were found; none was thrown out. Where two records show the same thing, this is said in the last column.

| № | Form | Variants in the repository | Status | What shows the same thing |
|---|---|---|---|---|
| 1 | reverse wheel of conditions | M06 v0.4 and v0.5 (table); R2 §6 and §18 (circle and a blank for printing) | working; two new types of the second ring are not tested | the first ring almost coincides with the left half of the "bow-tie" on the same case (card 8) |
| 2 | futures wheel | M05 (rings are the order of a consequence); fig. 12 of the student studio (rings are years) | working | the two variants of rings show different things: order versus time (`docs/pripady/studie/prubeh/A/KOLO_srovnani.md`) |
| 3 | map of links | v0.4 (sectors are fields); v0.5 (rings with M02 cells); (a) "ends in the rings", in force (decision 28); (b) "letters at the ends"; R4 (four sides) | working; drawing by hand not tested | matrix M02 and a simple table of links show the same links without a circle |
| 4 | table "participant × participant" | draft of TASK 06; v0.5 (M14) | candidate, not tested | question 8a of the R4 sheet sets the same for the decision as a whole; the table does it for each link |
| 5 | causal loop diagram | a description only (`docs/v0.5/KARTA_SVAZI.md` §1.3); a line in `docs/r4/LIST.md` | there is no blank and no example | the balance "stocks and flows" (R1, tool 4) answers a close question about accumulation and delay |
| 6 | decision sheet with a flow | the common core of the three performers of TASK 27 (`docs/r4/forma/FORMY.md`) | working (decision 71); not tested on people | the table "option × rule" shows the same arrow "excludes" as a table |
| 7 | sequence of a one-off event | R2 §9 (table of moments and versions) | there is a blank, no example | the table of competing explanations M04 and the log of interpretations M07 give its second half, the versions |
| 8 | "bow-tie" | `babochka/` in this folder | candidate, not tested | see card 8: the left half is close to the first ring of the reverse wheel |

Related records that did not become a separate card.

| Record | Where | Where it was assigned and why |
|---|---|---|
| matrix "three models × pillars" (M02) | `docs/v0.5/NASTROJE/M02.md`; cells under the circle of map (a) | card 3: the same cells as the rings of the map |
| simple table of links; log of links | `docs/r4/forma/ctenar/FORMA_T_tabulka.md`; M03 | card 3: the same lines without a circle |
| table "option × rule"; node of the fork | `docs/sjednoceni/ELEMENTY.md`, lines 721, 722 | card 6: a part of the flow |
| tree for sorting findings (three fates of a remark) | `docs/r4/forma/FORMY.md` §4; `docs/r4/R4.md` | card 6: a flow for checking someone else's document |
| sheet of an assumption when data are unavailable | R2 §9 | card 7: a continuation of the versions |
| balance "stocks and flows" | R1, tool 4 (`docs/od-romanu-r1/podklady/03-metod.md`) | card 5: a calculation, not a drawing |
| HTML visualisation of "The pool" with explanations | `docs/v0.5/priklad_bazen/index.html` | card 3: a way of presenting the map (decision 27) |
| a document for the reader without the inner workings | ELEMENTY, line 738 | a way of presenting any form |
| sheets of questions: the R4 sheet, sheet "N", the situation card v0.1, workbooks v0.4–R2 | `docs/r4/LIST.md` and others | not forms of display: the forms are tied to them by questions |
| three lines above a form | `docs/r4/LIST.md` | a rule for all eight forms |

<span id="formy--2-obschie-oboznacheniya"></span>

## 2. Common notation

The notation is the same for all the forms: the kind of line says what the link rests on, and an arrow appears only after a check (from a file: `docs/v0.5/KARTA_SVAZI.md` §2.2, R2 §8).

| Notation | What it means | What it does not mean |
|---|---|---|
| solid line | ground: a record or a measurement on the object (doloženo, documented) | that the cause has been established |
| dash-dot | ground: a norm or a reference value for objects of this class (návrhová hodnota, design value) | that the value is right for this object |
| dashed | ground: plausible, derived by reasoning (pravděpodobné, probable) |  |
| dotted | ground: analogy, carried over from another object (analogie) |  |
| no line, "?" in the cell | ground: unknown (neznámo); this is a question | that there is no link |
| small circle at the start of a line | the factor is here |  |
| arrow | the link has been checked by a distinguishing observation or an intervention | no arrow is put without a check |
| × on a line | checked: there is no link | this is not the same as the absence of a line |
| Δ by the number | the link changed the explanation, the forecast, the measurement or the choice | that things became better |
| empty place | a question: nothing has been written down about this | that there is nothing there |

Which notation works on which form. "Otherwise" means that the form has its own record of the same meaning.

| Form | Kind of line by ground | Arrow after a check | × | Δ | Empty place as a question |
|---|---|---|---|---|---|
| 1\. reverse wheel | yes, on the spoke | yes | yes: the condition was checked and does not hold it | yes | yes |
| 2\. futures wheel | yes, on the spoke | yes; a divergence below | yes | yes | yes |
| 3\. map of links | yes | yes | yes | yes | yes: "?" in the cell |
| 4\. table of participants | no lines; the ground is found by the number of the link | no | no | no | otherwise: "NN", "unclear" |
| 5\. loops | yes (proposal) | otherwise: direction shown by a small circle; a divergence below | yes | yes | yes (proposal) |
| 6\. sheet with a flow | otherwise: the kind of information in the node | otherwise: the arrow means "follows", not "checked" | no | yes | otherwise: a node "no data" |
| 7\. sequence | otherwise: "what trace" in the row | no | no | no | yes: "?" in the cell of the moment |
| 8\. "bow-tie" | yes, on the branch | yes | yes: the barrier was checked and does not work | yes | yes: "?" by the barrier |

Two divergences of notation (the compiler's observation; the owner decides what to do at stage B):

1.  R2 §7 draws the futures wheel with arrows that mean "a supposed transition", while the general rule puts an arrow only after a check. Proposal: a spoke without an arrowhead, the ring sets the direction.
2.  On loops and on the sheet with a flow an arrow is needed to see the direction. Proposal: on loops a small circle by the factor, as on the map, and an arrowhead after a check; on the sheet with a flow the legend says directly that an arrow means "follows", not "the cause has been checked".

<span id="formy--3-tablica-vybora-kogda-kakaya"></span>

## 3. Table of choice "which one when"

A form is chosen by the first line of the table that fits the task. The beginning of the table is taken from `docs/r4/LIST.md` (five questions, accepted by the owner on 23. 11. 2026 as working); lines 2, 3, 4 and 9 were added in TASK 31, and "where nobody has looked yet" was added to line 8. The check on three readers: `proba/SCHET.md`.

| Sign of the task in plain words | Reverse wheel | Sequence | Bow-tie | Futures wheel | Loops | Sheet with a flow | Map of links | Table of participants |
|---|---|---|---|---|---|---|---|---|
| 1\. The same thing happens again and again; I want to understand what keeps it in place | ● |  |  |  | ○ |  | ○ |  |
| 2\. It happened once; I need to reconstruct who knew and did what at each moment |  | ● |  |  |  |  |  |  |
| 3\. One particular event (it has already happened or may happen); I need to see what stands between its causes and it, what will soften the consequences, and who is responsible for that |  |  | ● |  |  |  |  | ○ |
| 4\. Separately: is the problem recurring or is this a single case? | recurring | a single case: how it went | a single case or a dangerous event: what could have stopped it and what will soften it |  |  |  |  |  |
| 5\. I am choosing an option of action; I want to see what it will lead to, first directly, then further on |  |  |  | ● | ○ |  |  |  |
| 6\. One thing changes another, and that changes the first; something drives or damps itself | ○ |  |  |  | ● |  |  |  |
| 7\. A lot of information, rules and options; I need to get to the fork and the first step with a person to carry it out |  |  |  |  |  | ● |  |  |
| 8\. The decision concerns many sides; I want to see what concerns whom, who knows it and where nobody has looked yet |  |  |  |  |  |  | ● | ○ |
| 9\. One decides, another pays, a third sees the consequences; I need to find who bears or does not see |  |  | ○ |  |  |  | ○ | ● |

● take this form; ○ may be added after it. Above any form three lines in words: what we decide, what matters most, what to do first.

<span id="formy--4-kartochki-form"></span>

## 4. Cards of the forms

The card is the same for all the forms: the question, when to take it, structure, what is visible, the R4 phase, where the blank and the example are. The origin of the forms is not described here; references to sources stay in the earlier files (M05, M06, `KARTA_SVAZI.md`).

<span id="formy--kartochka-1-obratnoe-koleso-uslovij"></span>

### Card 1. Reverse wheel of conditions

| Field | Record |
|---|---|
| Question | Why the problem recurs: what must stay in place for it to arise again. |
| Take it | the same divergence recurs and persists at the moment of the analysis (two points are already enough, M06) |
| Do not take it | a one-off event (cards 7 and 8); an old story not needed for the nearest decision |
| Structure | In the centre is the recurring problem as an observation. First ring: the nearest conditions without which it would not recur. Second ring: what keeps each condition in place, eight types below. For each condition it is recorded who is entitled to change it. A spoke stays a guess until it is written down as a link with a ground. |
| Visible / not visible | Visible: branches of causes, what holds them, and which condition has an owner of the change. Not visible: the strength and frequency of a condition; loops; consequences of measures. |
| R4 phase | I. Causes (questions 2, 3, 5 of the sheet) |
| Blank and example | blank: table `docs/v0.5/NASTROJE/M06.md`, blank for printing `docs/od-teorii-r2/METODICHKA.md` §18; examples: "The canteen" in M06 (invented), the student studio `docs/pripady/studie/TETRAD_A.md`, step 4 |

**Second ring: eight types of what keeps a condition in place.** Six types were gathered from M06 (rule, resource, habit, incentive) and R2 §6 (mode of work, resource, habit, rule, physical constraint). Two types were added by the owner's decision of 24. 11. 2026 and **have not been tested on cases**: "information" and "nobody's". The examples are taken from analyses already recorded; the compiler assigned each example to a type, this is a reading, not a labelling.

| Type | What keeps the condition in place | Example: condition ← what holds it | Where the example is from |
|---|---|---|---|
| rule | a written rule or order | 8–11 minutes to eat ← one break for everyone by the lesson timetable | "The canteen", M06 (invented package), S10 |
| resource | not enough people, money or space | one serving line ← three cooks | "The canteen", M06, S8 |
| habit | this is how people are used to doing it | drivers do not give way ← they see the pedestrian but expect the pedestrian to wait (the second version, not checked) | student studio, workbook A, M07 No. 1 |
| incentive | it benefits someone for things to stay this way | a 9.5 m crossing without a division ← the parking lane is needed by residents: the zone is 80–90% occupied, the studio expects pressure from residents to return the places | student studio, O53, O71 (the studio's expectation) |
| mode | the order of shifts and work | the cover is not pulled over in the evening ← one worker on the evening shift | "The pool", `docs/v0.5/TABULKA_ucastniku.md`, L3 (invented package) |
| physical constraint | geometry, equipment, nature | cars from Čechova drive straight onto the crossing ← the crossing is right at the corner, Čechova is one-way | student studio, workbook A, step 4; O18, O27 |
| information (new, not tested) | the one who can change the condition does not know about the problem or learns of it too late | drivers do not give way ← nobody has measured the share of those who do, and the one who can change the crossing does not know it | student studio, workbook A, step 4, round 2; O16 |
| nobody's (new, not tested) | nobody is responsible for the condition, or two are and each considers it the other's business | parking at the corner and failure to give way without control ← who controls the ban and giving way is not named in the studio; the recommendations were not discussed with the city and the police | student studio, O62; M02 cell "? who controls" |

How the new types relate to what already exists (proposal). "Information" is close to mark B of the table of participants (the one who sees is not the one who decides), but it stands by a condition, not by a link. "Nobody's" is close to "nobody's connection" of v0.5 only in the word: nobody's connection means that the consequence is borne by someone other than the one in control, while "nobody's" means that there is no one in control at all. The move for both types is the same: name to whom the information or the responsibility should be passed, and who is entitled to do so.

<span id="formy--kartochka-2-koleso-buduschego"></span>

### Card 2. Futures wheel

| Field | Record |
|---|---|
| Question | What this option of action will lead to: first directly, then through consequences. |
| Take it | there is an option of action (the base decision or a candidate), and its consequences may change the choice |
| Do not take it | as a forecast of a size, probability or date; to explain the past |
| Structure | In the centre is one option. First ring: direct consequences; second: consequences of each of them; a third if wished. Each consequence has one cause in the previous ring and a record "on whom it falls". The number of the ring is the depth of the chain, not a date; the date is written separately by the effect. In the student studio's variant the rings are years: it shows the date and the sign, but not the mechanism. |
| Visible / not visible | Visible: consequences in other fields and for other participants, new conflicts. Not visible: probability, size, what of this has been checked. |
| R4 phase | II\. Choice (question 6); for the base decision already in I |
| Blank and example | blank: table `docs/v0.5/NASTROJE/M05.md`, R2 §7 and §18; examples: "The canteen" in M05, student studio workbook A step 4 (from the base); fig. 12 of the studio is described in `docs/pripady/studie/prubeh/A/KOLO_srovnani.md` |

<span id="formy--kartochka-3-karta-svyazej"></span>

### Card 3. Map of links

| Field | Record |
|---|---|
| Question | Whom the decision concerns and who knows each link of the chain: which links hold the choice and what each rests on. |
| Take it | there are several sides and fields of knowledge; the coordinator needs the overall picture; it has to be seen where nobody has looked |
| Do not take it | there is one link or one field; what is needed is the course of a single case (7), steps (6) or loops (5) |
| Structure | In the centre is the decision. Sectors: four sides (people, rules, environment, money). The rings are mandatory: W world, the inner one, P participants, the middle one, A action, the outer one. A point is a quantity: in the sector of its side and in the ring of its model. A line is a link from the log: its kind by ground, a small circle by the factor, no more than twelve lines. Under the circle are the cells "side × ring" and the strip "looked / did not look". |
| Visible / not visible | Visible: the passage between worlds (the lever of the base in W, the cause in P, the risk in A), the ground of each link, empty cells. Not visible: the date and sign of a consequence, the order of steps, the values of the sides, links beyond twelve. |
| R4 phase | overall picture I–II |
| Blank and example | blank `docs/v0.5/KARTA_SVAZI_blank_a.svg`; examples: `docs/v0.5/priklad_bazen/KRUH_a.svg` (invented), `docs/pripady/studie/KARTA_SVAZI_studie.svg`, `docs/pripady/plzen-regensburska/svedeni/KARTA_SVAZI_B.svg`; the earlier blanks v0.4, v0.5 and (b) in the same folders |

**The rings W / P / A and the four sides of R4.** The owner's decision of 24. 11. 2026: the rings return to the map and are mandatory. The side says whom a quantity concerns; the ring says what it is about: W the world (what depends on what), P the participants (how those who act understand it: goals and information), A action (who will do it and with what powers, what will happen under load). The four sides of R4 are the same four pillars of v0.5 in other words.

| Side of R4 | Pillar of v0.5 | Reservation |
|---|---|---|
| people | SOC | the people the decision will affect; those who do and permit are written by R4 in questions 8a and 9, and on the map they are visible in ring A |
| rules | INST |  |
| environment | ECOL |  |
| money | ECON |  |

The example below was assembled by code (`sestav.py`) from the data of the student studio's sheet (`docs/pripady/studie/prubeh/A/karta.json`, 18 quantities). This is a renaming of the sectors of a finished sheet, there are no new data.

| Ring | people (SOC) | rules (INST) | environment (ENV) | money (ECON) |
|---|---|---|---|---|
| W world | V1 length without a division 9.5 m; V4 collisions at the crossing; V6 conflicts of the left turn; V8 unregulated conflict G7; V9 peak intensity; V15 legal parking places | V2 permissibility by G1; V5 island F ◆; V7 SSZ (traffic lights) on demand; V10 justification of SSZ (fig. 33); V25 the place chosen by clustering; V26 naive before and after | no points; in the M02 cell records O85, O86 | V18 delay of MHD (public transport) |
| P participants | V3 drivers giving way ★; V16 objections of residents | V24 effect F known before construction | no points; question: how will residents take light in their windows (O86) | no points; question: what threshold of delay will DP (the transport company) accept (O64) |
| A action | no points; question: who controls the parking ban and giving way | V17 trial phase interrupted; V23 temporary island | no points; question: who maintains the lamps and is responsible for their light | no points; question: who pays for the temporary island |

Counted by code: 13 points in ring W, 3 in ring P, 2 in ring A; ★ the cause found, ◆ the lever of the base decision. Without the rings all 18 points would lie in four sectors, and it would not be visible that the cause found (drivers giving way) lies in ring P, while the city's permanent measures (island, SSZ) lie in ring W.

A chain visible only with the rings: L10: V5 (rules, W) → V15 (people, W); L11: V15 (people, W) → V16 (people, P); L12: V16 (people, P) → V17 (rules, A). The island (rules, W) takes away parking places (people, W), residents object (people, P), the trial phase is interrupted (rules, A). The chain runs from the world through the participants to action; by sectors it lies almost entirely in "people" and "rules" and does not show this passage. Ground of the links by log A: L10 pravděpodobné, L11 pravděpodobné, L12 pravděpodobné.

<span id="formy--kartochka-4-tablica-uchastnik--uchastnik"></span>

### Card 4. Table "participant × participant"

| Field | Record |
|---|---|
| Question | Who controls the cause, who bears the consequence and who sees it, for each link. |
| Take it | there are more than two participants; there is a suspicion that one decides while another pays or sees |
| Do not take it | there is one participant; there is no log of links yet (the table is built from it) |
| Structure | Rows: who controls the factor. Columns: who bears or sees the consequence. In the cell is the number of the link with the letter "b" (bears) or "s" (sees). The diagonal is grey. A link has a mark: A (another bears it), B (the one who decides does not see), B? (there is no ground). There are no lines. |
| Visible / not visible | Visible: links whose consequence goes away from the one in control, and on whom almost everything falls. Not visible: mechanism, ground, time. |
| R4 phase | II\. Choice (questions 6 and 8a) |
| Blank and example | blank `docs/v0.5/TABULKA_ucastniku_blank.svg`, rules `docs/v0.5/NASTROJE/M14.md`; examples: "The pool" `docs/v0.5/TABULKA_ucastniku_priklad.svg`, student studio `docs/pripady/studie/TABULKA_ucastniku_studie.md` |

<span id="formy--kartochka-5-diagramma-prichinnyh-petel"></span>

### Card 5. Causal loop diagram

| Field | Record |
|---|---|
| Question | What strengthens or damps itself: one thing changes another, and that changes the first through something. |
| Take it | a change returns to its own cause; after a step the participants adapt; there is accumulation or delay |
| Do not take it | no way back has been found: a loop is not drawn where there is none (R1, tool 4) |
| Structure | There is no centre. A node is a quantity that rises and falls. A line is an influence with the sign "+" or "−". A closed circle of lines is a loop, reinforcing or balancing. |
| Visible / not visible | Visible: circles of influence and their type, where an intervention may spin the system up. Not visible: size and speed, delay, who controls, the ground of a line. |
| R4 phase | any where there is a loop |
| Blank and example | there is no blank and no example in the repository; description `docs/v0.5/KARTA_SVAZI.md` §1.3 |

<span id="formy--kartochka-6-list-resheniya-s-potokom"></span>

### Card 6. Decision sheet with a flow

| Field | Record |
|---|---|
| Question | How to get from information and rules to the fork and the first step with a person to carry it out. |
| Take it | there is a lot of information, rules and options; a choice and a plan are needed; the document is being prepared for a decision |
| Do not take it | what is needed is to find what keeps the recurrence (1) or the consequences of an option (2); there are loops (5) |
| Structure | At the top three lines: the decision, the fork and what switches it, the first step. Below is a flow from left to right: information with its kind (record, norm, estimate), rules, the fork, options, steps with the person who carries them out. An arrow has a caption: "follows", "excludes", "requires", "switches". |
| Visible / not visible | Visible: the main chain, the unknown that switches the choice, the rule that excludes an option. Not visible: circular links, the interests of the sides; at 15–20 nodes the sheet stops being readable. |
| R4 phase | III\. Plan and the through picture I → III |
| Blank and example | description `docs/r4/forma/FORMY.md`; example, the student studio `docs/r4/forma/ctenar/FORMA_N_nova.md` and `.png`; there is no blank |

<span id="formy--kartochka-7-posledovatelnost-razovogo-sobytiya"></span>

### Card 7. Sequence of a one-off event

| Field | Record |
|---|---|
| Question | How one event went: what each participant did and knew at each moment. |
| Take it | the event happened once; it matters who knew what at the moment of action; there are versions about intent |
| Do not take it | the event recurs (1); the event has not happened yet (8) |
| Structure | The rows are moments: before the decision, during the action, by the moment of the effect. The columns: the action and information of one participant, what another does or knows at the same time, what trace can be observed. Below are the versions: what we expect under each and which observation will tell them apart. There are no lines: time sets the order. |
| Visible / not visible | Visible: a gap in information between participants; what had time to change while one was waiting. Not visible: the conditions that keep the recurrence; the consequences of future measures. |
| R4 phase | I. Causes (questions 2 and 5) |
| Blank and example | blank `docs/od-teorii-r2/METODICHKA.md` §9 (table of moments, table of versions, sheet of an assumption); there is no filled-in example |

<span id="formy--kartochka-8-babochka-kandidat-ne-proverena"></span>

### Card 8. "Bow-tie" (candidate, not tested)

| Field | Record |
|---|---|
| Question | What stands between the causes and one event, what will reduce the consequences if the event happens, and who is responsible for each such protection. |
| Take it | one particular event that has already happened or may happen, with serious consequences; it matters what holds it back before and what helps after |
| Do not take it | what has to be understood is what keeps the recurrence (1); the course of a single case has to be reconstructed (7); options of action have to be compared (2) |
| Structure | In the centre is one event. On the left are the causes, on the right the consequences, each with its own branch. On a branch there are one or several barriers. A barrier on the left keeps a cause from reaching the event; a barrier on the right reduces a consequence when the event has already happened. For a barrier: whether it exists now, does not or is unknown, and who is responsible for it. A branch is drawn with the kind of line by ground, a small circle at the start. |
| Visible / not visible | Visible: which protections are missing, which have no owner, which of this is before the event and which after. Not visible: what keeps the cause itself in place (there is no second ring), frequency and probability, the course of a single case. |
| R4 phase | I (causes and barriers); barriers that do not exist become options in II; those responsible for the barriers are needed in III (proposal) |
| Blank and example | blank `babochka/blank.svg`; example on the crossing in Mladá Boleslav `babochka/PRIKLAD.md` and `babochka/priklad.svg`. The structure is from the text of TASK 31; the lines "Take it", "Do not take it", "Visible" and the blank are the compiler's proposal |

**What a barrier is.** A barrier is a specific thing or action on a branch: an island, a signal, a parking ban and its control, lighting. A barrier before the event (on the left) answers the question "what keeps this cause from ending in a collision". A barrier after the event (on the right) answers the question "the collision has already happened: what makes its consequences smaller" (lower speed, fast passage for an ambulance). There may be several barriers on one branch: the second works if the first did not or does not exist. In the example the branch "the driver does not give way" has two barriers: a signal on demand (does not exist now) and control of giving way (nobody is named as responsible for it).

**How the "bow-tie" differs from two wheels placed side by side.** It has one event in the centre, not a recurring problem and not an option of action: the right half goes from the event, while the futures wheel goes from an action. The main difference is the barrier: the wheels have no such element, and the second ring of the reverse wheel says what keeps a condition in place, not what stands between the condition and the event. In the description of the form from the assignment a branch has no ground and no record "who is entitled to change"; we carry over to the branch the ground and the kind of line from the map of links, and "who is entitled to change" becomes "who is responsible for the barrier". On the case of the crossing in Mladá Boleslav the left half almost repeats the first ring of the reverse wheel of workbook A, so confusion with the wheel is likely here; what is new is the state of the barrier, its owner and the right half.

|  | Reverse wheel of workbook A (step 4) | "Bow-tie" of the same case |
|---|---|---|
| centre | 4 collisions in 2023–2025 (recurrence) | a pedestrian hit at the crossing (one event of this kind) |
| first ring or left half | drivers do not give way; 9.5 m without a division; the turn from Čechova; the view at the corner and darkness | the same conditions; the view and darkness are split into two branches |
| second ring | what holds it: nothing compels, a profile with a parking lane, the crossing at the corner, parking in Čechova | no |
| barriers | no | 6 before the event and 4 after; each has "now" and "responsible" (counted by code in `babochka/PRIKLAD.md`) |
| consequences | no | serious injury, a cause not told apart, an exaggerated assessment of the measure |
| who is entitled to change | for each condition | "responsible" for each barrier |

**What of our notation carries over to the "bow-tie".** The kind of line by ground and the number of the ground by the branch; a small circle at the start of the branch; an arrow only after a check; × by a barrier if it has been checked that it does not stop; Δ if the branch changed the choice; "?" by a barrier about which nothing is known. The types "information" and "nobody's" of the second ring are suitable as a record of why there is no barrier: in the example three barriers have "nobody's" and one has "information". This is the compiler's proposal, not tested.

<span id="formy--5-chto-ne-provereno"></span>

## 5. What has not been tested

| Question | State |
|---|---|
| whether people choose a form by the table as intended | not tested on people. Three readers of one model matched the key in 18 cases out of 18 (`proba/SCHET.md`); one compiler wrote both the tasks and the table, the words of the tasks are close to the words of the lines, so the trial is an easy one and a match of one model is not proof |
| whether any form helps to find what would not have been found without it | not tested for any form |
| whether the assignment to the eight types of the second ring is reproducible | not labelled; "information" and "nobody's" have not been tested on cases |
| whether the forms can be drawn by hand and in what time | not tested |
| whether the "bow-tie" is confused with two wheels | in the trial it was not: all three chose it in task 3, two hesitated between it and the table of participants, not the wheels (`proba/SCHET.md`); in task 3 the event did not recur, while on the case of the student studio the left half almost coincides with the reverse wheel, and there was no such task in the trial; the question of whether to keep the form is with the owner (`REPORT.md`) |
| whether blanks are needed for loops, the flow and the sequence | there are no blanks; they were not made |

[Back to the contents](#top)

<span id="instrumenty"></span>

## How to choose a tool

<span id="instrumenty--tetrad-instrumenty-i-formy-kogda-kakoj-brat"></span>

### Workbook. Tools and forms: when to take which

Stage of the document: a proposal (návrh) of a single edition, 24. 11. 2026. This is an index: the cards are not repeated here, each line has a reference to the place where the tool is described. The sheet (`LIST.md`) can be gone through without a single tool; a tool is taken when a question of the sheet does not fit into one cell.

<span id="instrumenty--1-kartochki-m01m15"></span>

## 1. Cards M01–M15

There are fifteen cards, all of them are in `docs/v0.5/NASTROJE/`. None was carried over to R4 in full: eleven were condensed to questions of the sheet, four are missing (`docs/sjednoceni/CO_ZMIZELO.md`, section 5). The workbook brings them back by reference.

| Card | When to take it | Question of the sheet | Status |
|---|---|---|---|
| M01 log of grounds | there are more facts than fit into a cell; the kind and source of each have to be seen | 2 | working |
| M02 matrix "three models × sides" | it has to be seen where nobody has looked yet; an empty cell is a question | 1a, 6 | working; was not in R4 |
| M03 record of a link | a link is disputed and its conditions, ground and check are needed | 3 | working |
| M04 table of competing explanations | there are more than two versions or many observations | 5 | working |
| M05 wheel forwards | see section 2, futures wheel | 6 | working |
| M06 wheel backwards | see section 2, reverse wheel | 2, 3, 5 | working |
| M07 log of interpretations | the dispute is about a person's intent, not about a fact | 5 | working; was not in R4 |
| M08 check of execution | the plan is long, several people carry it out, there is a failure and a fallback move | 9 | working |
| M09 profile of an option | there are more than two options and the comparison in a cell is unreadable | 6 | working |
| M10 stopping rule | there are several open questions and it has to be decided which are still worth clarifying | 7, "stop" | working |
| M11 log of shifts | it has to be shown what exactly changed against the ordinary decision and on which link this rests | 8 | working |
| M12 forecast in advance | there will be an action and a comparison after the deadline; a forecast "without action" is needed | 1, 10 | working |
| M13 check of what was excluded | something was deliberately left out of the analysis; who will check what was excluded | 1a, 2 | working; was not in R4 |
| M14 table "participant × participant" | see section 3 | 8a | candidate, not tested |
| M15 bringing the runs together | see section 6 | after the sheet | candidate |

Order of the cards by the steps of the earlier workbook: `docs/v0.5/NASTROJE/README.md`.

<span id="instrumenty--2-formy-pokaza"></span>

## 2. Forms of display

There are eight forms, each is taken by a question. The table of choice "which one when", the notation and the cards of the forms are in one place: `docs/formy/FORMY.md` (decision 72). Below is only the first suitable line.

| What has to be seen | Form | Card in `FORMY.md` | Status |
|---|---|---|---|
| why the same thing recurs | reverse wheel of conditions | 1 | working |
| how an event that happened once went | sequence of a one-off event | 7 | there is a blank, no example |
| what stands between the causes and one event and what will soften the consequences | "bow-tie" | 8 | candidate, not tested (decision 75) |
| what an option of action will lead to | futures wheel | 2 | working |
| what drives or damps itself | causal loop diagram | 5 | there is no blank and no example |
| how to get from information to the fork and the first step | decision sheet with a flow | 6 | working (decision 71) |
| whom the decision concerns and who knows it | map of links | 3 | working |
| who bears and who does not see, for each link | table "participant × participant" | 4 | candidate, not tested |

Three rules for the forms.

1.  In the map of links the rings W / P / A are mandatory (decision 74): the side says whom a quantity concerns, the ring says what it is about.
2.  The reverse wheel has in its second ring eight types of what keeps a condition in place. Two of them are new and not tested on cases: "information" and "nobody's" (decision 73).
3.  Above any form three lines in words: what we decide, what matters most, what to do first.

No form has been tested on people (`docs/formy/FORMY.md`, section 5).

<span id="instrumenty--3-kto-reshaet-kto-platit-kto-vidit"></span>

## 3. Who decides, who pays, who sees

This is the mandatory question 8a of the sheet, not the essence of the method (decision 69). An answer in one line is usually enough.

| Needed | What to take | Where |
|---|---|---|
| answer for the decision as a whole | question 8a of the sheet | `LIST.md` |
| mark each link: who controls, who bears, who sees | table "participant × participant", marks A, B, B? | `docs/v0.5/NASTROJE/M14.md`; `docs/formy/FORMY.md`, card 4 |
| write down why nobody changes a condition | types "information" and "nobody's" | `docs/formy/FORMY.md`, card 1 |

The marks A and B remain a candidate: they were not carried over to R4 and have not been tested by labelling.

<span id="instrumenty--4-raschetnye-i-vneshnie-instrumenty"></span>

## 4. Calculation and external tools

A calculation tool is chosen by the question and the data, there is no mandatory set (decision 63).

| Needed | What to take | Where |
|---|---|---|
| find the value at which the choice changes | threshold of a change of choice, step II.4 | `METODIKA.md` |
| record a calculation and check it: number and threshold, data and code, comparison with a known case, the strongest variable | form of calculation, a proposal (addition 4 to TASK 33) | `VYPOCET.md`; `METODIKA.md`, "When to calculate and how to check a calculation" |
| choose among several options by conflicting criteria when the scales make sense | TOPSIS, an optional card, the assistant's working edit | `docs/sessions/2026-11-23-nexialismus/method/topsis_card.md` |
| select the kind of model for a question | six families of models | `docs/v0.5-navrh/MAT_MODELY/` |
| decide whether a piece of information is worth obtaining | stopping rule | M10; `METODIKA.md`, "When to stop" |

A record of any calculation: name and source, question, inputs and assumptions, result, what the tool does not establish. A calculation does not turn a version into a fact.

<span id="instrumenty--5-pravila-ostanovki"></span>

## 5. Stopping rules

There is one rule: search further only if the answer may change the next move. Five conditions for stopping, and what is handed in under each, are written down in `METODIKA.md`, "When to stop". A table for each open question: M10. It is allowed to stop with an empty result (decision 68).

<span id="instrumenty--6-rabota-s-agentami-i-svedenie-progonov"></span>

## 6. Work with agents and bringing the runs together

Several runs are brought together by a rule written down before the runs; agreement between runs of one model does not confirm a finding.

| Needed | What to take | Where |
|---|---|---|
| bring N independent runs together into a core, candidates and what was removed | M15 | `docs/v0.5/NASTROJE/M15.md`; script `docs/v0.5/overeni/svedeni/svedeni.py` |
| start a performer without access to the repository and the key | an isolated run | samples: `docs/r4/detektiv/detektiv.py`, `docs/formy/proba/spust.py` |
| separate a finding from noise before handing in the work | three fates of a remark; the owner sets the importance | `METODIKA.md`, last section |
| test the method itself | a ladder and techniques of honest testing | `docs/METODIKA_PROVERKI.md` |

<span id="instrumenty--7-chto-dobavleno-posle-svedeniya-task-29"></span>

## 7. What was added after the bringing together of TASK 29

The table `docs/sjednoceni/ELEMENTY.md` was compiled before the assignments of TASK 30 and TASK 31, so five findings of 24. 11. 2026 are not in it. They were entered into the workbook from here.

| Finding | Where in the workbook | Source |
|---|---|---|
| the question "which fields of knowledge does the event touch and whom from each shall I ask" before the questions are chosen | `LIST.md`, question 1a; `METODIKA.md`, step I.1 | `docs/r4/detektiv/promachy/REPORT.md`, question 1; decision 75 |
| eight forms and the table of choice | section 2 | `docs/formy/FORMY.md`; decision 72 |
| the rings W / P / A are mandatory in the map of links | section 2; `TEORIE.md`, terms | decision 74 |
| types "information" and "nobody's" | section 2 and section 3; `TEORIE.md`, terms | decision 73 |
| the "bow-tie" as a candidate | section 2 | decision 75 |

[Back to the contents](#top)

<span id="raschet"></span>

## Form of calculation

<span id="raschet--forma-rascheta"></span>

### Form of calculation

Stage of the document: a proposal (návrh), addition 4 to TASK 33, 24. 11. 2026. Ground: a comparison of two analyses of one question (`METODIKA.md`, section "When to calculate and how to check a calculation"). The form has not been tested on other cases.

The form is filled in when the answer to question 7 or 10 of the sheet rests on a number that can be calculated. Four lines; if there is nothing to fill a line with, that is the answer: "not compared", "not calculated".

| № | Line | What to write down |
|---|---|---|
| 1 | Number and threshold | which number decides the question, in what units, and at what value of it the choice changes |
| 2 | Data and code | where the inputs come from (a source with a date or "assumption"); whether it was calculated by code and where the script is; whether the numbers of the text were compared with the output of the script |
| 3 | Comparison | with which known case the calculation was compared (a published number, a past event, a reference architecture) and how closely it matched; whether the check fails on a substituted error |
| 4 | Sensitivity and gaps | which variable moves the result most and by how much, over what spread; what was not calculated |

<span id="raschet--primer-polet-na-mars-razbor-s-tetradyu"></span>

## Example: a flight to Mars, an analysis with the workbook

Filled in from `docs/pripady/mars-tetrad/` (PR \#98) after the analysis, not during it: the form appeared later. It shows where the analysis has nothing.

| № | Record |
|---|---|
| 1 | the arrival time of the crew at Mars, a date; threshold: landing reliability R\* = 1 gives "no solution", R\* = 0.9 gives 2033–2040 with 20–5 landings per window; the dose in mSv, threshold 600 (NASA) |
| 2 | JPL orbital elements, the NASA/JPL series of landings, NASA doses; the energy thresholds and the number of landings per window are assumptions; everything was calculated by code (`skripty/`), 22 numbers of the sheet were compared by the script `kontrola.py` |
| 3 | a weak comparison: the launch dates of MSL, InSight and Mars 2020 fall into the windows of the model, but no published number (launch energy, mission duration in the reference architecture) was compared; substituted errors are caught |
| 4 | the strongest variable was not searched for separately; the table shows that R\* moves the date more than the number of landings per window (0.9 against 0.99 at 10 landings per window: from 2035 to about 2077); mass, price, the probability of success of each step, the dust storm season and the atmospheric entry speed were not calculated |

[Back to the contents](#top)

<span id="matematika"></span>

## How to choose mathematical models

<span id="matematika--task-11-chto-metod-beret-iz-matematicheskih-modelej-i-kak-ne-teryat-celoe"></span>

### TASK 11: what the method takes from mathematical models and how not to lose the whole

Of the five families of models in workbook v0.5 two things were really needed on "The pool": the rule of optimisation "if the goal is not attainable, name the whole set of assumptions that do not fit together, and look for an error in the record" and the statistical calculation of whether a trial can distinguish anything; the rest either already exists in v0.5 under another name or is arithmetic. The order "whole → parts → joints" is supported in the sources as a description of losses but has not been tested either there or here; for the workbook it comes down to two new columns of step 3 and does not cover the main loss the owner spoke about: a theme assembled from small details. This does not prove the method and has not made it better; these are proposals in `docs/v0.5-navrh/MAT_MODELY/`, the files of `docs/v0.5/` were not changed. Compiled by Claude under `docs/tasks/TASK_11_mat_modely_a_celek.md`, 18. 11. 2026.

<span id="matematika--0-doklad-po-pravilu-nol"></span>

## 3. Five families: what to take

| Family | What to take into the workbook (proposal) | Where | Source |
|---|---|---|---|
| optimisation | if the goal together with the assumptions of the base is not attainable, write down the whole set that does not fit together and first look for an error in the record; instead of "dual variables" the question "which constraint is active and over what range does it hold the choice" | step 2, M10 | Chinneck, ch. 5–7 |
| probability and statistics | the corridor and ladder of levels of knowledge of the IPCC (already so); a calculation, before the trial, of whether the trial can distinguish anything (already so in M12) | steps 2, 8 | IPCC 2010; Heuer |
| game theory | two questions about a participant's word (question 2 only for promises); the price of an action as the ground of its weight | M01, M07 | Farrell, Rabin 1996; Spence 2001 |
| system dynamics | a column "given from outside / inside / excluded" for a quantity; the mark "looked for a loop / did not look" | steps 3, 5 | Sterman 2002 |
| networks and agents | the graph already exists (M14); a neural network (and an AI agent) searches and proposes, a link enters the log with a ground from a record | step 5 | Rudin 2019 |

Against the whole "dynamics" column stands Sterman's objection: qualitative maps without simulation do not allow the dynamics to be traced (K17). Decision theory (the value of information) and causal inference did not enter the five families and were not read (K5).

<span id="matematika--4-otstupleniya-ot-zadaniya"></span>

## 6. What this report does not claim

1.  That models make the method more effective: the sources read contain no such data, and "The pool" has no outcome.
2.  That the rule "whole → parts → joints" is better than careful reading or reading with a summary of the previous parts.
3.  That the method is new: everything named is known under other names, and this is said in every file.
4.  That the labelling of the table is reproducible: it was done by one agent after the fact.

[Back to the contents](#top)

<span id="m01"></span>

## M01. Log of grounds

<span id="m01--m01-zhurnal-osnovanij"></span>

### M01. Log of grounds

The log of grounds separates what was observed from what explains it, and names a source for each statement. Without it an explanation quietly turns into a fact at the following steps.

<span id="m01--naznachenie"></span>

## Purpose

Break the text of the task statement and the package of facts into separate statements and give each a kind and a source.

<span id="m01--kogda-primenyat-i-kogda-net"></span>

## When to use it and when not

| Use it | Do not use it |
|---|---|
| always at step 1; later every time a new statement enters the analysis | for statements that do not bear on the choice: the log is not an inventory of everything read |

<span id="m01--vhod"></span>

## Input

The statement of the task; the package of facts or documents; the words of the client.

<span id="m01--shagi"></span>

## Steps

1.  Write out the statements one by one: one statement, one row.
2.  Set the kind: observation / explanation / assessment (what is good, what is bad) / recommendation / unknown.
3.  For an observation name the source and its kind: record, measurement, survey, a person's assessment, model, someone else's report, a rule of the object.
4.  For an explanation name the observations it rests on; if none, write exactly that.
5.  Record in a separate row what we do not know.

<span id="m01--shablon-rezultata"></span>

## Template of the result

| № | Claim | Kind | Source and its kind | What it rests on | Remark |
|---|---|---|---|---|---|
| | | | | | |

<span id="m01--primer-stolovaya-vydumannyj-scenarij"></span>

## Example ("The canteen", an invented scenario)

| № | Claim | Kind | Source and its kind | What it rests on | Remark |
|---|---|---|---|---|---|
| 1 | return of 31% of the mass served | observation | S2, measurement |  | 10 days, spread 24–39% |
| 2 | the children do not like the taste | explanation |  | S5, survey | no question was asked about the time to eat |
| 3 | a second line cannot be opened without a fourth worker | observation | S8, a person's assessment |  | not a measurement: check in the kitchen at the peak |
| 4 | two dishes should be introduced | recommendation | S11 | explanation 2 | the client's proposal from the package; by decision F1 of 15. 11. 2026 the analyst writes the base decision independently and separately |
| 5 | how long a pupil sits at the table | unknown | S12 |  |  |

<span id="m01--tipichnye-oshibki"></span>

## Typical errors

1.  An explanation is recorded as an observation ("pupils refuse to eat because of the taste").
2.  A person's assessment is recorded as a measurement.
3.  Two statements in one row.
4.  The source is "common knowledge" or "obvious".
5.  A survey answer about the cause is taken for an established cause.

<span id="m01--utochneniya-posle-progona"></span>

## Clarifications after the run

Added on 15. 11. 2026 from the questions of an outside performer (`../../v0.4/overeni/progon_karticek.md`). Answers to the questions of the third run (`../../v0.4/overeni/progon_karticek_3.md`) were added on 15. 11. 2026: these are the owner's decisions (`../../tasks/TASK_01b_odpovedi_na_otazky_progonu.md`; `../../ROZHODNUTI.md`, decision 3). The number of the question is in brackets.

| The performer's question | Answer |
|---|---|
| The example has the kind "unknown", step 2 does not | There are five kinds: observation, explanation, assessment, recommendation, unknown. |
| What kind of source to write for someone else's report and for a rule | The list of kinds of source has been extended: record, measurement, survey, a person's assessment, model, someone else's report, a rule of the object. |
| Whether to write out implied statements | Only what was said. An exception: an explanation on which the base proposal rests; write it out with the mark "implied". |
| How to know at step 1 that a statement does not bear on the choice | At step 1 there is no way: write out everything from the statement and the package. The selection is made later, by the stopping rule (M10). |
| Is a rule of an external body a "rule of the object" or a "record" (second run) | A "rule of the object" if it is mandatory for the object. |
| Is the kind of source taken from the package or set by the performer from the content (third run, M01-1) | The kind of source is taken from the package. If the package does not name the kind, the performer sets it from the content, from the list of step 3, with the mark "determined by the performer". |

<span id="m01--istochnik"></span>

## Source

v0.2 (section "Three models and the log of grounds") and doc. 03: our own development. The distinction between observation and explanation is a general rule of analysis, not ours. Change against v0.3: a status is now given only to a link (M03), while in the log of grounds the kind of statement and the kind of source are set.

[Back to the contents](#top)

<span id="m02"></span>

## M02. Matrix "three models × pillars"

<span id="m02--m02-matrica-tri-modeli--stolpy"></span>

### M02. Matrix "three models × pillars"

The matrix shows what the analysis has said nothing about yet: an empty cell is a question. A filled matrix does not mean that the analysis is complete. In v0.5 the columns of the matrix are a search list: a cell is filled not in order to find a link across a boundary, but to make visible where one looked and where one did not (decision 15).

<span id="m02--naznachenie"></span>

## Purpose

Lay out what is known by three models (world, participants, action) and the pillars of the task, find the empty places and mark where one looked. The sciences of step 3 are gone through in a separate row of the search list (`PRUVODCE.md`, step 4): for each science named write one question to a specialist of that field or "did not look".

<span id="m02--kogda-primenyat-i-kogda-net"></span>

## When to use it and when not

| Use it | Do not use it |
|---|---|
| at step 4, after the log of grounds and the list of fields | the row "participants" in a task without acting persons; the whole matrix in a simple control task if the base analysis already covers all the cells (record this in one phrase) |

<span id="m02--vhod"></span>

## Input

Log of grounds (M01); the table of quantities of step 3 with the labels of pillar and science; the list of pillars (four by default: social, economic, environmental, institutional; the list is not closed) and the list of sciences met in the main and second labels.

<span id="m02--shagi"></span>

## Steps

1.  Draw a table: the rows are the three models, the columns are the pillars.
2.  Distribute the statements of the log over the cells, referring to the row numbers.
3.  In each empty cell write a question or "does not apply, because…".
4.  Mark the cells that the base analysis did not touch.
5.  Choose no more than five questions the answers to which can change the choice, and pass them to the stopping rule (M10).
6.  Under the table a row "looked / did not look" for each pillar and each science; "looked, nothing" and "did not look" are written separately. The list can be extended at any time: it is not a frame (rule 13).

<span id="m02--shablon-rezultata"></span>

## Template of the result

| Model | Field 1 | Field 2 | Field 3 | Field 4 |
|---|---|---|---|---|
| World: what depends on what |  |  |  |  |
| Participants: how those who act understand it |  |  |  |  |
| Action: who will do it and with what powers |  |  |  |  |

<span id="m02--primer-stolovaya-vydumannyj-scenarij"></span>

## Example ("The canteen", an invented scenario)

| Model | Social | Economic | Environmental | Institutional |
|---|---|---|---|---|
| World | 58% "not tasty" (S5) | queue 9–12 min (S4); three cooks (S8) | return 31% (S2); fish days (S6) | break 20 min (S3); the founder approves the menu (S7) |
| Participants | **?** what a pupil does when short of time | **?** how the canteen manager counts the load at the peak | **?** does anyone at the school know the figure of the return | the head teacher considers taste the cause (S11) |
| Action | **?** who is on duty with two breaks | removal by weight (S9) | **?** who will do the weighing | the teachers' council changes the break (S10) |

The base analysis touched two cells: "world, social" and "participants, institutional".

<span id="m02--tipichnye-oshibki"></span>

## Typical errors

1.  The cells are filled with general words so that none are empty.
2.  A filled matrix is taken as confirmation of completeness.
3.  Pillars or sciences are selected after the links have been found; or a cell is left empty while the search row says "looked".
4.  The row "participants" lists job titles without the goals and the information people have.
5.  Content is written into a cell that does not apply to the task, for the sake of symmetry.

<span id="m02--utochneniya-posle-progona"></span>

## Clarifications after the run

Added on 15. 11. 2026 from the questions of an outside performer (`../../v0.4/overeni/progon_karticek.md`).

| The performer's question | Answer |
|---|---|
| A quantity fits two fields or none | v0.5: a main and a second label (`SLOVNIK.md` §11.4); if the main one cannot be chosen, both with the mark "disputed". None (v0.4): the list of fields is incomplete; add a field or write "outside the fields" and return to step 3. |
| Is a rule (for example, consent is required) "world" or "action" | "World" if the rule describes what depends on what. "Action" if it names who must agree or act for the option to take place. It may be written in both cells. |
| What "the base analysis touched the cell" means | The base record or its justification mentions a statement from this cell. |
| How to choose five questions if there are no options yet | Take the questions whose plausible answers point to different actions. If it is too early to judge, postpone the selection until step 7. |

<span id="m02--istochnik"></span>

## Source

Three models: doc. 03 and v0.2, our reconstruction; the novel does not have them in this form (see `ZDROJE.md`). Four fields: the framework of UN sustainable development indicators named in v0.2 \[1\]; the primary text was not reread in v0.4. Change against v0.3: the number of fields is not fixed (3–6), because in the pilot the technical side of the task did not fit into four pillars.

[Back to the contents](#top)

<span id="m03"></span>

## M03. Record of a link

<span id="m03--m03-zapis-svyazi"></span>

### M03. Record of a link

The record of a link turns the phrase "one thing affects another" into a statement that can be checked and refuted. It is the main unit of the protocol.

<span id="m03--naznachenie"></span>

## Purpose

Write down a link in parts: factor, mechanism, consequence, conditions; set the labels of the quantities (pillar and science, main and second), the model of the factor and of the consequence (W, P, A), the level, the status, the participants; write down what would change in the decision without this link.

<span id="m03--kogda-primenyat-i-kogda-net"></span>

## When to use it and when not

| Use it | Do not use it |
|---|---|
| at step 5 for each link able to change the forecast, the choice, the measurement or the assessment of risk, whether or not it crosses a boundary of pillars or sciences (unit of analysis, `SLOVNIK.md` §11.1) | for links on which the choice does not depend (stopping rule M10); for observations about one quantity |

<span id="m03--vhod"></span>

## Input

Log of grounds (M01), matrix (M02), wheels (M05, M06); the definitions of "link" and "status" from `SLOVNIK.md`, sections 2 and 3.

<span id="m03--shagi"></span>

## Steps

1.  Name the factor so that it can be observed or measured.
2.  Name the mechanism: who or what does what exactly.
3.  Name the consequence as an observable change of another quantity; add the conditions, the delay and the level.
4.  Carry over the labels of the factor and the consequence from the table of quantities of step 3 (pillar; science); determine the status by the order in `SLOVNIK.md`, section 3, from top to bottom. 4a. Write down who controls the factor, who bears and who sees the consequence (participant codes of step 3 or NN); the marks A and B are set by M14. 4b. Write down what would change in the decision without this link (forecast, choice, measurement, assessment of risk). If "nothing", the link does not go into the log. 4c. Write down the model of the factor and the model of the consequence: W world, P participants, A action, by the sign in `SLOVNIK.md` §11.9 (check A, then P, otherwise W). The model is given to the quantity, so one quantity has the same model in all links. The column was added by decision 25 (TASK 08): without it the sheet does not show whether the cause lies in action while the lever of the base decision lies in the world.
5.  Write down which observation would show that the mechanism does not work. An observation that the factor and the consequence do not go together refutes the pair, not the mechanism; name both if possible. If no such observation can be named, the record is not a link.

Split a chain of several links into rows: one link, one row.

<span id="m03--shablon-rezultata"></span>

## Template of the result

| № | Factor | Mechanism | Consequence | Conditions; delay | Level | Pillar F → C | Science F → C | Model F → C | Status | Check | What will show that the mechanism does not work | Without it in the decision | Controls / bears / sees |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | | | |

In v0.4 instead of the two columns of labels there was one, "Fields F → C", and only links with different fields went into the log. The example below is left in the v0.4 form with one column; the same record in the v0.5 form: `../KARTA_SVAZI.md`, section 3.

Column "check": none / distinguishing observation / intervention.

Column "model F → C": a pair of letters, for example "A → W". If the log is wide, it can be moved to a second table of the log together with the labels and the participants (done so in `../priklad_bazen/ROZBOR.md`, step 5). The example "The canteen" below has no such column (v0.4 form); by the sign in §11.9 all six links of "The canteen" are W → W: the break, the queue, the dish and the return hold without repeated action of people (the reading of the compiler of TASK 08, not a key).

<span id="m03--primer-stolovaya-vydumannyj-scenarij"></span>

## Example ("The canteen", an invented scenario)

| № | Factor | Mechanism | Consequence | Conditions; delay | Level | Fields F → C | Status | Check | What will show that the mechanism does not work |
|---|---|---|---|---|---|---|---|---|---|
| L1 | break 20 min (S3) | a pupil stands in the queue for 9–12 min and sits down to eat 8–11 min before the bell | less time is left for eating than needed | one line; at once | organisation | INST → ECON | pravděpodobné | no | measurement: they sit at the table longer than 15 min |
| L2 | little time at the table | the pupil leaves for the lesson without finishing the meal | return 31% (S2) | at once | person → organisation (share) | ECON → ENV | pravděpodobné | no | the return is the same for the first and the last in the queue |
| L3 | a fish dish on the menu | pupils refuse the dish | return 37–39% against 24–33% (S6) | on fish days | organisation | INST → ENV | doloženo: a measurement | no | about the pair: on fish days the return is no higher than usual; about the mechanism: on those days the fish is eaten, and the side dish goes to waste |

<span id="m03--tipichnye-oshibki"></span>

## Typical errors

0.  A link is recorded because it "crosses a boundary", while the column "without it in the decision" is empty (an error of v0.5).
1.  There is no mechanism: "the timetable affects waste".
2.  Several links in one row; it is then unclear to which link the status belongs.
3.  The status doloženo is given because the factor and the consequence were measured separately.
4.  The record is taken for established causality. The status speaks of the ground, not of the cause.
5.  The factor named is an assessment ("poor organisation of meals"), not an observable quantity.

<span id="m03--utochneniya-posle-progona"></span>

## Clarifications after the run

Added on 15. 11. 2026 from the questions of an outside performer (`../../v0.4/overeni/progon_karticek.md`). Answers to the questions of the third run (`../../v0.4/overeni/progon_karticek_3.md`) were added on 15. 11. 2026: these are the owner's decisions (`../../tasks/TASK_01b_odpovedi_na_otazky_progonu.md`; `../../ROZHODNUTI.md`, decision 3). The number of the question is in brackets.

| The performer's question | Answer |
|---|---|
| What comes first: the wheels or the record of a link | The order: M02, then M05 and M06, then M03. The wheels give candidate spokes, M03 records them. Links can be added later. |
| The status for a neighbouring object of the same class and for a rule from the package | By `SLOVNIK.md`, section 3: a report about one neighbouring object is analogie; a rule in force of the object itself gives doloženo. |
| Is a record without numbers enough for doloženo; does it count as "together" if the period simply includes the year of the change | A record without numbers is suitable if it says directly that the consequence followed the factor. A coincidence of periods without such a record gives pravděpodobné. |
| Whose level to write | The level of the factor and the level of the consequence. If they differ, the rule of transition in brackets: "person → organisation (share)". |
| A rule of an external body; two facts in one record; a source about an action opposite to ours (second run) | A rule mandatory for the object gives doloženo. Two facts in one record without words about sequence give pravděpodobné. A source about the opposite action is suitable as analogie with the mark "opposite direction"; this is one row. |
| The status if both quantities stand in one record with words about a link, but the factor on the object did not change (third run, M03-1) | pravděpodobné. Doloženo is given only to what was measured or recorded. |

<span id="m03--istochnik"></span>

## Source

v0.1 (section "How to record one interdisciplinary link"): our own development. The label columns of v0.5: the rule "main and second" from UN DESA 2007, pp. 14–15 and 20; the list of sciences of OECD Frascati 2015, table 2.2; the participant columns from TASK 06. Close to the record "context, mechanism, outcome" in realist evaluation (Pawson and Tilley): see `ZDROJE.md`. The requirement to distinguish an observed association from the effect of an intervention rests on Pearl (2009).

[Back to the contents](#top)

<span id="m04"></span>

## M04. Table of competing explanations

<span id="m04--m04-tablica-konkuriruyuschih-obyasnenij"></span>

### M04. Table of competing explanations

The table looks for an observation that tells the explanations apart, not for confirmation of the favourite. An explanation is chosen by what it contradicts less than the others.

<span id="m04--naznachenie"></span>

## Purpose

Compare at least two explanations of one observation with the data available and find or plan a distinguishing observation.

<span id="m04--kogda-primenyat-i-kogda-net"></span>

## When to use it and when not

| Use it | Do not use it |
|---|---|
| at step 6 for the main cause and for the very existence of the problem | if the choice of action is the same under any of the explanations: write this down and do not spend time |

<span id="m04--vhod"></span>

## Input

The observation to be explained; log of grounds (M01); log of links (M03).

<span id="m04--shagi"></span>

## Steps

1.  Write down in one phrase what we are explaining.
2.  List at least two explanations. Be sure to check whether the explanation "chance or a feature of the measurement" fits.
3.  Write the observations in rows; in each cell: agrees / does not agree / does not tell apart.
4.  Mark the rows where all the cells say the same as non-distinguishing. If there are no distinguishing rows, plan a distinguishing observation and write down the expectation under each explanation before collecting the data.
5.  Draw a conclusion: which explanation contradicts the data least, what stays open, which observation will change the conclusion.

<span id="m04--shablon-rezultata"></span>

## Template of the result

| Observation | Explanation A | Explanation B | Explanation C | Does it tell apart? |
|---|---|---|---|---|
| | | | | |

In the cells: agrees / does not agree / does not tell apart. In the column "Does it tell apart?": yes / weakly / no.

Distinguishing observation (write down before collecting the data): what we measure; expectation under A; under B; under C; date of the record.

<span id="m04--primer-stolovaya-vydumannyj-scenarij"></span>

## Example ("The canteen", an invented scenario)

We explain: why the return is 31%.

| Observation | A: not tasty | B: not enough time | C: the portions are large | Does it tell apart? |
|---|---|---|---|---|
| 58% answered "not tasty" (S5) | agrees | does not tell apart (no question was asked about time) | does not tell apart | weakly |
| on fish days the return is higher (S6) | agrees | does not tell apart | does not agree | yes, against C as the only cause |
| queue 9–12 min with a break of 20 min (S3, S4) | does not tell apart | agrees | does not tell apart | no |

Distinguishing observation, written down on 15. 11. before the data: the return of the classes that come first and last. Under A the difference is less than 3 points; under B at least 10 points; under C there is no difference, but the return is higher in the younger classes.

<span id="m04--tipichnye-oshibki"></span>

## Typical errors

1.  Confirmations of one version are collected; rows that agree with all the versions are counted as an argument.
2.  The second explanation is known to be weak.
3.  The expectations are written down after the data.
4.  Chance is not considered (a small number of observations, regression to the mean).
5.  The cause is taken to be one, although the versions may act together; then the distinguishing observation must estimate the share of each.

<span id="m04--utochneniya-posle-progona"></span>

## Clarifications after the run

Added on 15. 11. 2026 from the questions of an outside performer (`../../v0.4/overeni/progon_karticek.md`). Answers to the questions of the third run (`../../v0.4/overeni/progon_karticek_3.md`) were added on 15. 11. 2026: these are the owner's decisions (`../../tasks/TASK_01b_odpovedi_na_otazky_progonu.md`; `../../ROZHODNUTI.md`, decision 3). The number of the question is in brackets.

| The performer's question | Answer |
|---|---|
| What "agrees" means | "Agrees": such an observation would be expected under this explanation. "Does not agree": it would be unexpected. "Does not tell apart": it is equally expected under all the explanations. |
| Are chance and a feature of the measurement one column or two | One column. If there are two data points, write: "chance cannot be excluded from two points". |
| Does an archive that exists but has not been looked at yet count as "before collecting the data" | Yes, if the expectations were written down before looking. |
| What values the column "Does it tell apart?" has; are numbers mandatory in the expectations | Three values: yes / weakly (the explanations differ only in degree) / no. A numerical threshold is desirable; if it cannot be given, write down the direction. |
| What to write in a cell when an explanation predicts nothing about this observation; one table or two (second run) | Write "silent" in the cell. "Does not tell apart" belongs to the row as a whole. For the cause and for the existence of the problem there is one table, with a column "chance or measurement". |
| How many values in a cell: three or four (third run, M04-1) | Three: agrees / does not agree / silent. "Does not tell apart" belongs only to a row, it is the column "Does it tell apart?"; read the words "does not tell apart" in step 3 and under the template by this answer. "No data" is not written in a cell: it is a separate line under the table. |

<span id="m04--istochnik"></span>

## Source

Heuer (1999), chapter 8, "Analysis of Competing Hypotheses": from the source, see `ZDROJE.md`. The method repeats ACH in shortened form; ours here is only the requirement to write down the expectations before collecting the data (it is taken from the practice of preregistration).

[Back to the contents](#top)

<span id="m05"></span>

## M05. Wheel forwards

<span id="m05--m05-koleso-vpered"></span>

### M05. Wheel forwards

The wheel forwards unfolds the consequences of an action in circles: direct, secondary, third. A spoke of the wheel is a guess until it is written down as a link.

<span id="m05--naznachenie"></span>

## Purpose

Find the consequences of an option of action, including those in other fields and for other participants.

<span id="m05--kogda-primenyat-i-kogda-net"></span>

## When to use it and when not

| Use it | Do not use it |
|---|---|
| at step 4 for the base decision; at step 7 for each option | as a forecast: the wheel does not say what will happen and by how much |

<span id="m05--vhod"></span>

## Input

The option of action in one phrase; the list of fields; the matrix (M02).

<span id="m05--shagi"></span>

## Steps

1.  Write the option in the centre.
2.  First circle: what will change at once. Go through each field and each participant.
3.  Second circle: what follows from each item of the first; a third circle if wished.
4.  Mark the consequences that fall on another participant and the consequences that create a new conflict (pass them to M09).
5.  Write down as links (M03) the spokes able to change the choice; leave the rest on the sheet.

<span id="m05--shablon-rezultata"></span>

## Template of the result

A sheet with circles or a table:

| Circle | Consequence | What it follows from | Field | On whom it falls | Into a link? |
|---|---|---|---|---|---|
| | | | | | |

<span id="m05--primer-stolovaya-vydumannyj-scenarij"></span>

## Example ("The canteen", an invented scenario)

Centre: "a choice of two dishes".

| Circle | Consequence | What it follows from | Field | On whom it falls | Into a link? |
|---|---|---|---|---|---|
| 1 | a pupil chooses at the line | centre | social | pupils | yes |
| 1 | the kitchen cooks two dishes | centre | economic | cooks | yes |
| 2 | serving one portion takes longer, the queue grows (S14) | the choice at the line | economic | pupils at the end of the queue | yes: a new conflict |
| 2 | leftovers of the unpopular dish | two dishes | environmental | the school (removal by weight, S9) | yes |
| 3 | even less time to eat | the queue grows | social | pupils | yes |

<span id="m05--tipichnye-oshibki"></span>

## Typical errors

1.  The wheel is taken for a forecast.
2.  Only the desired consequences are written down.
3.  Spokes without a mechanism are carried into the conclusions.
4.  The wheel grows without limit: stop by M10.
5.  Participants whom the option concerns indirectly are missed.

<span id="m05--utochneniya-posle-progona"></span>

## Clarifications after the run

Added on 15. 11. 2026 from the questions of an outside performer (`../../v0.4/overeni/progon_karticek.md`).

| The performer's question | Answer |
|---|---|
| The performer's remarks: whom to count as a participant, where to mark a new conflict | The participants are everyone named in the package and those on whom a consequence falls. A new conflict is marked in the column "Into a link?" with the words "yes: a new conflict". |

<span id="m05--istochnik"></span>

## Source

Glenn, "The Futures Wheel": from the source, see `ZDROJE.md`. The method is taken without changes; the columns "on whom it falls" and "into a link?" were added.

[Back to the contents](#top)

<span id="m06"></span>

## M06. Wheel backwards

<span id="m06--m06-koleso-nazad"></span>

### M06. Wheel backwards

The wheel backwards looks for the conditions that reproduce the problem day after day. It answers not the question "who is to blame" but "what must stay as it is for this to recur".

<span id="m06--naznachenie"></span>

## Purpose

Find the sustaining conditions of the problem and, among them, those that someone is entitled to change.

<span id="m06--kogda-primenyat-i-kogda-net"></span>

## When to use it and when not

| Use it | Do not use it |
|---|---|
| at step 4, when the problem recurs | for a one-off event; for reconstructing a distant history that is not needed for the nearest decision |

<span id="m06--vhod"></span>

## Input

The observed divergence from the task statement; log of grounds (M01).

<span id="m06--shagi"></span>

## Steps

1.  Write the problem in the centre as an observation.
2.  First circle: conditions without which the problem would not recur.
3.  Second circle: what keeps each condition in place (rule, resource, habit, incentive).
4.  For each condition mark who is entitled to change it; do not break off the branches at the first culprit found.
5.  Write down the conditions able to change the choice as links (M03) and as competing explanations (M04).

<span id="m06--shablon-rezultata"></span>

## Template of the result

| Circle | Condition | What keeps it in place | Who is entitled to change it | Ground (No. in the log) | Into a link? |
|---|---|---|---|---|---|
| | | | | | |

<span id="m06--primer-stolovaya-vydumannyj-scenarij"></span>

## Example ("The canteen", an invented scenario)

Centre: "return of 31% every day".

| Circle | Condition | What keeps it in place | Who is entitled to change it | Ground | Into a link? |
|---|---|---|---|---|---|
| 1 | 8–11 minutes are left for eating | one break for everyone and one line | head teacher, teachers' council | S3, S4 | yes |
| 1 | some dishes are not eaten | a menu of one dish | founder | S6, S7 | yes |
| 2 | one break for everyone | lesson timetable | teachers' council (S10) | S10 | yes |
| 2 | one line | three cooks | head teacher (hiring) | S8, a person's assessment | a question |

<span id="m06--tipichnye-oshibki"></span>

## Typical errors

1.  Stopping at a general word: "the system is to blame".
2.  One chain instead of branches.
3.  A long plausible story of origin is taken for knowledge.
4.  A condition is named, but who is entitled to change it is not.
5.  A spoke is carried into the conclusion without a record of a link.

<span id="m06--utochneniya-posle-progona"></span>

## Clarifications after the run

Added on 15. 11. 2026 from the questions of an outside performer (`../../v0.4/overeni/progon_karticek.md`). Answers to the questions of the third run (`../../v0.4/overeni/progon_karticek_3.md`) were added on 15. 11. 2026: these are the owner's decisions (`../../tasks/TASK_01b_odpovedi_na_otazky_progonu.md`; `../../ROZHODNUTI.md`, decision 3). The number of the question is in brackets.

| The performer's question | Answer |
|---|---|
| The problem is known from two points: does that "recur"? | Yes, if the divergence persists at the moment of the analysis. Write down that there are two points. |
| Are the conditions established or candidates | Candidates. A condition becomes established after a link with a status has been recorded. |
| What to write in the column "Ground" | The number of a fact of the package or the number of a row in the log of grounds; state which of the two. |
| What to write in the column "Who is entitled to change it" if the package does not name the powers (third run, M06-1) | Write "not in the package" and carry it over to the list of what is missing at step 8. Do not guess a power and do not derive it from a job title. |

<span id="m06--istochnik"></span>

## Source

Not our technique: Glenn's third version of the wheel already includes a move backwards, to the forces that led to the central event (see `ZDROJE.md`). The impulse came from the analysis of the Anabis episode in doc. 03 and Meadows's article (1999) on leverage points; Meadows has no "backwards" procedure, only a vocabulary. The nearest existing techniques are the cause tree and the "five whys" (the compiler's comparison, the primary texts were not read). There is no substantial difference from them: what differs is the form of the sheet and the requirement to turn a spoke into a link.

[Back to the contents](#top)

<span id="m07"></span>

## M07. Log of interpretations

<span id="m07--m07-zhurnal-interpretacij"></span>

### M07. Log of interpretations

The log of interpretations keeps you from taking your own guess about someone's intent for a fact. An action, its meaning for another person and the actor's intent are three different questions.

<span id="m07--naznachenie"></span>

## Purpose

For a participant's action write down your version, another version and a way to tell them apart.

<span id="m07--kogda-primenyat-i-kogda-net"></span>

## When to use it and when not

| Use it | Do not use it |
|---|---|
| at step 6, when the choice depends on how a participant will understand the situation or act | in a task without acting persons; for a covert check of people: versions may be told apart only in an open way |

<span id="m07--vhod"></span>

## Input

Observed actions of the participants from the log of grounds (M01); the row "participants" of the matrix (M02).

<span id="m07--shagi"></span>

## Steps

1.  Write down the action as an observation, without words about the motive.
2.  Write down your version.
3.  Write down at least one other version in which the participant acts reasonably given their information and constraints.
4.  Write down how to tell the versions apart: a question to the participant, a document, a small open trial.
5.  After the check write down what turned out. Both versions may be wrong.

<span id="m07--shablon-rezultata"></span>

## Template of the result

| № | Observed action | My version | Another version | How to tell them apart | What turned out |
|---|---|---|---|---|---|
| | | | | | |

<span id="m07--primer-stolovaya-vydumannyj-scenarij"></span>

## Example ("The canteen", an invented scenario)

| № | Observed action | My version | Another version | How to tell them apart | What turned out |
|---|---|---|---|---|---|
| 1 | the canteen manager says that a second line cannot be opened without a fourth worker (S8) | does not want extra work | at the peak all three are busy serving and washing up | look at how people are placed in the kitchen at the peak; ask what each does | not tested |
| 2 | the head teacher proposes two dishes before the analysis (S11) | wants a quick visible step | is responding to parents' complaints about the taste | ask what prompted the proposal | not tested |

<span id="m07--tipichnye-oshibki"></span>

## Typical errors

1.  A motive is attributed on one sign.
2.  The other version is deliberately weak.
3.  The column "how to tell them apart" says "think some more".
4.  Any conflict is explained by a misunderstanding of words; if behaviour does not change after the words have been clarified, check incentives, resources and powers.
5.  Checking people without their knowledge.

<span id="m07--utochneniya-posle-progona"></span>

## Clarifications after the run

Added on 15. 11. 2026 from the questions of an outside performer (`../../v0.4/overeni/progon_karticek.md`).

| The performer's question | Answer |
|---|---|
| A version of what: meaning or intent | A version of why the participant does this. If how they understood the situation matters too, start a second row. |
| The participant has not done anything yet, but the choice depends on them | Write down the expected action with the mark "expected" and two versions of how they will act. |

<span id="m07--istochnik"></span>

## Source

Doc. 03, analysis of the Riim episode: our own development after motifs of the novel. The novel has no such table (see `ZDROJE.md`). In structure it is a table of competing explanations (M04, that is ACH) for one action of one participant.

[Back to the contents](#top)

<span id="m08"></span>

## M08. Check of execution

<span id="m08--m08-proverka-ispolneniya"></span>

### M08. Check of execution

The check of execution answers the question of who exactly will do each step and what will happen if they do it wrongly. "The function works" does not mean "the plan is feasible".

<span id="m08--naznachenie"></span>

## Purpose

Break an option into steps up to the first measurable result and for each step name the person who does it, the power, the condition and the fallback move.

<span id="m08--kogda-primenyat-i-kogda-net"></span>

## When to use it and when not

| Use it | Do not use it |
|---|---|
| at step 7 for the options left after the profile (M09) | for options already rejected for an unacceptable consequence |

<span id="m08--vhod"></span>

## Input

The option of action; the row "action" of the matrix (M02).

<span id="m08--shagi"></span>

## Steps

1.  Split the option into steps up to the first measurable result.
2.  For each step name the person who does it by position and the source of their power.
3.  Write down what the step needs under ordinary load: time, people, consents.
4.  Write down what error or failure is possible and what will happen then.
5.  Write down the fallback move and the condition under which execution is stopped.

<span id="m08--shablon-rezultata"></span>

## Template of the result

| Step | Who does it | Power (from where) | What is needed | What if there is an error or failure | Fallback move |
|---|---|---|---|---|---|
| | | | | | |

<span id="m08--primer-stolovaya-vydumannyj-scenarij"></span>

## Example ("The canteen", an invented scenario)

Option: for two weeks split the classes between two breaks.

| Step | Who does it | Power | What is needed | What if there is an error or failure | Fallback move |
|---|---|---|---|---|---|
| agree the change of the break | head teacher | teachers' council (S10) | a meeting | the teachers' council is against | a trial on two year groups within the present timetable |
| keep the dishes hot for 20 extra minutes | canteen manager | by position | equipment: **we do not know** | the food cools, the return grows | a second batch |
| weigh the return by class | **not appointed** |  | scales, 10 minutes a day | there are no data, the trial will show nothing | appoint before the start or do not start |

<span id="m08--tipichnye-oshibki"></span>

## Typical errors

1.  The person who does it is named by a general word: "the school will do it".
2.  A power is assumed, not named.
3.  The plan rests on people behaving without error.
4.  The person who measures the result is not named.
5.  Those whose consent is required are missed.

<span id="m08--utochneniya-posle-progona"></span>

## Clarifications after the run

Added on 15. 11. 2026 from the questions of an outside performer (`../../v0.4/overeni/progon_karticek.md`). Answers to the questions of the third run (`../../v0.4/overeni/progon_karticek_3.md`) were added on 15. 11. 2026: these are the owner's decisions (`../../tasks/TASK_01b_odpovedi_na_otazky_progonu.md`; `../../ROZHODNUTI.md`, decision 3). The number of the question is in brackets.

| The performer's question | Answer |
|---|---|
| What comes first: M08 or M09; where the options come from | First the profile (M09) for all the options, then M08 for those left. The options are drawn up at step 7 by `PRUVODCE.md`: "do nothing", the base decision and those that follow from the links and from the competing explanations. |
| What the "first measurable result" is | The first date when the main measure or its nearest substitute can be measured. |
| Where to write the stopping condition | One per option, in a line under the table. |
| The source of the power is not named | Write "not named in the package"; this is a question, not a gap in the form. |
| What the "first measurable result" is for an option that only collects information (second run) | The observation itself: the date when it has been obtained and compared with the expectations written down. |
| How to read the column "who does it" if nobody has been appointed (third run, M09-2) | The column is read as "who is entitled", not "who has been appointed". Write who is entitled to carry out the step and on what ground, and what is needed for them to take it on (which decision or document). If the package does not name the ground: "not in the package" (answer M06-1). If nobody turns out to be entitled, this is a finding: the option is not struck out, it is written down what has to change. |

<span id="m08--istochnik"></span>

## Source

Doc. 03, analysis of the Ixtl episode: our own development after motifs of the novel. By the text of the novel (ch. 19) the risk of execution was foreseen not by Grosvenor but by the captain; Grosvenor asked for his condition to be lifted, and the plan failed in exactly that way (see `ZDROJE.md`). The lesson is the same, but it does not belong to the hero. The nearest existing technique is the responsibility matrix in project management (the compiler's comparison, the primary text was not read); the difference is in the columns about an error and a fallback move.

[Back to the contents](#top)

<span id="m09"></span>

## M09. Profile of an option

<span id="m09--m09-profil-varianta"></span>

### M09. Profile of an option

The profile compares the options by eight questions and does not reduce them to one number. The eighth question was added after the pilot: what new conflict the option itself creates.

<span id="m09--naznachenie"></span>

## Purpose

Show each option, including "do nothing" and the base decision, by the same questions with short justifications.

<span id="m09--kogda-primenyat-i-kogda-net"></span>

## When to use it and when not

| Use it | Do not use it |
|---|---|
| at step 7 | for giving a total score; the weights of the questions are the client's preferences, not properties of the world |

<span id="m09--vhod"></span>

## Input

The options; log of links (M03); the wheel forwards for each option (M05); the marks and moves of M14 if it was used.

<span id="m09--shagi"></span>

## Steps

1.  List the options; "do nothing" and the base decision are mandatory.
2.  Fill in seven rows: result, full cost, consequences, feasibility, stability, reversibility, justification. In a cell put a short justification and the number of the link.
3.  Fill in the eighth row "new conflict": go through everything the option touches (place, time, resource, rule, participant) and for each ask what it now crosses with that it did not cross with before. In v0.5 also here: which new nobody's connections the option creates (one decides, another bears or sees), with the mark A or B (candidate, not tested). 3a. For each link of the log with the mark A or B (M14) check whether there is an option with a move of its kind: kind A money, a right or a rule; kind B passing the information to the one who decides. If not, add such an option or write down why there is none. The options may lie in any plane, the source of an idea may be anything (rule 13); only what counts as known is restricted.
4.  Where there are no data, write "no data", not an estimate.
5.  Write down which rows tell the options apart. Do not count a single index.

<span id="m09--shablon-rezultata"></span>

## Template of the result

| Question | Do nothing | Base decision | Option 2 | Option 3 |
|---|---|---|---|---|
| Result: how the main measure will change |  |  |  |  |
| Full cost, including what is shifted to others |  |  |  |  |
| Consequences: who gains and who loses |  |  |  |  |
| Feasibility: who will do it and with what powers |  |  |  |  |
| Stability: will the choice stay under another explanation |  |  |  |  |
| Reversibility and the price of going back |  |  |  |  |
| Justification: what is known, what is assumed |  |  |  |  |
| New conflict: what the option itself creates |  |  |  |  |

<span id="m09--primer-stolovaya-vydumannyj-scenarij-stroki-sokrascheny"></span>

## Example ("The canteen", an invented scenario; the rows are shortened)

| Question | Do nothing | Two dishes (base) | Two breaks for two weeks |
|---|---|---|---|
| Result | return about 31% | will fall if the cause is the taste; will rise if it is time | will fall if the cause is time |
| Full cost | removal by weight (S9) | a second dish; load on three cooks | teachers on duty; reheating |
| Stability |  | not stable under the version "time" | not stable under the version "taste" |
| Reversibility |  | hard to undo after an announcement | undone in two weeks |
| New conflict | no | the choice at the line lengthens the queue (S14) | the second break overlaps with the lessons of the teachers on duty; the food waits for 20 extra minutes |

<span id="m09--tipichnye-oshibki"></span>

## Typical errors

1.  The profile is collapsed into a score.
2.  An option is taken from the analyst's habit, not from a mechanism.
3.  There is no option "do nothing".
4.  A new conflict was looked for only in one's own field or only for one participant.
5.  A link with the mark A or B has no move of its kind. A move of another kind is not an error (there is no frame on the options, rule 13), but a move of its own kind, or a record of why there is none, is needed beside it: by decision 19 the kinds are treated differently. The first edition of v0.5 had: "a move of the wrong kind is an error"; removed after objection Zh5.
6.  A cost shifted to others is not taken into account.

<span id="m09--utochneniya-posle-progona"></span>

## Clarifications after the run

Added on 15. 11. 2026 from the questions of an outside performer (`../../v0.4/overeni/progon_karticek.md`). Answers to the questions of the third run (`../../v0.4/overeni/progon_karticek_3.md`) were added on 15. 11. 2026: these are the owner's decisions (`../../tasks/TASK_01b_odpovedi_na_otazky_progonu.md`; `../../ROZHODNUTI.md`, decision 3). The number of the question is in brackets.

| The performer's question | Answer |
|---|---|
| Where the options come from and how many; does "collect data first" or "a trial for a set time" count as an option | From three to five. "Collect what is missing" and "a small reversible trial" are full options: two of the four forms of decision. |
| Whether to write the result conditionally or as a number | A conditional wording is acceptable; the number is given in the forecast (M12). |
| Stability for "do nothing" | Write what will happen if the problem grows, or "not applicable". |
| Is the wheel M05 mandatory for each option | Mandatory for the base decision and for the options left after the profile. |
| By what sign an option "stays after the profile" (second run) | An option drops out if it leads to what the task statement calls unacceptable or if it has nobody to carry it out or no power. The rest stay. If the unacceptable is not named, the analyst writes down their own assumption with the mark "analyst's assumption". |
| Does "leads to the unacceptable" mean "certainly brings it about" or "creates a risk" (third run, M09-1) | "Creates a risk of the unacceptable", with the condition named: write down under what condition the risk arises. |
| An option for which the person to carry it out and the power are not named: does it drop out or stay (third run, M09-2) | It stays. Write who is entitled to do it and on what ground, and what is needed for them to take it on (which decision or document). If nobody turns out to be entitled, this is a finding: even then the option is not struck out, it is written down what has to change. This answer replaces the words "or if it has nobody to carry it out or no power" in the answer of the second run above. The owner's ground: the study is done to justify whether something is worth doing, and the person to carry it out is not known yet at this stage; so an idea is not dismissed for lack of someone to carry it out, it is determined who could do it. |

<span id="m09--istochnik"></span>

## Source

v0.2 (a table of seven criteria): our own development. The row "new conflict" was added in v0.4 from `docs/ispytanie1/VYSLEDKY.md`, section 6: none of the four answers of the pilot saw that a signal in the former place leaves the turn unregulated. The nearest existing technique is multi-criteria comparison without aggregation (the compiler's comparison).

[Back to the contents](#top)

<span id="m10"></span>

## M10. Stopping rule

<span id="m10--m10-pravilo-ostanovki"></span>

### M10. Stopping rule

It is worth collecting further information only when an answer can change the choice or the assessment of an unacceptable risk. Stopping is recorded in the same way as continuing.

<span id="m10--naznachenie"></span>

## Purpose

Decide for each open question: look for an answer, replace the search with a small trial, or stop.

<span id="m10--kogda-primenyat-i-kogda-net"></span>

## When to use it and when not

| Use it | Do not use it |
|---|---|
| at step 8 and every time one wants to widen the analysis | as a pretext to throw out an inconvenient link: exclusions go through M13 |

<span id="m10--vhod"></span>

## Input

Open questions from the matrix (M02), the table of explanations (M04), the check of what was excluded (M13); the profile of the options (M09).

<span id="m10--shagi"></span>

## Steps

1.  List the open questions.
2.  For each name the plausible answers and check whether at least one of them changes the choice or the assessment of risk.
3.  If it does not: stop and write down "we do not collect, because under answers X and Y the choice is the same".
4.  If it does: compare the price of the answer with the price of an error. With great uncertainty and a reversible step prefer a small trial; with irreversible damage require more.
5.  Write down the list "what would change the decision".

<span id="m10--shablon-rezultata"></span>

## Template of the result

| Question | Plausible answers | Does it change the choice? | Price of the answer; price of an error; is it reversible | Decision: search / trial / stop |
|---|---|---|---|---|
| | | | | |

Under the table: the list "what would change the decision".

<span id="m10--primer-stolovaya-vydumannyj-scenarij"></span>

## Example ("The canteen", an invented scenario)

| Question | Plausible answers | Does it change the choice? | Price of the answer | Decision |
|---|---|---|---|---|
| does the return differ between the first and the last in the queue | the difference is less than 3 points; at least 10 | yes: taste or time | scales, two weeks | search |
| what the children eat instead of lunch | a snack from home; nothing | no: under both answers the first step is the same | a survey of parents | stop |
| purchase prices of the food | higher; lower | no | a request to the supplier | stop |

<span id="m10--tipichnye-oshibki"></span>

## Typical errors

1.  Collecting out of interest.
2.  Stopping without a record because time ran out.
3.  "The answer will change nothing" is said without a list of plausible answers.
4.  Irreversibility is not taken into account.
5.  The rule covers up the exclusion of an inconvenient link.

<span id="m10--utochneniya-posle-progona"></span>

## Clarifications after the run

Added on 15. 11. 2026 from the questions of an outside performer (`../../v0.4/overeni/progon_karticek.md`). Answers to the questions of the third run (`../../v0.4/overeni/progon_karticek_3.md`) were added on 15. 11. 2026: these are the owner's decisions (`../../tasks/TASK_01b_odpovedi_na_otazky_progonu.md`; `../../ROZHODNUTI.md`, decision 3). The number of the question is in brackets.

| The performer's question | Answer |
|---|---|
| "Changes the choice" relative to which choice | Relative to the option now in the lead; while there is none, relative to the base decision. |
| Where to write the price of an error and reversibility | In the column "Price of the answer", separated by semicolons: price of the answer; price of an error; is it reversible. |
| Where the list "what would change the decision" is; M13 comes later | The list is written under the table. From M13 take the exclusions known by that moment. |
| Assessment of which risk, if the unacceptable is not named (second run) | The risk written down by the analyst as an assumption at step 1. Without it the rule works only by the sign "changes the choice". |
| Relative to what to decide "changes the choice" while the decision of step 8 has not been written down (third run, M10-1) | Relative to the base decision of step 2, not to the option the analyst considers the best after the profile. Clarifies the first answer of this table. |

<span id="m10--istochnik"></span>

## Source

v0.1 (section "Stopping rule") and v0.2: our own development. Close to the eighth step of ACH in Heuer: name in advance what would make you revise the conclusion. The nearest existing term is the value of information in decision analysis (the compiler's comparison, the primary text was not read); ours is a qualitative form of the same question, without a calculation.

[Back to the contents](#top)

<span id="m11"></span>

## M11. Log of shifts

<span id="m11--m11-zhurnal-sdvigov"></span>

### M11. Log of shifts

The log of shifts records what the analysis changed compared with the base analysis and does not assess whether things became better. The record "no shifts" is a full result.

<span id="m11--naznachenie"></span>

## Purpose

Compare the base analysis with the outcome by four items and for each difference name the link that caused it.

<span id="m11--kogda-primenyat-i-kogda-net"></span>

## When to use it and when not

| Use it | Do not use it |
|---|---|
| always at step 9 | for assessing quality: that is done separately by `MERENI.md` |

<span id="m11--vhod"></span>

## Input

The base analysis with a time mark (step 2); the final decision and forecast (step 8); log of links (M03).

<span id="m11--shagi"></span>

## Steps

1.  Put the base record and the final one side by side.
2.  Compare four items: model of the link, forecast, choice of measurement, choice of action.
3.  For each difference name the link and do the deletion check: does the outcome hold if this link is removed from the log.
4.  If there are no differences, write "no shifts" and list what was checked.
5.  Do not give an assessment "better or worse".

<span id="m11--shablon-rezultata"></span>

## Template of the result

| № | Type | In the base | Now | Link No. | Does the outcome hold without the link? |
|---|---|---|---|---|---|
| | | | | | |

<span id="m11--primer-stolovaya-vydumannyj-scenarij"></span>

## Example ("The canteen", an invented scenario)

| № | Type | In the base | Now | Link No. | Does the outcome hold without the link? |
|---|---|---|---|---|---|
| 1 | action | introduce two dishes | first two weeks of two breaks and weighing by class | L1, L2 | no |
| 2 | measurement | share of the return overall | share of the return by class and time at the table | L2 | no |
| 3 | forecast | return no higher than 20% in a month | with two dishes 22–28% | a link from the wheel: the choice at the line lengthens the queue | no |

<span id="m11--tipichnye-oshibki"></span>

## Typical errors

1.  More text and reservations are taken for a shift.
2.  A shift is recorded as an improvement.
3.  A link is attributed to a shift after the fact, without the deletion check.
4.  The record "no shifts" is hidden.
5.  The base record is corrected after the analysis.

<span id="m11--utochneniya-posle-progona"></span>

## Clarifications after the run

Added on 15. 11. 2026 from the questions of an outside performer (`../../v0.4/overeni/progon_karticek.md`). Answers to the questions of the third run (`../../v0.4/overeni/progon_karticek_3.md`) were added on 15. 11. 2026: these are the owner's decisions (`../../tasks/TASK_01b_odpovedi_na_otazky_progonu.md`; `../../ROZHODNUTI.md`, decision 3). The number of the question is in brackets.

| The performer's question | Answer |
|---|---|
| Who chooses the final decision and where | The outcome is written down in the form of step 8 of `PRUVODCE.md`. The analyst gives a recommendation; the client decides. |
| The base proposal has only a choice, without a forecast | The analyst completes the forecast and the measure at step 2: after reading the package but before steps 3–9. This is recorded as "the forecast was completed by the analyst". |
| What the "model of the link" of the base analysis is | The explanation on which the base choice rests, stated or implied. |
| Whether to delete the links one by one or as a group | One by one; if the outcome holds without each but does not hold without two at once, write down the pair. |
| What to compare the base forecast with (second run) | At step 8 the forecast of the base decision is recalculated with the links found taken into account; a shift of the type "forecast" is the difference between the original and the recalculated forecast of the base decision. |
| A shift is caused by an explanation from M04, not by a link of the log (third run, M11-1) | Record it as a shift, with a mark of the source of the shift: in the column "Link No." name what caused it, for example "explanation A (M04), not a link". |

<span id="m11--istochnik"></span>

## Source

The sign of integration from v0.1 (section "When integration has really taken place"): our own development. The deletion check was added in v0.4.

[Back to the contents](#top)

<span id="m12"></span>

## M12. Forecast in advance

<span id="m12--m12-prognoz-zaranee"></span>

### M12. Forecast in advance

The forecast, the deadline and the sign of error are written down before the result and are not corrected afterwards. After the pilot a rule was added: a sign of success is not built on counting rare events.

<span id="m12--naznachenie"></span>

## Purpose

Fix what we expect from the decision and by which observation we shall know that we were wrong.

<span id="m12--kogda-primenyat-i-kogda-net"></span>

## When to use it and when not

| Use it | Do not use it |
|---|---|
| at step 2 (forecast of the base decision) and at step 8 (forecast of the final one) | if the outcome cannot be observed within the deadline named: then write this down and choose the nearest observable measure |

<span id="m12--vhod"></span>

## Input

The decision; the main measure from the task statement; log of links (M03).

<span id="m12--shagi"></span>

## Steps

1.  Choose a measure that stands close to the mechanism and is observed often.
2.  Check for rarity. If the measure counts separate events (accidents, failures, complaints): estimate how many of them are expected over the observation period if nothing is changed; if fewer than five, the measure is rare, it cannot be a sign of success, it is only observed. If the measure is a share or a quantity: there must be at least five measurements over the period.
3.  Write down the forecast as a number, an interval or a probability, with a deadline; next to it the forecast "without action".
4.  Write down the sign of error, who will measure and how, and the condition for undoing.
5.  Put the date and time; do not change the record. After the outcome compare by the rules of `MERENI.md`, section 5.

The threshold "fewer than five" is a working convention of the project, not a rule from a source.

<span id="m12--shablon-rezultata"></span>

## Template of the result

| Field | Record |
|---|---|
| Measure and way of measuring |  |
| Expected number of events over the period without action (check for rarity) |  |
| Forecast under the decision: value or interval, deadline |  |
| Forecast without action |  |
| Sign of error |  |
| Who will measure and when |  |
| Condition for undoing |  |
| Date and time of the record |  |

<span id="m12--primer-stolovaya-vydumannyj-scenarij"></span>

## Example ("The canteen", an invented scenario)

| Field | Record |
|---|---|
| Measure | share of the return by weight for the classes of the second break, daily |
| Check for rarity | 10 weighings in two weeks, the measure is frequent |
| Forecast under the decision | the return of the former "last" classes will fall by at least 8 points in two weeks |
| Forecast without action | will stay within 24–39% (S2) |
| Sign of error | a fall of less than 3 points |
| Who will measure | a worker appointed by the head teacher before the trial starts |
| Condition for undoing | complaints about cold food in more than three classes |
| Date of the record | 15\. 11., 11:40 |

An example of a rare measure that must not be taken: "not a single food poisoning in a year". With zero or one event expected a year such a sign will be met without any action too.

<span id="m12--tipichnye-oshibki"></span>

## Typical errors

1.  A forecast without a number and a deadline: "the situation will improve".
2.  A sign of success on a count of rare events (in the pilot: "0–1 collisions in three years").
3.  There is no forecast "without action", so regression to the mean is taken for an effect.
4.  The record is corrected after the result.
5.  The person who will measure is not appointed.

<span id="m12--utochneniya-posle-progona"></span>

## Clarifications after the run

Added on 15. 11. 2026 from the questions of an outside performer (`../../v0.4/overeni/progon_karticek.md`). Answers to the questions of the third run (`../../v0.4/overeni/progon_karticek_3.md`) were added on 15. 11. 2026: these are the owner's decisions (`../../tasks/TASK_01b_odpovedi_na_otazky_progonu.md`; `../../ROZHODNUTI.md`, decision 3). The number of the question is in brackets.

| The performer's question | Answer |
|---|---|
| What to count as an "event" in the check for rarity | The check applies to measures that count separate events: accidents, failures, complaints. For a share or a quantity measured regularly the condition is different: at least five measurements over the period. |
| The measure is zero without action by construction | This is not a rare measure but a new one: the forecast "without action" is zero. The sign of success is then set by the main measure of the task statement. |
| How to choose the threshold of the sign of error; what about the zone between the forecast and the sign of error | The threshold is put where the result can no longer be told apart from the forecast "without action". The zone between is called "not told apart" and counts neither as success nor as error. |
| Is the yearly number of loans a count of events or a quantity; what to forecast under the decision "obtain what is missing" (second run) | Thousands of events a year are a frequent measure; the condition of five measurements refers to how many times it is read over the period. Under the decision "obtain what is missing" or "small trial" the forecast is the expectations of the distinguishing observation under each explanation. For the base decision the columns "who will measure" and "condition for undoing" are filled in if known, otherwise "not appointed". |
| The threshold of the sign of error if the spread of the measure without action is not given (third run, M12-1) | Do not set a numerical threshold. Write down the direction and "set the threshold after the measurement before". Clarifies the answer about the threshold above. |
| The forecast of a small trial that checks a link, not the explanations of M04 (third run, M12-2) | The forecast is a record of what the trial will show under each of the explanations. |

<span id="m12--istochnik"></span>

## Source

The practice of preregistration: Nosek et al. (2018), from the source, see `ZDROJE.md`. The rule about rare events: our own development from `docs/ispytanie1/VYSLEDKY.md`, section 5.

[Back to the contents](#top)

<span id="m13"></span>

## M13. Check of what was excluded

<span id="m13--m13-proverka-isklyuchenij"></span>

### M13. Check of what was excluded

The check of what was excluded keeps the boundary of the analysis from becoming a wall: for each substantial exclusion it is recorded who can dispute it and what will bring it back into the analysis. It is filled in only for exclusions able to change the choice.

<span id="m13--naznachenie"></span>

## Purpose

Make exclusions from the analysis visible and checkable by another person.

<span id="m13--kogda-primenyat-i-kogda-net"></span>

## When to use it and when not

| Use it | Do not use it |
|---|---|
| at step 3 when the boundary is recorded; later every time a link is dropped by the stopping rule (M10) | for everything left outside the boundary: rows for what is plainly insignificant turn the check into a ritual |

<span id="m13--vhod"></span>

## Input

The record of the boundary; the list of dropped questions from M10.

<span id="m13--shagi"></span>

## Steps

1.  List what is left outside the analysis.
2.  Select the exclusions that, at a plausible value, could change the choice or the assessment of risk.
3.  For each fill in four columns. In the column "who can check" name the position of a specialist in the field or of an affected participant, not the analyst.
4.  Write the condition of return as an observation, not as "if needed".
5.  At step 9 check whether any condition of return has been met.

<span id="m13--shablon-rezultata"></span>

## Template of the result

| What is excluded | Why | Who can check whether it is justified | What will bring it back into the analysis | At step 9: was it met? |
|---|---|---|---|---|
| | | | | |

<span id="m13--primer-stolovaya-vydumannyj-scenarij"></span>

## Example ("The canteen", an invented scenario)

| What is excluded | Why | Who can check | What will bring it back into the analysis |
|---|---|---|---|
| meals at home and snacks | there are no data; the first step does not depend on them | school nurse; parents' council | the return did not change after the trial with two breaks |
| the norm for the composition of rations as a cause of the monotonous menu | the founder approves the menu, the school does not change it (S7) | the founder's specialist in nutrition | the return stays high on the days of particular dishes after the trial |

<span id="m13--tipichnye-oshibki"></span>

## Typical errors

1.  The analyst checks their own exclusion.
2.  The condition of return: "if needed".
3.  Rows are started for everything indiscriminately.
4.  Excluded because "this is not our field".
5.  Nobody returned to the table at step 9.

<span id="m13--utochneniya-posle-progona"></span>

## Clarifications after the run

Added on 15. 11. 2026 from the questions of an outside performer (`../../v0.4/overeni/progon_karticek.md`).

| The performer's question | Answer |
|---|---|
| Where the record of the boundary is made | At step 3 by the form of `PRUVODCE.md`. |
| The list "outside the analysis" is endless | Write only what is named in the task statement or the package and left outside the analysis, and what was considered and dropped. |
| The package has no specialists in the field | Name the kind of specialist with the mark "not named in the package". Do not invent names and positions. |
| Where to mark whether a condition of return has been met | A fifth column: "at step 9: met / no". |
| Can a factor be left inside while the action on it is moved outside (second run) | Yes; then the column "what is excluded" gives the action, not the factor. |

<span id="m13--istochnik"></span>

## Source

After the measurement of "anti-silo stance" in Martins (2026); the wording of the four columns is from an external review of v0.3 (the text of the review is not in the repository). The requirement to record what is excluded from the boundaries and why is in Bammer (2013): see `ZDROJE.md`. Two of the columns are ours: who can check and what will bring it back into the analysis. The nearest existing approach is boundary critique in systems analysis (the compiler's comparison, the primary text was not read).

[Back to the contents](#top)

<span id="m14"></span>

## M14. Table "participant × participant" (candidate, not tested)

<span id="m14--m14-tablica-uchastnik--uchastnik-kandidat-ne-proveren"></span>

### M14. Table "participant × participant" (candidate, not tested)

The table shows with which of the participants each link of the log lies: who controls its factor, who bears the consequence and who sees it; this gives two separate marks, kind A "does not bear" and kind B "does not see". Status: **candidate, not tested**. In TASK 06 one common mark "nobody's" did not pass the threshold of reproducibility (27 of 33, 0.82 with a threshold of 0.85), N2 was not tested, N3 was not tested (`../../v0.5-navrh/NICI_VAZBY/VYSLEDKY.md` §1). Kinds A and B were introduced by decision 19 and have never been labelled.

<span id="m14--naznachenie"></span>

## Purpose

Find the links for which nobody is wholly responsible and for each name a move by its kind: kind A is treated with money, a right or a rule; kind B by passing the information to the one who decides.

<span id="m14--kogda-primenyat-i-kogda-net"></span>

## When to use it and when not

| Use it | Do not use it |
|---|---|
| at step 5 of the full form (step 4 of the short one), after the log of links, if step 1 is marked "M14: yes", if the task has at least two participants and for at least one link the one in control and the one who bears may be different | in a task without acting persons or with one participant (write in one phrase "one participant: …"); for links that are not in the log; as a way to find someone to blame |

M14 is a candidate, so its use is marked at step 1 ("M14: yes / no"): in this way a trial can separate the contribution of the protocol from the contribution of M14 (objection Zh2 of the critique of v0.5). It is not mandatory to draw the table: with three participants or fewer the columns "controls / bears / sees" in the log M03 and a column of marks are enough. The table is needed when there are more than three participants and the marks are hard to check by eye.

<span id="m14--vhod"></span>

## Input

Log of links (M03) with the columns "controls the factor", "bears the consequence", "sees the consequence"; the list of participants of step 3 with the rule of merging.

<span id="m14--pravila-kotorye-zapisyvayutsya-do-zapolneniya"></span>

## Rules written down before filling in

| № | Rule | Where from |
|---|---|---|
| 1 | A participant is a person, a group of persons or a body from the materials that can change a quantity by its decision or bears or sees the consequence (`../SLOVNIK.md` §11.5). A group (readers, visitors) is one participant if it acts as one whole in this task; if parts of the group bear different things, split it. Someone who only reports information does not count as a participant; if they also decide, bear or see, they are a participant. The last row and column is NN (not named) | TASK 06, rule 1; clarified after B10, B12 of the run of v0.5 |
| 2 | An organisation and its manager are one participant if the materials do not separate their powers. If they do, write this down before filling in. The organisation's workers and other bodies (trade union, council) are separate participants if they themselves decide, bear or see something | TASK 06: all the "no" answers rested on this rule, so it is written explicitly; clarified after B11 |
| 3 | "Controls": can change the factor by its decision; the one without whose consent the factor cannot be changed (trade union, council) also controls, codes separated by commas. The one in control must follow from the materials: the one who decided or is entitled to decide is named. A passive without an agent ("reduced", "cancelled") gives NN, except when the one in control can be derived from the record: the factor belongs to an organisation or person named in the materials whose decision it is by the record (for example, "the opening hours of the clinic's laboratory were reduced": the clinic decides); then its code is written, and "derived from F…" in the ground (decision 46). The derivation is made only from a record in the materials, not from a general notion of who usually decides; a person's proposal does not make them the one in control if their power is not named. If a factor has nobody in control because it is an intermediate quantity of a chain (heat, a queue), the one in control is whoever controls the nearest cause of this factor in the log; the column gives the code and "through L…" | a proposal of TASK 06 §8 after four divergences out of six; not tested |
| 4 | "Bears": loses or pays because of the change of the consequence (money, time, health, access) or is liable by a rule or contract; the one who bears can be derived from the record (for example, "a permit for a fee": the one who receives it pays), then "derived from F…" is written in the ground (decision 31). "Sees": receives the consequence in their own bill, measurement, report or complaint; it is enough if a record or rule implies that the report goes to this participant (for example, a rule of funding by report); if the addressee does not follow, NN | TASK 06, rule 2; "sees" is now a separate column; clarified after B17–B19; the derivation of the one who bears by decision 31 (TASK 09, link 8) |
| 5 | If the one in control is NN, no marks are given: "unclear, the one in control is not named". NN for those who bear or see does not by itself make a link nobody's | v0.5; in TASK 06 the rule "NN for the factor → yes" gave "yes" by construction (critic Zh1) |
| 6 | "Controls" does not mean "is to blame" and does not mean "is entitled to demand" | Coase 1960, as read in TASK 06 |

<span id="m14--shagi"></span>

## Steps

1.  Write out the participants and the rule of merging (rules 1, 2). Done if it can be said of any person from the materials whether they are a participant or a source.
2.  For each link of the log fill in the three columns with participant codes (rules 3, 4). Done if each link has a code, "through L…" or NN in the column "controls", and a code or NN in the columns "bears" and "sees".
3.  Draw the table: the rows are the one who controls; the columns are the one who bears or sees. Enter the number of the link with a letter in each cell "row of the one in control × column of the one who bears or sees": "b", "s" or "bs". The cells where the row and the column are one participant (the diagonal) are grey.
4.  Set the marks by the table below. Mark A is given when "b" stands by a participant who does not control the factor, even if the one in control also bears a part (soft rule, decision 22). If there are several in control, B is given when none of them has "s". Done if each link has one of the marks: A / B / B? / A, B / A, B? / no / unclear.
5.  For each marked link write down a move by its kind and, for each move, who is entitled to make it (as in M08 and M09: "who is entitled", not "who has been appointed"). The move is carried over to the step of options (full form: step 7; short: step 6) as an option or as a part of one.

| What is in the row of the one in control | Mark | Move at the step of options |
|---|---|---|
| there is "b" in another participant's column (there may be "b" on the diagonal: soft rule, decision 22) | A "does not bear" | money, a right or a rule: shift the cost to the one who decides (a fee, a tariff), a contract between the one who decides and the one who bears, or a norm mandatory for the one who decides |
| there is no "s" on the diagonal, there is "s" in another column, and the materials give grounds that this information does not reach the one in control | B "does not see" | pass the information to the one who decides: into which bill, measurement, report or meeting, from whom, how often |
| there is no "s" on the diagonal, there is "s" in another column, but the materials do not say whether the information reaches the one in control | B? | a question to the data: does the one in control receive this information; if not, a move of kind B |
| both are true | A, B | both moves; first B if without the information the one who decides will not accept move A (our proposal, not tested) |
| "b" only on the diagonal, and there is "s" on the diagonal | no | one participant holds the link; there is no move by M14 |
| none of the participants named has "s" (only NN in the column "sees"), the one in control is named | B? | a question to the data: who sees the consequence and in which record; if nobody, a move of kind B (decision 30, TASK 09, links 8 and 9) |
| the one in control is NN | unclear | a question to the data: who controls the factor; into the list of what is missing at the step of the decision (full form: step 8; short: step 7) |

<span id="m14--shablon-rezultata"></span>

## Template of the result

Log (columns to M03):

| Link No. | Controls the factor | Bears the consequence | Sees the consequence | Mark | Move and who is entitled |
|---|---|---|---|---|---|
| | | | | | |

Table: blank `../TABULKA_ucastniku_blank.svg`, description and example `../TABULKA_ucastniku.md`.

<span id="m14--primer-bassejn-vydumannyj-scenarij-prochtenie-sostavitelya-ne-klyuch"></span>

## Example ("The pool", an invented scenario; the compiler's reading, not a key)

Rule of merging: UPR is the manager and the pool as an organisation (budget, orders, shifts), because the package does not separate the powers. GOR (the city: owner, contract with the schools) is separate.

| № | Link | Controls | Bears | Sees | Mark | Move |
|---|---|---|---|---|---|---|
| L4 | the cover is not pulled over → night heat losses are higher | UPR through L3 | UPR | TEKH (the technician: heat meter, B3) | B? | the package does not say whether UPR receives the meter readings; a question to the data; if not, pass the night heat consumption into UPR's monthly report next to the gas bill; UPR is entitled (by its own order) |
| L9 | season ticket prices → number of visits | SOV (the council) | UPR (revenue), POS (visitors) | UPR (ticket office) | A, B? | B?: the package does not say whether the number of visits reaches SOV; if not, SOV receives from UPR the number of visits by type of season ticket before the prices are approved; A: a rule by which the revenue from the price counts in the pool's budget, GOR or SOV is entitled |
| L8 | the gas price rose → the expense in crowns rose | NN | UPR | UPR | unclear | a question: who sets the gas price (supplier, contract); into the list of what is missing |

A full example on ten links: `../TABULKA_ucastniku.md`.

<span id="m14--tipichnye-oshibki"></span>

## Typical errors

1.  Mark A is read as "to blame": it is about with whom the consequence lies, not about blame.
2.  NN for a factor is replaced by a guess ("probably the director"), and the link has become "yes". NN is a question to the data.
3.  The rule of merging is chosen after filling in, so that there are more or fewer marks.
4.  "Sees" is given without a named bill, measurement, report or complaint.
5.  The table is filled in, but the moves by kind are not carried over to step 7.

<span id="m14--otkrytye-voprosy-zapisano-do-proverki"></span>

## Open questions (written down before testing)

| Question | Why it is open |
|---|---|
| Will the soft rule blur mark A ("the water is colder → older people come less often": UPR loses the revenue, older people the swimming) | the owner chose the soft rule (decision 22, 15. 11. 2026); the risk: almost all links with outside bearers will receive A; tested by sheet 4 and by the agents' labelling after it |
| The coarseness of the consequence for "sees": UPR does not see "night heat losses" but sees their part in the gas bill (objection Zh3) | the consequence is taken as recorded in the log of the link; a more general consequence that the one in control sees is written in a note; the rule is not tested |
| Rules 3 and 5, the column "sees" and the example with the cover were drawn up after the compiler knew the outcome of TASK 06 and the owner's example (objection Zh12) | the match of the marks with decision 19 on "The pool" does not serve as an argument; a test only on a new package (sheet 4) |
| Are marks A and B reproducible separately | not labelled; the sign "sees" matched worst of all in TASK 06 (roles 10 of 33) |
| Does the table help to find what was missed (N3 of TASK 06) | not tested |
| Rule 3 on an intermediate quantity | proposed after the divergences of TASK 06; not tested by other runs |

<span id="m14--utochneniya-posle-progona"></span>

## Clarifications after the run

Answers to the questions of an outside performer of the run of workbook v0.5: `../overeni/progon_pruvodce.md`.

After sheet 5 (19. 11. 2026, decision 46): the derivation of the one in control from a record, with the mark "derived from F…", was added to rule 3, after the pattern of decision 31. The occasion: link 6 of sheet 5, where the owner named the chief physician as the one who decides, while both labellers put NN by the earlier rule (`../overeni/list5/razmetka/SROVNANI_s_vlastnikem.md`). The labellings of sheet 4 and sheet 5 were made by the rule before this edit and are not recalculated. The rule is not tested.

After TASK 09 (17. 11. 2026, decisions 30 and 31): the row "only NN in the column "sees" → B?" was added to the table of marks, and the derivation of the one who bears from a record, with the mark "derived from F…", was added to rule 4. Both holes were found by the two labellers of sheet 4 (`../overeni/list4_razmetka/VYSLEDKY_agenty.md` §4). The labelling of TASK 09 was made by the rules before these edits.

<span id="m14--istochnik"></span>

## Source

The form of the table is from a source: the N² diagram (NASA Systems Engineering Handbook 2007, §4.3 and app. F), DSM for people and teams, the overlay of two matrices on one list in Sosa, Eppinger, Rowles (2004); the responsibility matrix RAM (NASA SP-2019-3708). No primary open description of RACI could be found (`../ZDROJE.md`, card 2.20). The gap "controls / bears" is from economics: Pigou (1932), Coase (1960), split incentives (Economidou, Bertoldi 2015). The ground for "does not see": Burt (2004), Folke et al. (2007). All these sources were read in TASK 06: `../../v0.5-navrh/NICI_VAZBY/ZDROJE.md`, `zdroje/KARTY.md`. Our own development: the meaning of a cell, the separate marks A and B, the moves by kind, rules 3 and 5.

[Back to the contents](#top)

<span id="m15"></span>

## M15. Bringing the runs together (candidate, not tested)

<span id="m15--m15-svedenie-progonov-kandidat-ne-proveren"></span>

### M15. Bringing the runs together (candidate, not tested)

M15 brings N independent runs of the workbook on the same materials into one outcome:

- the links are laid out on three shelves: core, candidates, removed;
- a candidate is checked against the source, not removed by the number of votes;
- the fields of a link are taken by majority without compromises;
- the steps of the decision are divided into the outcome and the disputed ones;
- the report always shows on what numbers the outcome rests.

This is bringing together, not a check: agreement between runs of one model does not say that a link is right. Errors of models coincide: in Kim et al. (2025) two models, when both are wrong, choose the same wrong answer in about 60% of cases (on multiple-choice tasks; this figure does not carry over to links). The tool was written under decision 49 (TASK 16); five rules were clarified by the owner's decision 51 (participants one by one, at least three runs, the disputed pair of the student studio, a checker of another model and a sample by the owner, thresholds as the owner's choice). The original propositions of the owner and the coordinator were checked against sources (`../overeni/svedeni/ZDROJE.md`); where a proposition was changed, this is said in the column "Where from". Calculation: `../overeni/svedeni/svedeni.py`. Status of the whole tool: candidate, not tested.

<span id="m15--naznachenie"></span>

## Purpose

Give one outcome when the workbook has been gone through several times (two, three, ten arms). The outcome is derived by a recorded rule, not assembled by the lead by hand, and a person decides only what the rule cannot.

<span id="m15--kogda-primenyat-i-kogda-net"></span>

## When to use it and when not

| Use it | Do not use it |
|---|---|
| two or more runs of one workbook on the same materials (a final outcome only with three or more, rule 5) that did not see each other; the rules of the section "before the runs" were written down before the first run | the runs saw each other or a common draft; runs on different materials; as a way to "check" a link: checking against the source (rule 4) is a separate step and does not prove that the link is right in life |

<span id="m15--vhod"></span>

## Input

- Files of the links of each run: the log of step 5, `vazby.json` or a table.
- Table of groups (step 2).
- Steps of the final decision of each run (step 2).
- The materials the runs worked on, for checking the candidates.

<span id="m15--pravila-kotorye-zapisyvayutsya-do-progonov"></span>

## Rules written down before the runs

| № | Rule | Where from |
|---|---|---|
| 1 | The runs are independent: the same materials, the same assignment, they do not see each other or anyone's drafts. There are at least three runs (decision 51). Written down are N, the ceiling on the number of runs, three numbers of saturation (rule 7), the extent of the check of the core (all groups or how many by sample), who the checker is (which model or person) and the seed of the sample for the owner (rule 4). Independence of the runs does not make their errors independent: runs of one model may err in the same way | proposition 1 confirmed: independence of estimates in Delphi (Dalkey, Helmer 1962) and double selection without consultation in systematic reviews (Cochrane Handbook, ch. 4, 5; O'Connor, Joffe 2020, p. 6); the reservation about coinciding errors after Kim et al. 2025; at least three runs and recording the seed by decision 51 |
| 2 | The links of the runs are brought into groups by the lead or a separate run by the rule of pairs `docs/pripady/studie/prubeh/PRAVIDLA_SROVNANI.md` §2, extended to N: a group is links of different runs with the same factor quantity and the same consequence quantity in meaning and in one direction. If a group is covered in a run by two or more of its links (a chain), this run counts for the shelf, but its fields are not brought together: fields are brought together only for the runs that have one link in the group. A group brought together with doubt (a partial pair, different measures of one quantity) is marked "disputed" and does not count as core: its links go to the checker as candidates. The ground of the mark is written in the group (in the student studio the pair L4/L5 was marked by decision 51). Each link of each run is in exactly one group. Links are matched by their texts before the fields and marks are looked at; the ground of each group is written in one line as the lead's decision, with a date | proposition 2 changed: the rule of a chain is written down in advance, because runs cut the same thing coarsely or finely ("lumpers", "splitters", O'Connor, Joffe 2020, p. 6), and the decision about groups is recorded as the lead's decision |
| 3 | Shelves. Core: the group is present in more than half of the runs (n \> N/2). Candidates: n ≤ N/2. Removed: candidates that did not pass the check (rule 4). For each group the report gives n of N. The shelves are recalculated at each new N; the checker's verdict does not depend on the shelf. The core is also checked against the source to the extent recorded before the runs (rule 1); the report prints "core checked k of m". A group of the core without support is not removed but goes to a person as "core without support"; core with the outcome "unclear" also goes to a person and does not enter the outcome | proposition 3 kept with a reservation: the threshold "more than half" is **the owner's choice, not justified** (kept by decision 51, to be revised after the trial of TASK 17; no source justifies it as a threshold of truth; by Krippendorff 2004, p. 13, a majority decision of three or more coders does not raise reliability); the check of the core was added after Kim et al. 2025 and after the control on the student studio, where the checker found no support for one link of the core out of ten |
| 4 | A candidate is not removed by the number of votes. It is checked by a separate checker run. The checker sees only the wording of the link (factor, mechanism, consequence) and the materials. The checker does not see the number of runs, the numbers and the shelf; the links are shuffled. The question: do the materials contain a record on which the link rests (a short quotation and the place), and does this record say that the factor leads to the consequence in this direction, not merely mention both quantities, and that this is a link, not a decision rule of the work itself. Four outcomes. There is: the candidate stays with the mark "found by n of N". The record contradicts the link or there is no such quantity in the materials: it is removed, the reason is written down. There is no record, but the link rests on knowledge outside the materials: "awaits information". Unclear: also "awaits information"; such links do not enter the outcome and go to the list of what is missing. Before M15 is used in an automatic tool both conditions are needed (decision 51): a checker of a model other than that of the runs, and a sample check by the owner of 5 links out of those where the checker said "there is" or "there is not". The sample is made by a script from a seed written down before the sampling (the first by sha256 of the seed and the group number), so it does not depend on the verdicts and is not chosen by the lead. For each link the owner writes "agree" or "do not agree" with a date; a divergence is printed, the owner decides what to do with it. While the checker is of the same model, its "there is" does not count as a check: the report writes this in its header, and a person looks through all the "removed". The report prints unmet conditions at the beginning | proposition 4 confirmed and changed in two places: the third outcome "awaits information" after "awaiting assessment" in Cochrane (ch. 4); a checker of a different nature, because a judge model overrates the accuracy of its own provider's models (Kim et al. 2025, section 4); both conditions (another model and a sample by the owner) by decision 51. An illustration on data, not a check: on TASK 12 voting would have thrown out 28 of the 48 groups that a checker of the same model recognised as right (the arms there are different, the groups were numbered by the checker after the verdicts) |
| 5 | The fields of a link (controls, bears, sees, kind A, kind B, status) are brought together for each field separately and only over the runs with a full match. A value is taken if more than half of the runs that gave the field gave it. The participant fields (controls, bears, sees) are brought together for each participant separately (decision 51): a participant is included if named by more than half of the runs that gave the field. Otherwise "?", and the divergence goes to the list of questions to the rules. If the majority itself gave "?" (for example, "it is unknown whether the information arrives"), this is a value, not an absence of a majority. If the majority gave "?" and the minority a definite value, this is also a question to the rules. The value of one run ("1 of 1") is shown as a proposal and does not count as decided. No average and no "compromise" is derived; a set of participants that no run named also gives "?". Bringing the set together as a whole is left in the script only for comparison (`mnozina: cela`). With N = 2 a third full run is always added (decision 51): with two there is no majority for a field under any divergence, so an outcome from two runs is only preliminary, and the fields, shelves and steps are final after the third (a run "for the fields only" is not used: it is not independent) | proposition 5 confirmed; "the majority itself gave "?"" and the case N = 2 were clarified on the data of sheet 5 and the student studio; bringing participants together one by one and the third run at N = 2 were chosen by the owner (decision 51); with N = 2 for participants this is the intersection of the sets of two runs |
| 6 | The final decision: the decision of each run is laid out into steps, this is done by the lead, like the groups. The rule of when two steps count as one is written down in advance, just like rule 2 for links. A step enters the outcome if more than half of the runs have it. The other steps are put before a person as a list of "disputed steps" with the number of runs for each. The person checks the coherence of the outcome: whether a step of the outcome rests on a disputed step (in the student studio the measurements entered the outcome, while "who will take the measurements" stayed disputed) | proposition 6 confirmed; recording the rule of identity of steps was added: Dalkey and Helmer (1962) brought estimates together only where agreement is possible |
| 7 | How many runs: saturation is set before the start by three numbers (Guest et al. 2020). First: the base, the first runs that form the initial list of groups; 2 by default. Second: the run length, how many runs in a row after the base are checked for something new; 2 by default. Third: the threshold, how many new groups not removed by the check are allowed in a run of the series; 0 by default. New groups are counted without regard to the shelf they will receive after all the runs, so that the curve does not look ahead. The rule is not used if the links are set by the assignment itself (as on sheets 4 and 5); with N less than base + series the report writes "stopping is impossible at this N"; stopping by the ceiling and by saturation are distinguished. Stopping: a series of runs in a row gave no more than the threshold. The ceiling on the number of runs is written down too. Do not start without a recorded ceiling. The order of the runs affects the curve, so the stability of the stopping point is checked by permutations of the order | proposition 7 changed: the owner's rule "the next run brought nothing new" is a series of 1 with a threshold of 0; by Guest a series of 2–3 is more cautious; the base of 2 is a convention (in Guest 4 by default, for interviews); Guest et al. themselves call the choice of the threshold "purely subjective", so the base, series, threshold and ceiling are **the owner's choice, not justified** (kept by decision 51, to be revised after the trial of TASK 17); permutations after the bootstrap in Guest |
| 8 | A person decides only the "disputed steps" and the coherence of the outcome, "core without support" and "awaits information", the removed candidates (reviews the reasons) and the questions to the rules; the owner also checks a sample of 5 links (rule 4). Each decision is written with a date into the report on bringing together and, if it changes a rule, also into `docs/ROZHODNUTI.md`. The raw answers of the runs and the outcome of bringing together are stored separately, the outcome does not correct the raw answers | proposition 8 confirmed; separate storage after Cochrane (ch. 5) |
| 9 | The report always shows: at the beginning, unmet conditions of decision 51 (fewer than three runs, a checker of the same model, the owner's sample not done or with divergences), the sample for the owner and the owner's verdicts, who checked and the extent of the check of the core, N, the size of the core and how much of it was checked, how much core is without support, how many candidates passed, were removed and are waiting, the reason for removing each candidate and a quotation for each that passed, the shelf "not checked" if there was no check, agreement for each field (share of unanimity, whether there is a majority, and Krippendorff's alpha for nominal data with gaps) and the lowest alpha, the saturation curve in the form "base + series" and the stability of stopping. Questions to the rules with the same distribution over one field are printed in one line (it is probably one divergence of the rules). An outcome without these numbers is not issued; if links have no fields (for example, findings), this is written. The alpha thresholds (0.800 and 0.667 in Krippendorff) are not applied: they were derived for human coders | proposition 9 confirmed and supplemented: alpha and its minimum (Krippendorff 2004, p. 13), reasons for exclusion (Cochrane, MECIR C41), the saturation report (Guest et al. 2020) |

<span id="m15--shagi"></span>

## Steps

1.  Before the runs write down rules 1, 3, 7 (N at least three, base, series, threshold, ceiling, seed of the sample) and the assignment file for bringing together.
2.  After the runs bring the links into groups by rule 2 and lay out the decisions into steps by rule 6. For each group and each step write down the ground in one line.
3.  Start `svedeni.py` without the check: shelves, fields, disputed steps.
4.  Check the candidates (and, if possible, the core) with a separate checker run of another model by rule 4. Enter the verdicts and start `svedeni.py` once more.
5.  The owner checks the 5 links of the sample from the report and writes the verdicts into the sample file; start `svedeni.py` once more.
6.  From the saturation curve decide whether another run is needed (rule 7). If so, return to step 2 with the new run.
7.  Put before a person the disputed steps, the core without support and the questions to the rules. Write down their decisions with a date.

<span id="m15--shablon-rezultata"></span>

## Template of the result

The report `<assignment>.SVEDENI.md` that `svedeni.py` prints:

- unmet conditions of decision 51;
- numbers;
- agreement by field with alpha;
- shelves by group with the majority fields;
- questions to the rules;
- steps of the decision: outcome and disputed;
- the sample for the owner and the owner's verdicts;
- saturation and the stability of stopping.

<span id="m15--primer-studie-n--2-chisla-iz-overenisvedenidatastudiezadanisvedenimd"></span>

## Example (student studio, N = 2; numbers from `../overeni/svedeni/data/studie/zadani.SVEDENI.md`)

| What | Value |
|---|---|
| groups | 21 (pairs of TASK 02; S04, the pair L4/L5, marked disputed by decision 51) |
| core | 9 (both arms), 9 of 9 checked as a blind control by the same checker of the same model; 1 without support ("the place was chosen by clustering → a naive "before and after" exaggerates the effect") |
| candidates | 12: 11 links of one arm and the disputed S04; 11 passed the check (S04 among them), 1 was removed ("control of the parking ban → cars in the visibility zone": there is no support in the text of the studio) |
| fields without a majority | 5 of 60 cells of the groups given by both arms ("kind B" 3, "sees" 2); with the set as a whole it would have been 15, of them 7 for "controls", and 5 of these 7 are one divergence of the rules (the second analysis put the police among those in control); alpha (counted over whole sets) for "controls" 0.147, for "kind A" and "status" 1.000 |
| steps of the decision | 5 into the outcome, 3 disputed (one run each) |
| saturation | the second run gave 2 new links not removed by the check; with a base of 2 and a series of 2 stopping is impossible before the fourth run |
| conditions of decision 51 | three are not met: two runs (the third was not started, the owner's word is needed), a checker of the same model, the owner's sample 0 of 5 (S05, S12, S13, S15, S18); the outcome is preliminary |

<span id="m15--tipichnye-oshibki"></span>

## Typical errors

| Error | Why it is an error |
|---|---|
| remove a candidate because one of N found it | on TASK 12 this would have lost 28 of the 48 groups that the checker recognised as right |
| count the core as checked | the core too may be a common error of one model (Kim et al. 2025); in the student studio the checker found no support for one link of the core out of ten |
| take an "average" field or the union of the participants of two runs | rule 5: no compromise is derived; a divergence is a question to the rules |
| build groups by a script from the words | rule 2: groups are built by the lead or a separate run by meaning; the script only counts |
| apply the thresholds 0.800 and 0.667 to the alpha of the runs | the thresholds were derived for human coders, and runs of one model are not "widely available coders" (Krippendorff 2004, pp. 3, 12) |

<span id="m15--chto-ne-dokazano-zapisano-do-proverki"></span>

## What is not proven (written down before testing)

| Question | Why it is open |
|---|---|
| whether the outcome is right | agreement between runs of one model speaks of reproducibility, not of correctness; a check of correctness requires a key or an outcome (TASK 17) |
| the threshold "more than half", the ceiling and the numbers of saturation | the owner's choice, not justified (decision 51); to be revised after the trial of TASK 17 |
| a checker of the same model | its errors may coincide with those of the runs; in the student studio it is stricter than the runs (it did not confirm one link of the core that both named), but who is right was not checked; by decision 51 a checker of another model is needed, there is none yet on the data available |
| saturation with runs of one model | new links may stop appearing before the materials are exhausted; Guest's thresholds are subjective in the authors' own words |

[Back to the contents](#top)

<span id="r4"></span>

## Edition R4 in the history of the method

<span id="r4--neksializm-r4-rabochaya"></span>

### Nexialism. R4, working

Stage of the document: a working method, an idea; 23. 11. 2026. The owner decides which edition is in force. Effectiveness has not been shown: R4 has not been tried on a single case (plan: `PLAN_ISPYTANI.md`). Where each element is from: `PUVOD.md`.

**What it is.** R4 helps a coordinator who does not have a specialist's knowledge in each field to prepare one decision: understand the causes, choose a move and plan its execution. The coordinator does not replace the specialist. The coordinator asks universal questions, finds who knows each link, and brings the answers into one picture. The outcome may also be the ordinary decision, or the conclusion "the method added nothing".

**Two terms not to be confused.**

| Term in use | What it means | Values |
|---|---|---|
| phase of a decision | in which part of the work on one decision we are now | I causes; II choice; III plan of execution of what was chosen |
| degree of development of a document | how ready the material under analysis is and what decision is being taken on it | an idea or a study work; a proposal for approval; a project for execution; a system in operation |

<span id="r4--0-pered-nachalom"></span>

## 0. Before the start

First what will later be used for comparison is written down; after the analysis begins these records are not changed.

| Record | What is in it |
|---|---|
| decision | what has to be decided, who decides, by what deadline, what powers they have |
| degree of development | if a document is being analysed: its degree of development and the decision being taken on it ("allow the next stage", "allocate money", "launch"). The owner of the material names it; if not named, ask, do not take the strictest one |
| ordinary decision | what an ordinary specialist, or I myself, would do now; a forecast with a number and a deadline if possible; the date of the record |
| phase | which phase we start from; if the causes have already been established and recorded, one may start from II |

Depth. The decision is reversible and inexpensive: the sheet is enough (`LIST.md`). An error is expensive, there are several sides or the material will be checked: all three phases are gone through. The system changes after each step: the work goes in circles (section 3).

<span id="r4--i-prichiny"></span>

## I. Causes

Phase I gives one exact description of the problem, its grounds and limits, and a question that will tell the versions apart.

1.  **Facts.** Each has a kind (measurement, record, model, assessment, norm, one person's testimony, plan, price), a source, a date and the conditions of obtaining it. An interpretation is written separately from the fact, with another possible interpretation beside it. Check whether several "confirmations" come from one source, and the denominator: what the number is compared with. If the key thing can be seen for yourself, go and look.
2.  **The chain.** Backwards from the goal: "if X, Y will change through mechanism M, given condition Z". For each link: what fact it rests on and **who knows it** (profession, body, practice). Mark the link that does not fit with the rest. Write out the words that the sides may understand differently, and how to check the meaning.
3.  **Norm and known solution (mandatory).** For each link on which the choice depends: is there a norm, requirement or known solution that already answers this question, and who knows it. The record: document and edition, clause, condition of application, what it requires or allows, parameter of the object. If there is no answer, the status: "not applicable", "not found in the sources checked (which)", "source unavailable", "ambiguous", "contradiction". The absence of a norm found neither permits nor forbids anything.
4.  **Versions.** For the link on which the choice rests, at least two explanations; what has already happened in favour of each; one observation that will tell them apart, its price and who can obtain it. If the conclusion rests on the absence of a signal, write down how to distinguish "no" from "not visible". Few events or a small effect: mark this and call someone who has command of the rules of evidence.

If there is no distinguishing observation in time, one may move on to II, stating under which version each option makes sense.

<span id="r4--ii-vybor"></span>

## II. Choice

Phase II gives a comparison of the options, a preference with the conditions under which it changes, and the one who made the choice.

1.  **Options.** Keep things as they are; the ordinary decision; a solution from a norm or a known solution (with its origin); an option from another practice: name the function needed without a ready means and find a process that already performs it; a new combination of measures. An idea may come from anywhere; only what is confirmed counts as known.
2.  **Profile of an option.** Result; full cost, including restoration after success; who gains and who loses (who decides, who pays, who will see the consequences: as needed); feasibility and who is entitled to do it; reversibility; stability against an error in the explanation; what new conflict the option creates.
3.  **A move under all versions.** Two lists: measures reasonable under any version from I, and measures that depend on the version (stating which result of the distinguishing observation switches them on). What is reversible and keeps a way out goes first.
4.  **Threshold of a change of choice.** If the choice depends on a number or an assumption: name it, its range and ground, compare the options at an ordinary and an unfavourable value, find the value at which the choice changes. The tool is chosen by the question and the data; the record: name and source, question, inputs and assumptions, result, what the tool does not establish.
5.  **Outcome.** One of five: act; a small reversible trial; obtain something specific that is missing (what and from whom); keep the ordinary decision; stop. Write down who chose and in what capacity: the author's recommendation, the client's approval or permission to execute; and what changed against the ordinary decision (or "nothing").

<span id="r4--iii-plan-vypolneniya-vybrannogo"></span>

## III. Plan of execution of what was chosen

Phase III gives a feasible plan whose depth matches the powers and the degree of development of the document. For a study work a conditional route and the nearest checks are enough; an approved project needs people, approvals, a price, dates.

| What to write down before the launch | Why |
|---|---|
| who does each step; which action is the hardest if people are in a hurry or afraid | a plan must not rest on people being free of error |
| who will stop it and by what sign; what limiter is in place before the start | stopping is decided in advance, not in a crisis |
| how the one at whom the action is directed will respond | the other side's response changes the result |
| forecast, deadline, sign of error, condition for stopping | something to compare with later |
| what has been checked, what we persuade with, who is entitled to decide | proving, persuading and obtaining the power are three different results |

After the deadline: the observation next to the forecast. A divergence is acknowledged and recorded together with the premise that did not hold; a plan is withdrawn by a record, not silently. New data about the cause: return to I. The conditions of the preference have changed: to II. The sense of the decision has been kept, execution failed: correct III. If the system changes after each step, three questions before a new circle: did the last circle give new knowledge or a measurement; have the participants adapted; has the measurement of the effect of the step already taken ended (if not, wait for it first). The decision about a new circle is taken with its price in mind.

<span id="r4--kto-reshaet-kto-platit-kto-vidit"></span>

## Who decides, who pays, who sees

A mandatory question of the sheet (8a), by the owner's decision of 23. 11. 2026. It answers not "which decision is right" but "will it reach execution": if one decides, another pays and a third sees the consequences, a decision often stops between them. Write down the three by the names of their roles and mark who can stop the matter. The marks "does not bear" and "does not see" from v0.5 (M14) were not carried over to R4: they remain an untested candidate.

<span id="r4--karty"></span>

## Maps

Maps are needed (the owner's decision of 23. 11. 2026) and remain an optional tool. Each is tied to a phase: the reverse wheel of conditions to phase I (from the problem to what reproduces it), the futures wheel to phase II (from an option to its consequences in order, without a tie to years), the map of links to the coordinator's overall picture (what concerns whom and who knows it). Forms and descriptions: the table in `LIST.md`. A map is not a forecast: it shows what may be linked with what, and each spoke stays a guess until it is recorded as a link with a source. The usefulness of the maps has not been tested separately.

<span id="r4--kogda-zvat-specialista-ili-normu"></span>

## When to call a specialist or a norm

Call when a link rests on something the coordinator does not have; the signs below were derived from episodes of the novel in retellings and from the needs of the tasks (`N.md`, 1.2).

| Sign | Whom or what |
|---|---|
| a link rests on a measurement, instrument, skill or knowledge that is missing | a specialist in this field |
| a link may have a norm, a requirement or a known solution | the norm and someone who knows how it is applied (mandatory question I.3) |
| the meaning of a word or a piece of evidence is set by a profession or a norm | a specialist or the text of the norm |
| few events or a small effect; the difference may be a measurement error | someone who has command of the rules of evidence |
| the coordinator is part of the measurement, their judgement may be distorted | a second person with the right to interrupt |
| a move requires actions of people under load | those who will carry it out, before the decision |
| there is no move reasonable under all versions; people or powers are affected | the owner of the decision |

If one specialist holds all the links, the work is handed over to them, and this is an acceptable outcome.

<span id="r4--kogda-ostanovitsya"></span>

## When to stop

Stopping is determined by whether the next piece of information changes the next move, not by knowledge being exhausted.

| Condition | What is handed in |
|---|---|
| the move does not change under any plausible version | the move, the versions, the records |
| a distinguishing observation is unavailable in time | "the data are insufficient: what is needed is …" or a conditional decision and a sign for revision |
| a norm or one specialist settles the question | a handover to them together with the records of I |
| the plan works only if people make no errors, or nobody can stop it | do not start, redo III |
| a move is possible only by influencing people without their consent or by deciding for the owner | a stop, the question returns to the owner of the decision |

<span id="r4--pravila-na-vseh-fazah"></span>

## Rules in all the phases

| Rule | Explanation of the rule |
|---|---|
| observation separate from explanation | each statement has a kind and a source |
| a change of a decision does not equal an improvement | an improvement is shown only by observation after the action |
| a successful move does not confirm the whole version | knowledge obtained after the action is not written into the initial data after the fact |
| a conclusion must be checkable by others | the coordinator's confidence does not replace a check available to someone who doubts |
| no hidden influence | the accelerated learning, hypnosis and influence on people from the novel are not part of the method |

<span id="r4--dlya-togo-kto-proveryaet-chuzhoj-dokument"></span>

## For someone checking another person's document

The first line of the assignment gives the degree of development of the document and the decision being taken on it; without this the assignment is incomplete. Each remark names the evidence and the decision it can change. A remark has one of three fates: "now" (changes a decision of this degree of development, a number or an answer), "for the next stage" (right, but the decision now does not depend on it), "minor". The importance of a remark is set by the owner, not by a judge model.

<span id="r4--roli"></span>

## Roles

The coordinator keeps the overall picture: reconciles words, units, dates and constraints and analyses where the conclusions of different fields collide. Subject questions (norms, mechanism, options and analogues, calculation, participants, critique) are passed to specialists or agents with a specific question and context. The origin of each conclusion is visible: an external fact or norm, a person's proposal (who and when), an agent's proposal, a calculation, the coordinator's conclusion. Agreement of several agents of one model does not confirm a fact.

<span id="r4--chego-r4-ne-utverzhdaet"></span>

## What R4 does not claim

That it is better than an ordinary good analysis; that its questions find the necessary norms more often; that the success of the novel's hero confirms anything. The novel gave the name and the material for the techniques, while the techniques themselves were derived from retellings of the book (`REPORT.md`, section 4).

[Back to the contents](#top)

<span id="svod"></span>
