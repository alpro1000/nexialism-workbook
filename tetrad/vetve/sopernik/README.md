# Branch: an opponent with the same method

**When to open.** At question 8a or at step C2 the answer to “does the other side know the method I am acting by?” is “yes” or “possibly”.

The branch is put together from four theories and the OODA loop, using primary sources. Its rule: if the opponent knows my method, choose a move that withstands disclosure, check incoming grounds for planting, follow the chain to the fifth step, and tell a ruse within the rules of a contest from deception outside them.

**Not tested on cases.** The workbook was measured in versions v0.5 to v2.6.18; the comparisons showed no advantage over ordinary analysis. Statuses: **src.** from a primary source that was read, **own** our own development, **assum.** an assumption. Sources: [list of sources](ZDROJE.md).

## 1. Entry

> Does the other side know the method I am acting by?

| Answer | What next |
|---|---|
| no, and it cannot find out | the branch is not needed; the usual [branch C2](../V2_otvetny_hod.md) |
| yes or possibly: the method is published, the same consultant or agent, the same template, the opponent has seen earlier analyses | section 2 |
| I do not know, and the decision depends on it | question 7a: who might know; until there is an answer treat it as “possibly” (own) |

When to ask the question: [E11](../../DOPLNKY.md#e11) (decision 128: the condition is kept in one place).

## 2. Which sheet to open

The sheets do not exclude one another. Sheet T2 (reflexive control) is always opened when the opponent knows the method: knowing my method lets them select the information from which I will myself derive the choice they need (own, from the definition of reflexive control, sheet T2).

| No. | Question, in order | If “yes” | Why |
|---|---|---|---|
| 1 | Can the opponent influence which information and grounds reach me or the one who decides? | T2 is mandatory: recognition and defence | reflexive control acts through the grounds of the one who decides (src., sheet T2) |
| 2 | Are the interests directly opposed, and does the predictability of my move by itself give the opponent a gain? | T3, mixed strategies | mixing protects against being found out (src., vNM, §17.2.1) |
| 3 | Is it a single simultaneous move whose outcome depends on whether we guess each other's choice, with interests that are not strictly opposed? | T1, levels of reasoning | the subject of level models (src.) |
| 4 | Are the forces very unequal, with a choice between striking at the ability and at the readiness to continue? | T4, asymmetric conflict | the thesis on the interaction of approaches (src.) |
| 5 | Does the interaction repeat in a changing situation? | T5, the OODA loop | orientation as the main link (src.) |
| 6 | None of them fits | return to C2 and write down that the branch gave no move | own |

If both T1 and T3 fit, take T3: a choice by levels is unstable when the opponent knows the levels, while a mixed strategy withstands disclosure (own, from section 4).

## 3. Sheets

| Sheet | Theory | Main sources |
|---|---|---|
| [T1](T1_urovni_rassuzhdeniya.md) | levels of reasoning | Nagel 1995; Stahl, Wilson 1995; Camerer, Ho, Chong 2004 |
| [T2](T2_refleksivnoe_upravlenie.md) | reflexive control | Lefebvre; Thomas 2004 |
| [T3](T3_smeshannye_strategii.md) | mixed strategies | von Neumann 1928; von Neumann, Morgenstern 1944; Nash 1950, 1951 |
| [T4](T4_asimmetrichnyj_konflikt.md) | asymmetric conflict | Arreguín-Toft 2001 |
| [T5](T5_OODA.md) | the OODA loop (additional) | Boyd 1976, 1986, 1987, 1995–1996 |
| [Dark techniques](TEMNYE_PRIEMY.md) | know them, counter them, name them and stop; deception and supporting information outside a contest | Thomas 2004 and sources on deception and prosocial lying |
| `glubina.py` | the calculation for the rule of depth up to the fifth step | the CHC 2004 model |
| [Training walkthrough](PRIKLAD.md), `priklad.py` | a training pass through the branch; the second part of `priklad.py` holds the check example for step 3 of sheet T3 (moves A, B, C; decision 122) | a teaching case with no real persons |

## 4. If the opponent has opened this branch too

Rule 4 (five steps) is always followed when this branch is open; the other rules are needed if the opponent knows the method or possibly knows it (v2.6.18, proposal).

Each side then knows that the other knows its method. The reasoning “he thinks that I think that he thinks” has no end; the branch cuts it off (own).

| No. | Rule | Ground |
|---|---|---|
| 1 | Take the move chosen one step ahead of the opponent's estimated level (rule 4) and ask: “will the move still be sensible if the opponent reads this sheet and my whole record?” If not, look for a move that withstands disclosure | src.: a theory must withstand the disclosure of the strategy (vNM, §17.3.3, p. 148) |
| 2 | If the interests are opposed: a mixed strategy (T3); in a two-person zero-sum game its result does not depend on who has found out whose strategy | src., vNM, §17.8, p. 160 |
| 3 | If the interests are not opposed: look for a move from which the opponent gains nothing by deviating alone (an equilibrium); if there are several equilibria, the choice between them goes back to a person | src., Nash 1950, 1951; own |
| 4 | **Always** follow the chain to the fifth step, both in reflection (“he thinks that I think…”) and in the plan of moves (my move, their reply, my reply…), so as to understand the opponent's plan of action and your own; stop after the fifth step. Where there is no information, write “no material” and invent nothing. If there are no data on the opponent's level, do not fit the move to a level but check it by rule 1. After the entry (section 5) return to C2. Choose a move one step ahead of the opponent's estimated level and check it against a mix of levels (sheet T1, step 5) | decisions 86 and 90 (“no, always do 5 steps”). The ground for the depth: 81–92% of untrained opponents (τ 1.0–1.5) fall within the second step, but only 29–47% of trained ones (τ 2.8–3.7); almost all untrained opponents and 83–94% of trained ones fall within the fifth (own, calculated from the CHC model, `glubina.py`; table in sheet T1) |
| 5 | Expect the opponent to try to plant grounds on me (T2): check key information by an independent route ([E2](../../DOPLNKY.md#e2) and [E6](../../DOPLNKY.md#e6)) | own |
| 6 | Write in the worksheet: “the opponent has probably opened the branch too”, and what this rests on; write the chain up to the fifth step as a table (section 5) | own |
| 7 | A person approves a decision made after this section | the fence of the core; decision 80 |

## 5. What to write in the worksheet

| Line | What |
|---|---|
| entry | the answer to “does the other side know my method” and its ground |
| sheets chosen | numbers and why |
| chain up to the fifth step | reflection: steps 0–5, what each level does; plan: five moves ahead with the opponent's replies |
| move | the move chosen and the check “will it withstand disclosure” |
| grounds under suspicion | which incoming information could have been planted and how it was checked |
| dark techniques | which were noticed against me; which ruse was proposed (case A) and who approved it; which moves were named and not used (cases B, D) |
| who approved | the person, the decision |

## 6. How this fits with branch C2, N13 and E11

There are no repetitions: branch C2 remains for the reply to a step, and this branch is needed when the opponent knows the method. The former E11 has been replaced by the entry question and the sheets.

| What there was | Where it is now | What was replaced by what |
|---|---|---|
| [C2](../V2_otvetny_hod.md): who will learn of the step, which replies are open, one plausible reply, the revision threshold | unchanged | branch C2 answers the question “how will they reply to my step”; this branch answers “what if the opponent knows how I choose steps”. The entry in section 1 leads here from C2 |
| N13 (proposal of TASK 36): list all the moves of the other side, a plan for every reply | decision 83 brought it in as E11; decision 84 replaced it | the list of all moves of both sides became step 1 of sheet T3 (the payoff table) |
| E11 (the additions, wording of decision 83) | E11 in its new wording: one entry question and a link here | “is a common gain or loss possible” went into the choice between T3 and an equilibrium (section 4, rule 3); “will the participants not agree on a joint move” remains in the branch [hidden participants](../skrytye_igroki.md) and in the map of interests |
| The C2 rule “finish examining replies when a new version does not change the choice” | unchanged | in this branch its counterpart is rule 4 of section 4: follow the chain to the fifth step (decision 86), then stop |

## 7. The fence

The branch does not serve to influence people outside the rules. Deception is examined in five cases, A–E ([dark techniques](TEMNYE_PRIEMY.md), section 2; decisions 85–89). The agent may propose and plan a ruse within the rules of a contest, and it is carried out only after a person's word. The agent names and assesses deception outside the rules and deceiving people outside a contest for gain, and stops. It proposes and prepares supporting and temporary information for approval. In an analysis it keeps a broken promise to those who gave the authority (case E) apart from causing the consequences; and if the decision-maker is about to give such a promise, it names it, assesses it and stops. The agent does not produce materials for deceiving people. How this was reconciled with the fence of the core: `docs/tetrad/v2.6.11/REPORT_37.md` (in Russian).
