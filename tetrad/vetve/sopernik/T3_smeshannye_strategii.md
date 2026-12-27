# Sheet T3. Mixed strategies

**When to open.** The interests are directly opposed, and the opponent may find out or work out how I choose.

In this case the move is chosen at random with calculated probabilities: even full knowledge of the method does not tell the opponent what I will do this time.

**Not tested on cases.** Statuses: **src.**, **own**, **assum.** Sources: [list of sources](ZDROJE.md), Z5–Z8.

## Definition

| What | Paraphrase | Source |
|---|---|---|
| mixed strategy | the player sets probabilities for each of their moves and draws a move by lot with these probabilities; a pure move is a special case | src., von Neumann 1928, p. 304 (Z5); von Neumann, Morgenstern, §17.2, pp. 145–146 (Z6) |
| minimax | in a two-person zero-sum game with mixed strategies, the best guaranteed result of one side equals the best guaranteed result of the other | src., von Neumann 1928, p. 305; vNM, §17.6, theorem (17:6), pp. 153–155 |
| equilibrium | a set of strategies in which each player's strategy gives them the greatest expectation against the strategies of the others; it exists in every finite game | src., Nash 1950, p. 49 (Z7); Nash 1951, pp. 287–288 (Z8) |
| protection from disclosure | mixing protects you from being “found out”: nobody, not even the player, knows in advance which move will come up | src., von Neumann 1928, p. 304; vNM, §17.2.1, p. 146 |

Quotation (von Neumann, Morgenstern, §17.2.1, p. 146 in the 3rd ed.): “the opponent cannot possibly find out what the player's strategy is going to be”, because the player does not know it either.

## When to use it

| Condition | Why |
|---|---|
| one side's gain is the other's loss, or close to it (inspection and evasion, the place and time of a control) | the minimax theorem for two persons with zero sum (src.) |
| predictability by itself gives the opponent a gain | in a game that is “not strictly determined”, disclosing one's intentions gives the opponent an advantage (src., vNM, §17.2.1) |
| the opponent may know my method | a theory must withstand the disclosure of the strategy (src., vNM, §17.3.3, p. 148) |

If the interests are not opposed: look for an equilibrium (Nash), remembering that there may be several with different payoffs (src., Nash 1950, p. 49; Nash 1951, p. 290).

## Steps

1. **All moves.** List all the moves of both sides that are possible by the moment you need, and write down the payoff table for my side (own; the earlier wording of E11 moved here, see [branch](README.md), section 6).
2. **Saddle point.** Is there a pure move that is best against any reply (max min = min max)? If there is, no mixing is needed (src., vNM, §14.5, §18.2).
3. **Probabilities.** The aim of the selection is to find probabilities that give the greatest guaranteed payoff against any reply of the opponent; the check of all moves (the third point below) tests exactly this. If there is no saddle point, proceed in order:
    - **Remove the worse moves.** First remove the moves that are worse than another move of the same side whatever the reply: a move of mine that gives less than another move of mine against every move of the opponent; a move of the opponent under which I receive more, against every move of mine, than under another of their moves. Remove as long as there is something to remove (own, from an external check on 3 December 2026, decision 122).
    - **Select the probabilities** so that the expected payoff against every move the opponent uses is the same (src., vNM, condition (17:D)).
    - **Check all the moves and not only those used**, against the full table, including the ones removed: no move of mine gives more than the value of the game against the opponent's mix that was found, and no move of the opponent gives me less against my mix. If even one move breaks this condition, the probabilities were selected on the wrong moves: take another pair of moves and check again (own, decision 122). The probability of a move may come out as 0 or 1: then I do not need to mix, though the opponent may need to.

    For a 2 × 2 table there is a ready formula, a special case of the same procedure: ξ1 : ξ2 = (K22 − K21) : (K11 − K12), and the value of the game is v = (K11·K22 − K12·K21) / (K11 + K22 − K12 − K21) (src., vNM, (18:12), pp. 172–173; p. 173 was checked against OCR only). If there are more than two moves, the formula may be used for a pair of moves, but only with a check of all the moves. Here is an example that goes wrong without it: my moves A, B, C have payoffs 2 / 0, 0 / 2 and 1.5 / 1.5; the formula for A and B gives A and B equally with a value of 1, but move C gives 1.5 against the same mix of the opponent; the right answer is move C with a value of 1.5 (calculated in `priklad.py`, second part; with the key `--prezhnij-shag-3` the check fails on the earlier text of the step).
4. **The draw.** Choose the move by a random mechanism at the moment of choice; nobody knows it in advance, including the one who will carry it out (own, after vNM, p. 146).
5. **What the opponent will still find out.** They can learn the frequencies but not the outcome of a particular case (src., vNM, §17.2.1, note 2).
6. **The cost of the protection.** Write down that a mixed strategy is “perfect from the defensive point of view” but does not exploit the opponent's mistakes (src., vNM, §17.10.2, p. 164); if the opponent's mistakes are visible, the choice goes back to a person.

## What to write down

| Line | What |
|---|---|
| table | the moves of both sides and the payoffs, where the numbers come from |
| saddle point | there is one or there is not |
| probabilities and value | the calculation, preferably by code; which moves were removed as worse; the check of all moves against the full table |
| mechanism of the draw | what is used to draw, who does not know it in advance |
| what is lost | exploiting the opponent's mistakes |

## Limit of applicability

| Limit | Source |
|---|---|
| minimax is proved for two persons with zero sum | src., von Neumann 1928; vNM, ch. III |
| payoffs are in units of utility, and the mathematical expectation is calculated | src., von Neumann 1928, note on p. 298; vNM, §3 |
| the theory is static, for one play | src., vNM, §17.3.1, pp. 146–147 |
| both sides know the rules and the payoff table | own, from the statement |
| with a non-zero sum there may be several equilibria, there is no communication or coalitions, and calculations quickly become more complex | src., Nash 1951, pp. 286, 290, 295 |
| if the payoffs in the table are themselves doubtful, the calculated probabilities are no more exact than those numbers | own |

## If the opponent knows this sheet

In a two-person zero-sum game the result does not depend on who has found out whose strategy (src., vNM, §17.8, p. 160). That is why sheet T3 is the branch's answer when the opponent has opened it too ([branch](README.md), section 4).
