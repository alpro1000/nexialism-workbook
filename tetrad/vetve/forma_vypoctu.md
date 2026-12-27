# Branch: the form of calculation

**When to open.** The answer to worksheet question 7 or 10 rests on a number that can be calculated; the decision relies on a reserve; the decision depends on a quantitative model over time.

The workbook was measured in versions v0.5 to v2.6.18; the comparisons showed no advantage over ordinary analysis.

---

<span id="calculation"></span>

# Form of calculation

The original section was prepared as a *návrh* (proposal), addition 4 to TASK 33, on 24 November 2026. Its basis is the comparison of two analyses of one question ([the method](../METODIKA.md#when-to-calculate), “When to calculate and how to check a calculation”). The form has not been tested on other cases.

The form is filled in when the answer to worksheet question 7 or 10 rests on a number that can be calculated. It has four lines; if there is nothing to put in a line, that is the answer: “not compared”, “not calculated”.

| No. | Line | What to write down |
|---|---|---|
| 1 | Number and threshold | which number decides the question, in what units, and at what value of it the choice changes. If the choice relies on a reserve, apply the [check of the reserve](#reserve-decision). |
| 2 | Data and code | where the inputs come from (a source with a date, or “assumption”); whether it was calculated by code and where the script is; whether the numbers in the text were compared with the output of the script |
| 3 | Comparison | with which known case the calculation was compared (a published number, a past event, a reference architecture) and how closely it agreed; does the check fail on a planted error |
| 4 | Sensitivity and gaps | which variable moves the result most and by how much, over what spread; what was not calculated |

<span id="reserve-decision"></span>**When the calculation relies on a reserve.** What exactly will be enough, in what units, for what deviation and until what moment? Which other resources, nodes or observations are needed to make use of it? Show where each quantity has already been counted. If the main and the backup way rely on one node, check this dependence in the [bow-tie](../formy/8_motylek.md#sudden-loss).

**A hypothetical example after the Mars trial.** With 2,700 kg available for use and a nominal need of 2,656.8 kg, the arithmetical remainder is 43.2 kg. Before the decision compare the lower estimate of the available amount with the need until the end of the manoeuvre, the possible further losses and the reserve for corrections. Count each component once. Without the measurement error and an estimate of further losses, no alarm threshold can be named from these two numbers. If the leak is growing, a recalculation may be needed much earlier.

<span id="model-signal-check"></span>

### Checking the scale and an intermediate result of the model

If the decision depends on a quantitative model of change over time, what does each important signal mean, in what units is it expressed and what operation does the link perform? Restore the original dependence from the diagram. If a sensor or a model has a scale of its own, how is a quantity of the problem converted into a reading, and the reading back into the units of the problem? Write down under what conditions and in what range the conversion holds. Check it in both directions on a pair of values known independently.

For a simple input and a known initial state, calculate the expected value at one intermediate point and at the end. Compare both results with the output of the model in the units of the problem.

**A teaching example.** There are six cars in a queue. In the first minute four arrived and one left; in the second, one arrived and four left. To the previous length of the queue we add the number that arrived in the minute and subtract the number that left. We get 6 → 9 → 6 cars. If the signs of the incoming and outgoing flows are swapped, we get 6 → 3 → 6. Both calculations end with six cars. The check after the first minute finds the error. If the teaching model gives 0 V for an empty queue and adds 0.5 V per car, six cars correspond to 3 V. After the first minute a reading of 4.5 V means nine cars. In practice this scale is compared with an independent count over the working range.

**Basis.** V. Nosek et al., *Malá encyklopedie vědeckého řízení*, vol. I, pp. 154–155. Page 154 describes converting a result by its scale back to the original units. Page 155 shows the signals of successive integrators and feedback links. Page 155 can also be seen in a reader's photograph next to the heading “Analyzátory – rozdělení”. The rule for the check and the example with the queue were developed for this workbook. The usefulness of the rule has not yet been tested in a comparative trial. [See pages 154–155](https://rezised-images.knhbt.cz/1920x1920/322400.jpg).
