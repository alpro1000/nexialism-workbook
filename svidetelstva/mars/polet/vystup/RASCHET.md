# Calculation for the appendix

Built by `skripty/raschet.py`, not edited by hand. Inputs and assumptions: `data/vstupy.json`. The window dates are taken from the earlier calculation `../mars-volne/`.

| Window | launch | arrival at Mars | ascent from Mars | Earth |
|---|---|---|---|---|
| 2031 | 2031-02-20 | 2031-09-08 | 2033-02-02 | 2033-08-31 |
| 2033 | 2033-04-18 | 2033-11-04 | 2035-05-08 | 2035-11-22 |
| 2035 | 2035-06-29 | 2036-01-15 | 2037-07-08 | 2038-01-20 |

| Quantity | Value |
|---|---|
| flight of 2033: out / on Mars / back / total, days | 200 / 550 / 198 / 948 |
| dose, mSv (share of the 600 mSv limit) | 872 (1.45) |
| velocity change for the ascent to an orbit with a period of 1 sol, m/s | 5413 |
| share of propellant in the lift-off mass: Tsiolkovsky equation without staging / source P5 | 78.4 % / 76.7 % |
| to the surface if oxygen is made on Mars [5], t | 17.2 |
| to the surface if all the propellant is brought and the ascent is to a low orbit [5], t | 23.7 |
| from cargo arrival to crew launch, days; of which the plant operates | 588; 480 |
| output needed for 25 and 31 t, kg/h | 2.17 and 2.69 |
| how many times more than MOXIE's best hour | 181 |
| how many times 25 t exceeds all of MOXIE's oxygen | 204918 |
| liquefied in the best CryoFILL run (48 h), kg | 75 |
| from crew launch to the ascent from Mars, days | 750 |
| option without Martian oxygen: propellant / lift-off mass / above the landing limit of 25 t, t | 30.0 / 36.8 / 11.8 |
| daily loss at which the plant only makes up for what 25 t loses, % | 0.21 |
| second batch of cargo: from arrival in 2033 to crew launch in 2035, days | 602 |

## Losses in storage (the share lost is an assumption)

| Loss of the reserve per day, % | accumulated by crew launch, t | would remain by the ascent out of 25 t without topping up, t | topping up needed to hold 25 t, kg/h |
|---|---|---|---|
| 0.00 | 25.0 | 25.0 | 0.00 |
| 0.05 | 22.2 | 17.2 | 0.52 |
| 0.10 | 19.8 | 11.8 | 1.04 |
| 0.20 | 16.0 | 5.6 | 2.08 |
