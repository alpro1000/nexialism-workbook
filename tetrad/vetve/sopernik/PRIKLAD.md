# A training pass through the branch: checking concrete

**When to open.** You need to see how the branch is followed from the entry question to the stop.

The pass shows how the branch leads from the entry question to the choice of sheets, to a move that withstands disclosure, and to a stop at a dark technique. The case is invented, there are no real persons or organisations, and the numbers are for teaching.

A teaching example. **Not tested on cases:** this illustrates the procedure and does not test the branch. Calculation: `priklad.py`.

## The situation

The client's site inspector can take a sample of concrete once a week: on Monday or on Thursday. The supplier is suspected of replacing one batch a week with a cheaper mix. A floor slab is poured on Thursday, so a substitution caught on Thursday matters twice as much as one caught on Monday. The agent helps the inspector to choose the day. The inspector works by this method; the supplier has seen the inspector's earlier analyses.

## The pass

| Step | What was written down | Where in the branch |
|---|---|---|
| 1. Entry | “Does the other side know the method I am acting by?” Yes: the supplier has seen the earlier analyses and knows that the inspector chooses the day by the pouring schedule | [branch](README.md), section 1 |
| 2. Choice of sheets | question 1: the supplier can influence the information (sends the delivery schedules): T2; question 2: the interests are opposed, and a predictable day gives the supplier a gain: T3; T1 was followed to the fifth level and showed a cycle (section “The chain up to the fifth step”), so the move is chosen by T3; T4 and T5 do not fit | [branch](README.md), section 2 |
| 3. T3, all moves | the inspector's moves: a check on Monday, on Thursday; the supplier's moves: a substitution on Monday, on Thursday | T3, step 1 |
| 4. T3, table | the inspector's payoff: caught on Monday 1, caught on Thursday 2, not caught 0 | T3, step 1 |
| 5. T3, saddle point | the best guaranteed result in pure moves is 0, the smallest of the best is 1: there is no saddle point, mixing is needed | T3, step 2; `priklad.py` |
| 6. T3, probabilities | Monday 2/3, Thursday 1/3; the value of the game is 2/3; against a substitution on either day the expectation is the same, 2/3 | T3, step 3; `priklad.py` |
| 7. T3, draw | the head of the inspection draws the day on the morning of the check; nobody knows it in advance | T3, step 4 |
| 8. T3, what the supplier will find out | they can learn the frequencies (Monday more often) in a few weeks, but not the particular day | T3, step 5 |
| 9. T2, grounds | the supplier sent a letter: “on Thursday the laboratory is overloaded, Thursday samples will be inaccurate”. This key information moves the choice towards Monday, and it came from the other side | T2, steps 1–2, 6 |
| 10. T2, check | the agent proposes to ask the laboratory directly; until there is an answer the letter does not change the probabilities | T2, step 2; [dark techniques](TEMNYE_PRIEMY.md), section 3.1, “false picture”; E2 |
| 11. Recognition | the sign: information convenient for the other side came from that side itself and narrows the choice of day | [dark techniques](TEMNYE_PRIEMY.md), section 5.1 |
| 12. Countering | the measure: the draw does not depend on incoming letters; the information about the laboratory is checked separately; the head of the inspection approves | [dark techniques](TEMNYE_PRIEMY.md), section 5.4 |
| 13. Deception: cases A and B | A ruse within the rules (case A): do not announce the day, and behave in the same way on site on all days, so that the supplier cannot read the day from the preparations; the agent proposes, the head approves. A move outside the rules (case B): announce a false inspection day to the supplier. Card: the move “false picture” against the supplier's picture; needed: an official message; threat: exposure will undermine trust in all the inspector's announcements and, by Lefebvre, give the opponent data about us; legality: a false official message is probably not permissible, “a question for a lawyer”; it affects only the supplier. **Stop: a person decides.** The agent does not prepare the move | [dark techniques](TEMNYE_PRIEMY.md), sections 2, 4.4 and 6 |
| 14. If the supplier has opened the branch too | a mixed strategy withstands disclosure: a supplier who knows the probabilities 2/3 and 1/3 cannot lower the inspector's expectation below 2/3 | [branch](README.md), section 4, rules 1–2 |
| 15. Record | the entry, sheets T2 and T3, the move “draw 2/3 : 1/3”, the information under suspicion and its check, the dark move named and not used, who approved | [branch](README.md), section 5 |

## The chain up to the fifth step

The rule of depth: [branch](README.md), section 4, rule 4 (decision 86).

**Reflection: levels 0–5.**

| Level | Who | Reasoning | Choice |
|---|---|---|---|
| 0 | supplier | does not think about the check; substitutes where the saving is greater: in the large pour | Thursday |
| 1 | inspector | a level 0 supplier substitutes on Thursday | check on Thursday |
| 2 | supplier | the inspector checks Thursday | substitution on Monday |
| 3 | inspector | a level 2 supplier moves to Monday | check on Monday |
| 4 | supplier | a level 3 inspector checks Monday | substitution on Thursday |
| 5 | inspector | a level 4 supplier has gone back to Thursday | check on Thursday |

The choice changes at every level and by the fifth returns to the first: levels give no stable answer. By sheet T1, step 6, this means going to T3 (draw 2/3 : 1/3).

**Plan of moves: five steps ahead.**

| Step | Who | Move | What can be seen at this step |
|---|---|---|---|
| 1 | inspector | a check by draw 2/3 : 1/3 | the supplier does not know the day |
| 2 | supplier | learns the frequencies in a few weeks; at the equilibrium it makes no difference to them on which day to substitute, and they try to influence the choice of day with the letter about the laboratory | the supplier's plan: change the inspector's grounds and not the day (sheet T2) |
| 3 | inspector | checks the letter directly with the laboratory, does not change the draw | the attempt at influence did not work |
| 4 | supplier | if the substitution was caught, changes the way: less often, another batch, another time of day | the supplier's set of moves is wider than two days |
| 5 | inspector | widens the table of moves (a second unannounced sample, sampling at another time) and recalculates the probabilities | the inspector's plan: keep the table of moves complete and not guess the day |

By the fifth step the plan of each side is visible: the supplier moves from choosing the day to influencing the grounds and changing the way; the inspector moves from guessing to a full table and a draw (own).

## What the example does not show

It does not show that the branch gives a better decision than an experienced inspector without it. The numbers are invented. The cost of a mistake, legal limits on unannounced checks and the real work of laboratories were not examined.
