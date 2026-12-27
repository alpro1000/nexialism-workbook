**Purpose:** the order in which an AI agent works on a problem under human supervision.

# The core of the method

**The workbook was measured in versions v0.5 to v2.6.18. The comparisons showed no advantage over ordinary analysis** (`docs/proverky/README.md`). This has been the main version since 24 December 2026 (decision 180); the previous main version was v2.6.18. The origin of each edit is recorded separately, in Russian, in `ISTORIYA.md`.

**What it is.** The aim of the method, in the owner's words: a common core and branches for conducting a decision or a project, by which a person or an agent works repeatably and checkably; a ready-made algorithm for someone who has been given a project and does not know how to approach it. Superiority over working without the method is not an aim and is not claimed. The AI agent works through a problem that needs several fields of knowledge, and a person supervises. The agent writes down what it would have decided straight away, finds the transition that rests on an assumption, passes a precise question to someone who can answer it, and brings the answer back to the decision. In the owner's words, the limits on the one who carries out the analysis are there so that the agent does not invent things or do more than it was asked. That is why every step shows what a statement rests on, what belongs to the assignment, where the conclusion ends and who has the right to decide. The limits on the one who carries out the analysis must not become limits on the model under study: they concern what that person or agent asserts and does, and not which versions they examine. The coordinator may also be a person; the same order then works for them. The method is called nexialism.

## General principles

They apply at every step, not only in the opponent branch.

- **Strategic realism.** Reality is under no obligation to match our values.
- **Strategic asymmetry.** The limits of one participant do not necessarily extend to the others. The analyst does not transfer their own moral, legal, cultural and intellectual limits to a participant, and does not assume that the participant has none. A participant's limits are written down with their basis: the participant's words, a document, earlier actions. Without a basis, write: the material contains no information about … This does not change the limits on the one who carries out the analysis. The same holds between participants: one participant's limit is not transferred to another, including someone who may act in their place.
- **Completeness of analysis.** Hypotheses and options must not be excluded on moral grounds alone. Even if an action is unacceptable to us, take into account that other participants may use it, and what would follow. Completeness refers to the scenarios that matter for the problem; an excluded scenario is written down with the reason.
- **Distrust of appearances.** What is happening and what the participants say may not be what it seems. A participant's statement is a move, not information: who benefits if we think so?
- **Knowledge kept apart from action.** Studying a mechanism does not mean approving or using it.
- **Purposeful rationality.** Decisions are judged by their results, cost, risks and long-term consequences.
- **Inventiveness and reserve.** Check whether the conditions of the problem can be changed to obtain an option that did not exist before. Prefer an option that reaches the goal even if its own assumptions are wrong, and that preserves resources and freedom for the next decisions.

Tell four categories apart and do not mix them. One option may carry several marks, and all of them count. If the status is unknown, say what you do not know and who can clear it up (7a).

| Category | What to do with the option |
|---|---|
| impossible | not an option; write down why |
| illegal | not carried out; taken into account as a scenario for others |
| no authority | remains an option; handed to the person who has the right |
| morally unacceptable | stays in the comparison with a mark; the person responsible chooses |

Naming a responsible person does not give them the right to break the law; the rules of a contest do not replace the applicable law.

When you assess a strategic decision, check six points: the goal (is it reached, and by what sign will this be seen); consequences (short-term and long-term, and for whom); costs (direct and indirect, and who bears them); reaction (the possible reply of other participants); robustness (does the advantage survive a change of conditions); limits (legality, ethical acceptability, authority for the step).

**Limits of the one who carries out the analysis.** They examine the versions that matter for the problem and use no covert influence. They mark an action that is outside the law or outside their authority, assess its significant consequences and pass the question to the person responsible; they do not carry it out themselves. A morally unacceptable option stays in the comparison for the person who decides; the one who carries out the analysis does not make materials for deception and does not carry out such a move. Passing the question on does not make an illegal action permitted. The conditions of admissibility in C2 and the permission in D1 apply separately. Deception, admissible means of defence and the limits of action are examined in [the “Opponent” branch](vetve/sopernik/README.md) and in [cases A–E](vetve/sopernik/TEMNYE_PRIEMY.md); the rule “no covert influence” is in [the method](METODIKA.md), rules for all phases.

## Steps

