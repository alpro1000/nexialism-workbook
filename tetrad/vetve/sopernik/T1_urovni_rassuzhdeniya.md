# Sheet T1. Levels of reasoning

**When to open.** The other side makes its move at the same time as we do and is also reasoning about what we will choose.

The chain is always followed to the fifth level; the move is chosen one step ahead of the opponent's estimated level and checked against a mix of levels.

**Not tested on cases.** Statuses: **src.** from a primary source that was read, **own** our own development, **assum.** an assumption. Sources with the date of checking: [list of sources](ZDROJE.md), Z1–Z4.

## Definition

| What | Paraphrase | Source |
|---|---|---|
| step of reasoning | in the game “guess p × the average” a “step n” player names 50·pⁿ: step 0 relies on the salient number 50, step 1 replies to step 0, step 2 to step 1, and so on | src., Nagel 1995, p. 1315 (Z1) |
| types of players | level-0 chooses at random; level-1 considers all others level-0; level-2 considers the others a mix of level-0 and level-1; “worldly” replies to a mix of simple types and Nash players | src., Stahl, Wilson 1995, pp. 220–224 (Z2) |
| cognitive hierarchy | a step k player gives the best response to a mix of players of steps 0 to k − 1; the shares of the steps follow a Poisson distribution with one parameter τ | src., Camerer, Ho, Chong 2004, pp. 861, 864–865 (Z3) |

Quotation (Camerer, Ho, Chong 2004, p. 861) about a step k player (step 0 players choose at random): “best-respond, assuming that other players are distributed over step 0 through step k − 1.”

The words “level-k” as the name of a model do not occur in the three texts read; each author has their own term (src., checked by searching the texts).

## When to use it

| Condition | Why |
|---|---|
| the move is made once or without knowing the other side's move | the models were tested on simultaneous one-off games (src., CHC 2004, pp. 883, 890–891) |
| the outcome depends on whether I guess the choice of the other side, which is guessing mine | this is the very subject of the models (src., Nagel 1995, p. 1313) |
| there is an obvious reference point from which people begin to reason | without it level 0 cannot be determined (src., Nagel 1995, p. 1315) |

Do not use it if the interests of the sides are directly opposed and the opponent can work out my move: then take sheet T3.

## Steps

1. **Level 0.** What a participant who does not think about others would choose: the most obvious option, the default one, a random one (src.: the number 50 in Nagel, a uniform choice in CHC).
2. **Level 1.** The best response to level 0.
3. **Levels 2–5, always.** Each next level is the best response to the previous one or, by CHC, to a mix of all the lower ones. **Always** follow the chain to the fifth level, whatever your estimate of the opponent, to see their plan and where the reasoning converges or goes in a circle.
4. **The distribution of the opponent.** What to judge by, when estimating how many steps the other side makes: experience, training, stakes. In the source the average number of steps is about 1.5 over many games; it is higher in experienced groups (portfolio managers 2.8, Caltech students 3.0, game theorists 3.7) and 1.0 among chief executives (src., CHC 2004, table II, pp. 874–876). These are laboratory numbers and they are not transferred to another setting without a check (assum.).
5. **Choosing the move: one step ahead.** Estimate the opponent's level (step 4) and choose a move one step ahead of it: the best response to an opponent of that level. Check this move against a probable mix of levels: if it loses badly against neighbouring levels, write this down as a risk (own, by the logic of CHC and of the “worldly” type in Stahl and Wilson). Note the difference: the chain up to the fifth step is always mandatory; the move is chosen by the estimate of the opponent and not by the fifth step.
6. **The check “one level up”.** What will the opponent do if they consider me one step higher than I am? Does this change my choice? If the choice changes at each of the five levels, go to sheet T3: levels give no stable answer (own).
7. **A plan of moves five steps ahead.** If the interaction runs over several moves: my move, the opponent's probable reply, my reply, and so on to the fifth step. Write down at which step the opponent's plan becomes visible and where my plan depends on their reply (decision 86; own).

### Coverage by step: how many opponents fall within the chain

The calculation follows the CHC model (the shares of the steps follow a Poisson distribution with parameter τ; src., CHC 2004, pp. 863, 867); the values of τ come from table II of the same article (src., pp. 874–876); the shares are calculated by `glubina.py` (own).

| Group | τ | Who in the source | Up to the second step | Up to the fifth step |
|---|---:|---|---:|---:|
| untrained | 1.0 | chief executives | 92% | almost 100% (99.9%) |
| untrained | 1.5 | the authors' general suggestion | 81% | almost 100% (99.6%) |
| trained | 2.8 | portfolio managers | 47% | 94% |
| trained | 3.0 | Caltech students | 42% | 92% |
| trained | 3.7 | game theorists | 29% | 83% |

For an untrained opponent the second step covers 81–92%, for a trained one only 29–47%; the fifth step covers almost all untrained and 83–94% of trained ones. That is why the chain is always followed to the fifth step. The laboratory values of τ have not been tested on real opponents (assum.).

## What to write down

| Line | What |
|---|---|
| reference point | the level 0 option and why this one |
| moves by level | 0–5 |
| plan for five steps | my move, the opponent's reply, and so on to the fifth step |
| assumption about the opponent | which distribution of levels, and what it rests on |
| move chosen | one step ahead of the opponent's estimated level; against which level it is bad |
| sign | what will show after the move which level the opponent had |

## Limit of applicability

| Limit | Source |
|---|---|
| a laboratory, one abstract game or 3×3 games, students; not tested on real decisions | src., Nagel 1995; Stahl, Wilson 1995, p. 227 |
| the depth of reasoning does not grow in repeated rounds: the modal step remains 2; so the chain up to the fifth step is needed to understand the plan, while the move is chosen by the opponent's probable depth | src., Nagel 1995, pp. 1321, 1325; own |
| no fully rational players (the rational expectations type) were found in the data | src., Stahl, Wilson 1995, pp. 233–234 |
| τ changes from game to game and from group to group | src., CHC 2004, pp. 876–877, 891 |
| the model describes poorly the games in which the equilibrium cannot be reached step by step | src., CHC 2004, note 15, p. 879 |
| transfer to negotiations, tenders and competitions has not been tested | assum. |

## If the opponent knows this sheet

The sources read give no direct answer. The closest are the type that replies to the whole mix of types (Stahl, Wilson 1995, pp. 221, 224) and “sophisticated” players, who know that others are learning and “teach” them in a repeated game (Camerer, Ho, Chong, chapter 2004, pp. 153–155; Z4). The conclusion for the branch (own): when the opponent knows the levels, a choice by levels becomes unstable; the rule of the branch ([branch](README.md), section 4) then leads to a move that withstands disclosure (sheet T3).
