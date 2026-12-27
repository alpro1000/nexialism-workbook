# What must not be lost when a description is shortened

A short description is suitable for a check if it lets you tell apart the cases that need different decisions. In the first pair we change one feature that matters. In the second we change only the background. We check the answer against an observable event.

Our own development of 20 December 2026, *návrh* (proposal) for the [branch on resilience](vetve/ustojchivost.md). This is a manual check inspired by JEPA. In such systems a model learns from one part of the data to predict the features of another part. The check does not implement a neural network. Its effect on forecasts is not yet known.

For a check on two maps a separate computational prototype was added on 21 December 2026. It is trained on pairs of states and compares the nearest change of the answer with an exact calculation. On the records of the maps it has no advantage so far over repeating the last record.

Since 22 December 2026 the repeated calculation has a [sixth characteristic](vetve/samootnesenie.md). When the services are the same and people's answers differ, the model must keep this difference.

To assess the service as of 21 December 2026 use the [five characteristics](vetve/pyat_harakteristik.md). In the repeated calculation we check separately the usual volume today and whether the minimum was kept over the week.

## Two pairs of cases

A hypothetical problem. At the moment the main train fails there is one working replacement, the track is clear and permission has been given. There is no other way to send the passengers. We take the failure as the start of the count. The permissible interruption in this exercise is 30 minutes inclusive. The conditions are invented and have no bearing on the transport contract for line Ex36.

Write down a forecast before looking at the answer. Compare A with B, then A with C. For each case the moments are given when the train and the crew are ready to leave, in minutes from the failure. Both are prepared at the same time. When both are ready, the train leaves at once.

| Case | Name of the depot | Until the train is ready, min | Until the crew is ready, min |
|---|---|---:|---:|
| A | North | 20 | 25 |
| B | North | 20 | 40 |
| C | South | 20 | 25 |

The name is conventional. In case C only the label changes; the place and the conditions stay the same.

<details>
<summary>The answer and a deliberate error</summary>

The time of departure equals the later of the two times of readiness.

| Case | Calculation, min | Within the limit? |
|---|---|---|
| A | max(20, 25) = 25 | Yes |
| B | max(20, 40) = 40 | No |
| C | max(20, 25) = 25 | Yes |

If we keep only “there is a spare train, ready in 20 minutes”, A and B become indistinguishable. Such a record cannot justify the claim that the limit is met. Put back the time when the crew is ready. If the time is unknown, ask the dispatcher for it. Do not replace the unknown with zero.

If the conclusion changed after the depot was renamed, check whether you took the name for evidence that the crew is available.

</details>

## How to check on new cases

What has to be checked is the next observable result. A successful retelling of the original text is not such a check.

1. Before the event save the usual forecast without the workbook's prompts (A2), the cut-off date, the sources available at that time and the action chosen. Set the deadline, the criterion of an error and the permissible deterioration against the full description.
2. Write down the state in one line. **Function ___ • reserve and its consumption ___ • skill ___ • time to get help ___ • who permits the action ___ • unknown ___**. Every field must lead to a source or an explicit assumption.
3. Check two pairs, as in the exercise. A field may be removed only for the given problem and under the given conditions. If a pair does not pass the check, put back the lost field and choose new pairs.
4. On new cases give independent people or agents a full and a short description of the same input data. Assign the variants at random. One of them sees only one variant of each case. Save both forecasts before the fact is disclosed. The problem, the deadline, access to clarifications and the way of scoring are the same.
5. After the event (D2) compare with the fact only the forecasts for the action that was really carried out. Leave the others without a score. Compare separately the errors, the missing answers and the time spent. Separate the usual cases from the harder ones in advance. If there are few data for a comparison, leave the conclusion open.

The world model in this project should link the maps of several regions through common participants and resources. To check such a link record which function will be kept, who will supply it with a resource and by when. If two scenarios give the same outward picture, look for the observation in which they will part at the next event. Put information that appears later into a separate record.

## What research in artificial intelligence has shown

From the sources, checked on 20 December 2026. In [I-JEPA, Assran and co-authors](https://arxiv.org/abs/2301.08243), the model predicts from the visible part of an image the internal representations of its other parts. In [StepJEPA, Elshabrawy, Utiyama and Aji](https://arxiv.org/html/2611.40377v3), the representation of the next step of a solution is predicted. For comparison the authors use, among other things, an explicit record of the intermediate steps in words (CoT).

The experiments used a set of generated arithmetic problems and a collection of school word problems. One pass means one computation of the model. Sequential passes depend on the results of the previous ones.

In version 3 of the StepJEPA preprint the gain in accuracy and the saving in passes belong to different experiments. The table gives the authors' average values. The differences and the ratio were calculated from the published rounded numbers.

| Experiment | StepJEPA | Explicit CoT | What follows from the comparison |
|---|---:|---:|---|
| Table 1. Llama 3.2, 1 billion parameters, generated problems iGSM-Small, 8 operations after training on 3–6 | 80.5% | 55.5% | 80.5 − 55.5 = +25.0 percentage points on problems with more steps than in training |
| Table 2. The same model, school word problems GSM8k | 46.7% | 62.0% | 46.7 − 62.0 = −15.3 percentage points. Here the explicit record is more accurate |
| Table 3. GPT-2, 124 million parameters, GSM8k, sequential passes per problem | 9.9 | 31.3 | 31.3 / 9.9 ≈ 3.2. This is a ratio of the number of passes. Time is measured separately |
| Table 3. Accuracy in the same experiment | 45.4% | 48.5% | 45.4 − 48.5 = −3.1 percentage points. The saving came with a loss of accuracy |

On 13 December 2026 [Junhan Sun](https://x.com/DavidSunok47/status/2132123317746499813) announced a “complete solution of JEPA”. The message itself does not let us determine which problems have been solved and by what criterion to judge success. [Yann LeCun's reaction](https://x.com/ylecun/status/2132212969824227661) does not confirm the result. Indexed fragments of these two messages are available. In a [paper on the loss of differences between inputs (SADL)](https://arxiv.org/abs/2611.21596v2) Sun and co-authors study a particular problem in which the representations of different inputs become almost the same. The materials checked contain no evidence for the wider announcement.

In the [counterexample by Tianhao Chen](https://arxiv.org/abs/2612.26987), under the conditions set by the author, even an optimal representation loses a difference needed for the forecast. This is a ground to check that we have kept an important feature. Transfer to forecasts of social events remains a hypothesis.