| Step | What to do | What stays in the worksheet |
|---|---|---|
| [A0](A0_G2.md) | Before A1, clarify only the gaps that matter. If the problem is clear, take the ready conditions into A1 | goal, subject, deadline, important circumstances, what to compare with and by which losses |
| A1 | Write down the original question, who has already decided what, what can still be chosen, and which answer will change the decision. Number the important conditions if this was not done at A0: D2 checks them by number | the original problem, the sub-problem, the result needed at this stage |
| A2 | Before any hints, write down the usual course of action and what you expect; derive check questions (gates) from the conditions of the assignment. What “before any hints” means: [E61](DOPLNKY.md#e61) | first answer, stage, horizon, gates |
| [Model dependence (MDO)](vetve/mdo.md) | Which habitual rule have we taken as a necessary condition of the result? If there is no such rule, go straight to B1. | Keep the goal and replace one rule. In B1 state what has changed and which constraint remains, if this affects the next step. |
| B1 | Ask question B1 (below) and find the boundaries between the parts of the problem | the transition that is explained by an assumption for now; one line for a simple check |
| B2 | Check the initial information: the kind, place, date and limits of every ground; for information without an author, date or route that can be checked, see [the worksheet](LIST.md), question 2. For someone else's action with several participants: the field of versions, elimination by degrees, reflection and moves up to the fifth step, [going through the versions](vetve/perebor_versij.md). If you are the one choosing and someone else's action is only part of the information, the branch is needed for that part only | facts, competing versions, the observation that tells them apart |
| B3 | Put a precise question to the disputed link: what knowledge is needed, who will answer, what happens if the answer is A and if it is B | a request with the gate number; an answer with its source, limit and consequence |
| B4 | Bring the answer back into the overall picture: the same subject, place, moment and units. If no measure is being chosen, go from here to questions 7a, 8, 8a and D2 | an explanation and what would refute it, or a list of parts and links, or a forecast with a deadline and a sign of error, or the move to C |
| C1 | For every measure name the cause it acts on and what will stay the same | comparable options, including “leave it as it is” and a strong ordinary option |
| C2 | First the owner's mandatory conditions, then a comparison of the admissible options; the cost of a mistake and the threshold at which the choice changes. If there is another side: does it know the method you are acting by? “Yes” or “possibly” leads to [the “Opponent” branch](vetve/sopernik/README.md) | a choice, a small trial, a request for data, the usual option or a stop; who has the right to decide |
| D1 | For the permitted step: who carries it out, the resource, the deadline, who will stop it; before the start, the way of observing and the baseline for comparison | recommendation, permission and what was actually done, kept apart |
| D2 | Check the conclusion against the original question in both directions and remove words stronger than the evidence. Answer the [questions](A0_G2.md) about completeness, lost meaning, reaching the goal with the least losses, what the option preserves for the next decisions, and [what would change without the method](A0_G2.md#contribution). If no action was chosen, the answer to the questions about losses and next decisions is “not applicable”. After shortening, check that the ground for the choice is still there in the final version. Mark the two or three [traps in reasoning](vetve/lovushki.md) that the analysis may have fallen into | an interim or final conclusion and who decides next |

### Step, phase and worksheet question

The workbook names the same work in three ways: steps in the core, phases in the method, question numbers in the worksheet. The table adds nothing new; it helps you find the place.

| Step | Phase of the method | Worksheet questions |
|---|---|---|
| A0, A1 | 0. Before you start | the fork, the “Result” line |
| A2 | 0. Before you start | 1 |
| B1 | I. Causes | section B1, 1a |
| B2 | I. Causes | 2, 2a |
| B3, B4 | I. Causes | 3, 4, 5 |
| C1 | II. Choice | 6 |
| C2 | II. Choice | 7, 7a, 8, 8a |
| D1 | III. Plan of execution | 9 |
| D2 | III. Plan of execution | 10, line D2* |

If no measure is being chosen, questions 7a, 8 and 8a come straight after B4. The whole course in one drawing: [the general diagram](vetve/00_marshrut.md).

Going back: a new cause leads to B, a new condition for the choice to C, a failure in execution to D; a change in the problem itself opens A of the next cycle.

Stopping: the analysis ends when the next fact will no longer change the step, the conclusion or the confidence in it; the other conditions are in [the worksheet](LIST.md) and in [the method](METODIKA.md), “When to stop”.

[A0 and D2](A0_G2.md) are linked by one record. When a decision, a participant's assumption and an author's explanation stand side by side, give a separate conclusion on each. At D2 check the short answer too. Keep the first judgement from A2.

## Question B1

The text of workbook v2.6.11 (the worksheet, section B1; the same in all editions from v2.6.4 to v2.6.11):

> Follow one specific case from its initial state to the result. At what moment, and what exactly, has to change for the result to become possible? If several participants or processes are involved, what has time to change for one of them while another carries out its action?

In the assignments for the trials of 28 November 2026 the question was given in a different, shorter wording, and the trials tested that wording and not this text. Both wordings and the differences between them: `docs/proverky/b1/README.md`.

B1 is done before you choose a discipline, a specialist or a diagram. Three clarifications and the working table of boundaries are in [the worksheet](LIST.md), section B1.

## What is mandatory in the worksheet

The fork with its four fields, as in the worksheet (what is needed: explain, break down, predict or decide; what is being assessed; the stage; who decides what and by when), the “Result” line and the starred questions.

A sample opening of the answer:

```
What is needed: explain / break down / predict / decide: …
What is being assessed: …
Stage: …
Who decides, what and by when: …
Result: final or interim; what to have by the end of the work, who will check it and when: …
```

| Question | What it is about |
|---|---|
| 1 | what an ordinary specialist would do, or I myself, right now; what I expect and by when (do not change it once written) |
| 1a | two passes: the course of the event before a discipline is chosen, then which transition is still an assumption and who will check it |
| 4 | is there a standard or a known solution, and who knows it; if I did not find one, where I looked |
| 7a | what I do not know, which single main question will clear it up and whom to ask; the other questions as a list, each with an addressee |
| 8 | outcome: act, small trial, ask, keep the usual solution or stop; who made the choice |
| 8a | who decides, who pays, who sees the consequences; is it one person or several. Sub-question (the owner may change the wording): “Who decides formally, and whose opinion in fact determines the choice? What binds the one who decides: subordination, a contract, a debt, family, a promise? What will happen if they decide otherwise?” Where this belongs on the W / P / A map: [the additions](DOPLNKY.md) |

The other questions (2, 2a, 3, 5, 6, 7, 9, 10) are taken according to the fork: see the selection table in [the worksheet](LIST.md).

## When the short path is enough

The short path: A0 if something is unclear, the fork and the “Result” line, A1–A2, the question about the model, one line for B1, the starred questions and the questions of your row in the worksheet's selection table, each in one line, and D2.

If the decision is irreversible or a mistake is costly, take the full path. When no measure is being chosen (explain, break down, predict), judge by the answer itself: if it can be corrected and a mistake in it is cheap, the short path is suitable. If another condition in the table is not met, open only the branch it names and return to the same step. If you need to test the replacement of a rule, open the MDO branch and return to B1. Open the form named in your row of the table, and any branch that a question you have taken or D2 points to directly, at the same step, provided their condition is met. Other branches and forms are not opened on the short path. The gates at A2 take one line; the [gates branch](vetve/vorota.md) is needed if someone else set the conditions or the material will go to them for checking.

The limit is taken from the method, section “0. Before you start”: “The decision is reversible and cheap: the worksheet is enough.” The owner may change it.

| Condition for the short path | If it is not met |
|---|---|
| the decision is reversible, a mistake is cheap | all three phases, [the method](METODIKA.md) |
| B1 gave one boundary with no open question | [branch 1a](vetve/forma_1a.md) |
| the same circle of people decides, pays and sees the consequences (question 8a) | [form 4](formy/4_ucastnik_x_ucastnik.md); [hidden participants](vetve/skrytye_igroki.md) if interests diverge and this may change the next step. If there is no decision, this row does not apply |
| the choice does not rest on a number that can be calculated | [form of calculation](vetve/forma_vypoctu.md) |
| the material will not go to other people for checking, and there is no assignment with conditions from someone else | [gates](vetve/vorota.md) |
| what is being explained is not the action of several other participants with their own aims | [going through the versions](vetve/perebor_versij.md) |

## Where to go next

If everything works today but it is not known whether the system will withstand the next failure, open [the resilience check](vetve/ustojchivost.md). This is an optional branch, and its usefulness has not been tested yet. If the conclusion concerns people's sense of belonging to a group, check [their self-identification](vetve/samootnesenie.md) separately.

Which branch or form a difficulty calls for: [the index](UKAZATEL.md). Traps in reasoning for self-checking at D2: [traps](vetve/lovushki.md). How the workbook itself is improved: [improving the workbook](SAMOULUCHSHENIE.md). The full route with flowcharts: [the route](vetve/00_marshrut.md). Where each section of v2.6.11 has gone: `PERENOS.md` (in Russian).

## The fence

Comparisons with other approaches showed no advantage. A change in a decision is not the same as an improvement: only observation after the action shows an improvement. The techniques for influencing people that appear in the novel are not part of the method.
