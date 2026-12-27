"""A training example for the branch "an opponent with the same method" (TASK 37): a 2×2 inspection game.

The inspector's payoff matrix K[i][j]: i = day of the check (0 Monday, 1 Thursday),
j = day on which the supplier swaps the batch. The numbers are for training, not from a real case.
Formulas: von Neumann, Morgenstern, §18.2, (18:12) and the value of a 2×2 game (pp. 172-173 of the 3rd ed.).
"""
from fractions import Fraction as F

K = [[F(1), F(0)],
     [F(0), F(2)]]
a, b, c, d = K[0][0], K[0][1], K[1][0], K[1][1]

maxmin = max(min(row) for row in K)
minmax = min(max(K[i][j] for i in range(2)) for j in range(2))
print("pure strategies: max min =", maxmin, "min max =", minmax,
      "-> there is no saddle point" if maxmin != minmax else "-> there is a saddle point")

p_mon = (d - c) / ((d - c) + (a - b))       # inspector: share of Monday
q_mon = (d - b) / ((d - b) + (a - c))       # supplier: share of Monday
value = (a * d - b * c) / (a + d - b - c)   # value of the game
print("inspector: Monday", p_mon, "Thursday", 1 - p_mon)
print("supplier: Monday", q_mon, "Thursday", 1 - q_mon)
print("value of the game", value)
print("the inspector's expectation against a swap on Monday", p_mon * a + (1 - p_mon) * c,
      "on Thursday", p_mon * b + (1 - p_mon) * d)
assert p_mon * a + (1 - p_mon) * c == p_mon * b + (1 - p_mon) * d == value


# ---------- Test example for step 3 of sheet T3 (TASK 55, decision 122) ----------
# A training table 3 × 2, training numbers: my moves A, B, C; the opponent's moves 1 and 2.
# Payoff of my side: A 2 / 0, B 0 / 2, C 1.5 / 1.5.
# The earlier step 3 ("choose the probabilities so that the expected payoff against every move the
# opponent uses is the same", the 2 × 2 formula) gives an equal mix of A and B with the value 1; move C against the same
# mix of the opponent gives 1.5, so the probabilities found do not give the largest guaranteed payoff. Step 3 of v2.6.12:
# first remove the moves that are worse than another under any reply; then check all moves, not only those used.
# A run with the key --prezhnij-shag-3 ("earlier step 3") checks the answer of the earlier step 3 and must fail (AssertionError).
import itertools
import sys

HODY = ["A", "B", "C"]  # moves
K3 = [[F(2), F(0)],
      [F(0), F(2)],
      [F(3, 2), F(3, 2)]]


def ubrat_hudshie(K, stroki, stolbcy):
    """Removes the moves that are (strictly) worse than another move of the same side under any reply, while any remain.
    My move (a row) is worse if its payoff is smaller for every move of the opponent; the opponent's move (a column)
    is worse for the opponent if my payoff under it is larger for every move of mine."""
    stroki, stolbcy = list(stroki), list(stolbcy)
    while True:
        r = next((i for i in stroki for k in stroki if k != i and all(K[i][j] < K[k][j] for j in stolbcy)), None)
        if r is not None:
            stroki.remove(r)
            continue
        c = next((j for j in stolbcy for k in stolbcy if k != j and all(K[i][j] > K[i][k] for i in stroki)), None)
        if c is not None:
            stolbcy.remove(c)
            continue
        return stroki, stolbcy


def dva_na_dva(K, i1, i2, j1, j2):
    """The 2 × 2 formula of sheet T3 (vNM, (18:12)) for moves i1, i2 and replies j1, j2. None if it does not apply."""
    a, b, c, d = K[i1][j1], K[i1][j2], K[i2][j1], K[i2][j2]
    zn_p, zn_q, zn_v = (d - c) + (a - b), (d - b) + (a - c), a + d - b - c
    if zn_p == 0 or zn_q == 0 or zn_v == 0:
        return None
    p, q = (d - c) / zn_p, (d - b) / zn_q
    if not (0 <= p <= 1 and 0 <= q <= 1):
        return None
    P = [F(0)] * len(K)
    Q = [F(0)] * len(K[0])
    P[i1], P[i2], Q[j1], Q[j2] = p, 1 - p, q, 1 - q
    return P, Q, (a * d - b * c) / zn_v


def moj_vyigrysh(K, i, Q):
    return sum(K[i][j] * Q[j] for j in range(len(Q)))


