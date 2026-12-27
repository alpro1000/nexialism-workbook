# The method: phases 0, I, II, III and the general rules

**When to open.** A worksheet question is unclear; you need the full procedure of the phases, or the rules for calling in a specialist, stopping and calculating.

The workbook was measured in versions v0.5 to v2.6.18; the comparisons showed no advantage over ordinary analysis.

---

# The workbook. Method

The original section was prepared as a *návrh* (proposal) for a single edition on 24 November 2026. Its basis is `docs/r4/R4.md`; the findings of 24 November 2026 were added (decisions 72–75 and the conclusion from the analysis of omissions). Concepts: `TEORIE.md`. In this edition use [the worksheet of v2.6.11](LIST.md#workbook). Instruments and forms: [instruments](NASTROJE.md).

The work goes through three phases: I causes, II choice, III plan of execution. Before them comes a single “before” entry, and after them a check against it.

<span id="phase-0"></span>

## 0. Before you start

For the work you have been given, write its conditions and the evidence you expect into the [gates of the assignment](vetve/vorota.md#gate-input). Tell the owner's conditions apart from the coordinator's working clarifications. New knowledge may change the statement of the problem. When you revise it, keep the original wording and the ground for the revision.

First write down what will be used for comparison later; once the analysis has begun, these entries do not change.

| Entry | What it contains |
|---|---|
| what is needed (the owner's word, 24 November 2026) | explain, break down, predict or decide; the worksheet questions, the form and the measure of the outcome depend on it (the fork table in [the worksheet](LIST.md)) |
| what is being assessed | a project or an idea, a political situation or an economic effect |
| decision | what to decide, who decides, by when, and what authority they have |
| stage | A document: a concept or a study work / a proposal for approval / a project for execution / a system in operation (`docs/NAVRH_stadie_a_rozhodnuti.md`). A situation: before the decision / the decision has been made / it is being carried out / the outcome is visible (proposal, TASK 33). The owner of the material names the stage; if they have not, ask |
| usual decision | what an ordinary specialist would do, or I myself, right now; a forecast with a number and a deadline if possible; the date |
| phase | which phase we start from; if the causes are already established and written down, you may start from II |

Depth depends on the goal of the current stage and the cost of a mistake. The decision is reversible and cheap: the worksheet is enough. A mistake is costly, there are several sides or the material will be checked: go through all three phases. The system changes after every step: work in cycles (section III).

<span id="purpose-depth"></span>

### The task of the project sets the depth of the search

One and the same failure raises different questions before the event, at the moment of failure and during an investigation. At the start of a cycle write down which decision is needed at this stage and what will be a sufficient ground for it. If the project has several goals, each may have its own depth.

| Goal | How far to go and what to present |
|---|---|
| Establish the cause | Go as far as the observation that tells the possible explanations apart. For a hidden defect compare the trace on the specimen, the history of its manufacture and its behaviour under load. If the trace is compatible with several causes, keep the versions and name the missing evidence. |
| Prevent a repeat | Go back from the failure to the stage where the cause can be removed or the specific defect can be held before it is passed on. At the entry to the next stage state what the receiving side checks, under what conditions the defect will show itself, what the acceptance criterion is, and what to do if there is a deviation or an unclear result. If the available incoming inspection misses the defect, move the check back to manufacture or order a test in a regime where the defect will show. State which branch this blocks and what risk remains. |
| Act in time when a failure occurs | Go as far as a sign you can observe, an action you can carry out and the last moment when it can still be started. If the cause is unknown, check whether detection and the reserve will still be there. If there is no time to clear things up, record an action that is acceptable under the remaining versions, or write that no such move has been found yet. |

In Czech, *preventivní opatření* means “preventive measure” and *vstupní kontrola* means “incoming inspection”. If a hidden cavity in a part shows itself only under load, then before assembly you need a way to test the part in that regime and a criterion for accepting it. Rejecting the part protects the next stage. To prevent the cavity from forming, you change the operation where it arises.

<span id="phase-1"></span>

## I. Causes

Take from B1 one [boundary with an open question](LIST.md#split264). Compare the conditions on both sides of it. If the explanations lead to different actions, bring the checked M04 answer back to the same boundary.

Phase I gives one precise description of the problem, its grounds and the question that will tell the versions apart.

1.  **The first pass of 1a restores the course of the situation and marks the gap. The second pass, after the facts and versions, determines the fields that matter before questions for specialists are chosen.** Which fields of knowledge does the event touch, and whom from each shall I ask? Write down all the fields and not only the one the event points to directly: what the object is made of, how the place is arranged, how the record is kept, who counts the money. The rule of order (mandatory, the owner's word of 24 November 2026): mark the fields without which the event cannot be explained; first put one question to each marked field, and only then a second one to the same field; do not postpone a marked field, and if there are fewer questions than fields, write down which one you left and why. Within a field ask first about the trace of this event (what is seen, recorded or measured here), and then “does this happen at all” (proposal, TASK 33, a guess from the analysis `zamery/z1/ROZBOR_v1.md`). The answers have come but the information is not enough: a second round of questions is allowed (the owner's word, 24 November 2026); the limit of “one round” was a condition of the trial in TASK 28 and not a rule of the method.

    When the first way has given enough grounds for the nearest decision, record the result. If another way is needed, state the remaining question and how the answer will affect the action. The reliability of the first result may itself be such a question. An observation already recorded can be used by reference.

    <span class="small">To test independent choice, the organiser first collects the original decision under item 1, and then separately hands out the conditions of the problem and the [three questions from item 1a](LIST.md#method-choice). The first entry is saved before the full workbook, examples from the field and the names of instruments are handed out. A clarification made after a hint is written down separately.</span>

2.  **Facts.** Each has a kind (measurement, record, model, estimate, standard, one person's words, plan, price), a source, a date and conditions. The interpretation is written separately, with another possible interpretation beside it. Check whether all the “confirmations” come from one source and what the number is being compared with.

3.  **The chain.** From the goal backwards: “if X, then through mechanism M, Y will change, given condition Z”. For each link: which fact it stands on and who knows it. Mark the link that does not agree with the rest. List the words that the sides may understand differently.

4.  **The standard and the known solution (mandatory).** For every link on which the choice depends: is there a standard or a known solution, and who knows it? The entry: document and edition, clause, condition of application, what it requires. If there is no answer, give the status: “not applicable”, “not found in the sources checked (which)”, “source not available”, “ambiguous”, “contradiction”. Not finding a standard neither permits nor forbids anything.

5.  **Versions.** For the link on which the choice rests, at least two explanations, and one of them is “nobody”: a breakdown, nature, a counting error, with its own trace that will confirm it (proposal, TASK 33, a guess); what already speaks for each; one observation that will tell them apart, its cost and who can obtain it. If the conclusion rests on the absence of a signal, write down how to tell “no” from “not visible”. If there are few events or the effect is small, call in someone who commands the rules of evidence.

If the distinguishing observation cannot be had in time, you may move to II, stating under which version each option makes sense.

<span id="phase-2"></span>

## II. Choice

After the preliminary comparison and before the plan of implementation, apply the [conditional question C2](vetve/V2_otvetny_hod.md#response265). Pass the indicator and the revision threshold on to phase III.

For each measure state the number of the B1 boundary and the condition the measure will change. Check also what changes for participants on the neighbouring sections.

A completed nested cycle, van Vogt's anti-acceleration, is kept in the repository: `docs/pripady/vogt-plot/Space_Beagle.html` (in Russian).

Phase II gives a comparison of options, a choice with the conditions under which it changes, and the name of whoever made it.

1.  **Options.** Leave it as it is; the usual solution; the solution from a standard; an option from another practice (name the function needed and find a process that already performs it); a new combination of measures. An idea may come from anywhere; only what has been confirmed counts as known.

2.  **Profile of an option.** The result; the full cost, including restoration; who gains and who loses; who has the right to do it; can it be undone; will it survive an error in the explanation; what new conflict it creates. A check by four sides: which side the option concerns and which has not been examined.

3.  **The move under all versions.** Two lists: measures that are sensible under any version, and measures triggered by the result of the distinguishing observation. What is reversible comes first.

4.  **The threshold at which the choice changes.** If the choice depends on a number or an assumption, name it and find the value at which the choice changes. The calculating instrument is chosen by the question and the data ([instruments](NASTROJE.md), section 4); the entry gives its name, the question, the inputs, the result and what the instrument does not establish.

5.  **The outcome.** Before the outcome it is mandatory to state what I do not know, which single question will clear it up and whom to ask (worksheet question 7a, the owner's word of 24 November 2026). One of five: act; a small reversible trial; “I do not know, I will ask …” (what and whom; an acceptable outcome, better than an invented answer); keep the usual solution; stop. Write down who chose and in what capacity (recommendation, approval, permission) and what has changed against the usual solution (“nothing” is allowed).

6.  **Who decides, who pays, who sees (mandatory).** This question does not ask “which decision is right”; it asks “will the decision reach execution”. Write down the three by their roles and mark who can stop the matter. This is a worksheet question and not the essence of the method (decision 69). Marking for each link: [instruments](NASTROJE.md), section 3.

<span id="phase-3"></span>

## III. Plan of execution

For an open C2 state who will notice the signal, until when the step can still be changed and what to do when the threshold is crossed. After the action write down the observation and, separately, how far the supposed cause has been confirmed.

For a significant transition state who will check, when and by what observation, that the condition still holds at the moment of action. If the authority is missing, record a plan for the check in the next cycle.

Phase III gives a plan that can be carried out; its depth matches the authority and the degree to which the document has been worked out.

| What to write down before the launch | Why |
|---|---|
| who does each step; what is hardest if people are in a hurry or afraid | the plan must not rest on people making no mistakes |
| who will stop it and by what sign | stopping is decided in advance and not in a crisis |
| how the one the action is aimed at will reply | the reply of the other side changes the result |
| the forecast, the deadline, the sign of error | what to compare with later |
| what has been checked, how we persuade, who has the right to decide | to prove, to persuade and to obtain authority are three different results |

After the deadline the observation is placed next to the forecast. A discrepancy is written down together with the premise that did not hold. New data about the cause: return to I. The conditions of the choice have changed: to II. Execution failed: correct III. Before a new cycle, ask three questions: did the last cycle give new knowledge; have the participants adapted; has the measurement of the effect of the step already taken been completed.

<span id="when-to-call"></span>

## When to call in a specialist or a standard

Call when a link rests on something the coordinator does not have.

| Sign | Whom or what |
|---|---|
| the link rests on a measurement, a device, a skill or knowledge that is missing | a specialist in that field |
| the link may have a standard or a known solution | the standard and someone who knows how it is applied |
| the meaning of a word or a piece of evidence is set by a profession or a standard | a specialist or the text of the standard |
| few events or a small effect | someone who commands the rules of evidence |
| the coordinator is part of the measurement | a second person with the right to interrupt |
| the move requires people to act under load | those who will carry it out, before the decision |
| there is no move that is sensible under all versions; people or authority are affected | the owner of the decision |

If one specialist holds all the links, the work is handed to them, and that is an acceptable outcome.

<span id="when-to-stop"></span>

## When to stop

Follow one more link if it will suggest a different check, help to tell the explanations apart or change the nearest action. If several versions give the same observable failure and require the same nearest action, they may be merged for this cycle. Return to them separately if the investigation needs different evidence or prevention needs different measures.

In the baseball example, to accept a batch it is enough to reach the sign by which a defective ball can be held back. To find out why the defect arose at the factory, you will need information about a specific operation. Judge each earlier link by [the goal of this work](#purpose-depth).

| Condition | What is handed over |
|---|---|
| the move does not change under any plausible version | the move, the versions, the entries |
| the distinguishing observation cannot be had in time | “not enough data: we need …”, or a conditional decision and the sign for revising it |
| the question is decided by a standard or by one specialist | a handover to them together with the entries of phase I |
| the plan works only if people make no mistakes, or nobody can stop it | do not begin; redo III |
| the move is possible only by influencing people without their consent or by deciding for the owner | a stop; the question goes back to the owner of the decision |

<span id="when-to-calculate"></span>

## When to calculate and how to check a calculation

It is worth calculating when the answer to question 7 or 10 rests on a number that can be obtained from known inputs more cheaply than by waiting for a specialist; write the calculation down using the [form of calculation](vetve/forma_vypoctu.md). Do not calculate if the number is set by a standard (take the standard) or if all the inputs are assumptions: in that case show how the result depends on each of them.

| Check | What it catches |
|---|---|
| comparison with a known case: a published number from a past event or a reference solution | a model that is right inside itself but not about this world |
| the same result by another route: a formula, a second solver, an exhaustive search | an error in the code |
| the check fails on a planted error | a check that checks nothing (general rules, 25) |
| the spread of each assumption and the strongest variable | a date or threshold that rests on one chosen number |
| the numbers in the text are compared by code with the output of the calculation | a typing error and a number that was not recalculated (general rules, 7 and 10) |

An example: one question from the owner, about a flight to Mars, of 24 November 2026 was analysed by two agents of the same model, one with the workbook (`docs/pripady/mars-tetrad/`, PR 98) and one without it (`docs/pripady/mars-volne/`, PR 97). The data on the free analysis come from its README and tables and were not rechecked, except for one number.

| Check | With the workbook | Without the workbook |
|---|---|---|
| known case | the launch dates of three probes fall within the model's windows; the number was not compared | the launch energy of Perseverance, 14.46 against 14.49 km²/s² according to ULA; mission duration against NASA's reference architecture DRA 5.0 |
| by another route | Hohmann transfer, integration of one transfer | 500 random problems with a second solver; a formula for the trials using the Monte Carlo method |
| planted error | yes | yes, eight checks |
| spread of assumptions | a table by reliability and number of landings per window; the strongest variable is not named | a table by first window, number of steps and probability that a step succeeds; dates with probability 50, 90 and 99% |
| numbers in the text checked by code | 22 numbers | numbers with a tag |

The free analysis compared itself with a published number and showed the date as a distribution and not as a single lower bound. The workbook did not ask for this: it had the threshold at which the choice changes (question 7, step II.4 with an entry for the inputs, the result and what the calculation does not establish) and the forecast (question 10), but neither a comparison with a known case nor a search for the strongest variable. An independent comparison of one number: the launch energy of Perseverance in the model of the workbook analysis is 14.39 km²/s², so the two calculations and the published value differ by less than 1%. This is one case and one model: it does not show that the form of calculation improves an analysis (`TEORIE.md`, statement 7).

<span id="rules-all-phases"></span>

## Rules for all phases

| Rule | Explanation |
|---|---|
| depth of the search | State the [goal of this stage](#purpose-depth). Stop when the next link no longer changes the check, the telling apart of versions or the action. |
| an observation leads to an action | If the answer still says “monitor”, “keep track of” or “provide a reserve”, finish the sentence. <span id="action-template">On such an observation we will do \_\_\_ while \_\_\_ is still possible.</span> If the boundary is unknown, state what information it lacks and until when it can still be obtained. |
| observation apart from explanation | every statement has a kind and a source |
| a change in the decision is not the same as an improvement | only observation after the action shows an improvement |
| a successful move does not confirm the whole version | knowledge gained after the action is not written in retrospectively |
| others must be able to check the conclusion | the coordinator's confidence does not replace a check |
| no covert influence | The techniques for influencing people that appear in the novel are not part of the method. Deception and silence are examined by cases A–E in [dark techniques](vetve/sopernik/TEMNYE_PRIEMY.md); the agent does not itself use techniques against people; it proposes a ruse within the rules of a contest, and supporting information, for a person to approve; it names moves outside the rules, deceiving people for gain and a broken promise to those who gave the authority, and stops |

<span id="forms-of-display"></span>

## Forms of display

A form is used when it is easier to see the chain than to describe it; it is chosen by the question ([instruments](NASTROJE.md), section 2). There are eight forms, and the bow-tie among them is a candidate. In the map of links the W / P / A rings are mandatory. Above any form write three lines in words: what we are deciding, what matters most, what to do first. A line on a form remains a guess until it is written down as a link with a source.

<span id="for-the-checker"></span>

## For someone checking another person's document

To accept a piece of work, go through the [reverse check](vetve/vorota.md#gate-review). First check that the conditions of the current stage are covered, then trace every main conclusion to its evidence. An important finding outside the assignment can be passed on separately with its possible consequence.

The first line of the assignment states how far the document has been worked out and which decision will be made on it. Every remark names the evidence and the decision it could change. A remark has one of three fates: “now”, “for the next stage”, “minor”. The owner and not a judging model sets the importance of a remark.