def protiv_hoda(K, P, j):
    return sum(P[i] * K[i][j] for i in range(len(P)))


def proverka_ispolzuemyh(K, P, Q, v):
    """The earlier check: against every move the opponent uses the expectation is the same and equals v."""
    return all(protiv_hoda(K, P, j) == v for j in range(len(Q)) if Q[j] > 0)


def proverka_vseh_hodov(K, P, Q, v):
    """The check of v2.6.12: no move of mine against the opponent's mix gives more than v,
    and no move of the opponent against my mix gives me less than v."""
    return (all(moj_vyigrysh(K, i, Q) <= v for i in range(len(K)))
            and all(protiv_hoda(K, P, j) >= v for j in range(len(K[0]))))


def shag3_prezhnij(K):
    """The earlier step 3 as done by someone who takes the 2 × 2 formula for the first two moves (A and B)."""
    return dva_na_dva(K, 0, 1, 0, 1)


def shag3_novyj(K):
    """Step 3 of v2.6.12: remove the worse moves; go through the saddle points and the pairs of moves with the 2 × 2 formula;
    take the first solution that passes the check of all moves (on the full table, not the reduced one)."""
    stroki, stolbcy = ubrat_hudshie(K, range(len(K)), range(len(K[0])))
    kandidaty = []
    for i in stroki:
        for j in stolbcy:
            P = [F(int(k == i)) for k in range(len(K))]
            Q = [F(int(k == j)) for k in range(len(K[0]))]
            kandidaty.append((P, Q, K[i][j]))
    for i1, i2 in itertools.combinations(stroki, 2):
        for j1, j2 in itertools.combinations(stolbcy, 2):
            r = dva_na_dva(K, i1, i2, j1, j2)
            if r:
                kandidaty.append(r)
    return next((r for r in kandidaty if proverka_vseh_hodov(K, *r)), None)


def pokaz(nazvanie, r):
    P, Q, v = r
    print(nazvanie + ":", ", ".join(f"{h} {p}" for h, p in zip(HODY, P)),
          "| opponent:", ", ".join(f"move {j + 1} {q}" for j, q in enumerate(Q)), "| value", v)
    print("   my payoff against the opponent's mix:", ", ".join(f"{h} {moj_vyigrysh(K3, i, Q)}" for i, h in enumerate(HODY)))


print()
print("Test example for step 3 (moves A, B, C; payoffs 2 / 0, 0 / 2, 1.5 / 1.5):")
print("   removed as worse under any reply: mine",
      [HODY[i] for i in range(3) if i not in ubrat_hudshie(K3, range(3), range(2))[0]] or "none",
      "; the opponent's", [j + 1 for j in range(2) if j not in ubrat_hudshie(K3, range(3), range(2))[1]] or "none")
staroe, novoe = shag3_prezhnij(K3), shag3_novyj(K3)
pokaz("earlier step 3", staroe)
print("   check of the moves used:", proverka_ispolzuemyh(K3, *staroe), "| check of all moves:", proverka_vseh_hodov(K3, *staroe))
pokaz("step 3 of v2.6.12", novoe)
print("   check of all moves:", proverka_vseh_hodov(K3, *novoe))

# Removing the worse moves: a row D = 1 / −1 is worse than A under any reply and is removed; in the table A, B, C nothing is removed.
assert ubrat_hudshie(K3 + [[F(1), F(-1)]], range(4), range(2)) == ([0, 1, 2], [0, 1])
assert ubrat_hudshie(K3, range(3), range(2)) == ([0, 1, 2], [0, 1])
# The 2 × 2 formula remains a special case: on the table of inspection days step 3 of v2.6.12 gives the same as the formula above.
assert shag3_novyj(K) == ([p_mon, 1 - p_mon], [q_mon, 1 - q_mon], value)
# The earlier step 3 passes its own check (on the moves used) but not the check of all moves: move C gives 3/2 > 1.
assert proverka_ispolzuemyh(K3, *staroe) and not proverka_vseh_hodov(K3, *staroe)
assert novoe[2] == F(3, 2) and novoe[0] == [0, 0, 1]
proveryaemoe = staroe if "--prezhnij-shag-3" in sys.argv[1:] else novoe
assert proverka_vseh_hodov(K3, *proveryaemoe), "the check of all moves failed: there is a move that gives more than the value of the game against the mix found"
print("check passed")
