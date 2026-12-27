# A library of mathematical consequences

**You can take a rule from here, check it in Lean and use it in a new calculation.** Before you search, write in the worksheet what you would do without any hints. The order of work is described in workbook v2.6.16. For each problem, check the input data again.

In an ordinary session the MCP server first fixes question A2, then compares the grounds with the workbook and the source. It starts Lean only if they match. The trial with the student studio shows when the server stops a calculation. The stand-alone command below checks only the mathematical library and the examples.

## How to check

Run one command from the root of the repository. You need Python 3 and [Lean 4.8.0](https://github.com/leanprover/lean4/releases/tag/v4.8.0), with the commands `python3` and `lean` available in `PATH`. The version is set by [lean-toolchain](lean-toolchain). There is no dependency on Mathlib or on a paid model.

```sh
python3 -I lean/check.py
```

The [script](check.py) builds the library and the examples in a temporary directory. The [comparison](Check.lean) requires that each theorem can be used for the stated claim. Lean has to confirm that two rules and two applications of them do not depend on axioms. Two deliberately wrong examples must be rejected. On success the last line reads "Check passed". On a mismatch the program returns a non-zero code.

## Which rules are available

Both rules concern non-negative integers. The quantities must be expressed in the same units for the same period. In this notation Lean does not tell pallets from instruments. A person checks the units and the ground for the upper bound.

| Name in [Nexialismus.Bounds](Nexialismus/Bounds.lean) | Input conditions | Consequence | Application |
|---|---|---|---|
| `belowTarget` | The result a does not exceed the limit c. The limit c is strictly less than the target t | It is impossible to get at least t | [One trip](Examples.lean) |
| `belowWithReserve` | The main result a does not exceed c, the addition b does not exceed d. The sum of the limits c + d is strictly less than t | The sum a + b does not reach t | [Two lines in one shift](Examples.lean) |

The second rule uses the first. Both come from point 5 of the branch on a new law. Our formalisation of 21.12.2026 is limited to discrete quantities. For a continuous effect you need to justify the move to integers separately or choose another formalisation.

**If the limit equals the target, the question stays open.** The [examples](Examples.lean) contain both outcomes under one limit. If the deadline or the resources have changed, check the conditions of the rule again. An average by itself does not give an upper bound. Keep the earlier record and state the reason for the revision in the worksheet of the problem.

## How to add a result

Enter a new rule in the table above after its meaning has been compared and the check has passed.

1. Fix the question, the exact premises, the expected consequence and the case in which it stops holding. Ask another reader to check that it matches the problem.
2. Look for a ready theorem by its conditions. For a new application import the module, as in `Examples.lean`. Give a new consequence its own name. Use theorems that have already been checked.
3. Add a separate record of the expected type and a `#print axioms` request to `Check.lean`. In `check.py` list the names in `THEOREMS` in the order of the requests. Put a new module in `MODULES` before the file that imports it.
4. Add a boundary case to `Examples.lean` and run the check. Next to the rule write down the source, the conditions and the limit of the conclusion, and in the analysis of the problem keep a link to the commit and the result of the run. When a rule changes, check all its applications again.

## Where the idea comes from

What is implemented here is our own check of small consequences. All the sources were viewed on 21.12.2026.

- [The announcement by Bhatt and Kollár](https://www.math.ias.edu/~bhatt/resolutions/) distinguishes the code received from explanations prepared by a language model. The author of the code is not named publicly.
- [The joint statement of Lean and Mathlib](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) illustrates a separate comparison of the statement and the proof. Here Lean itself checks that a theorem matches a claim written down separately. We did not use other proof-checking programs.
- [Patrick Scruggs's discussion](https://leanprover.zulipchat.com/#narrow/channel/113488-general/topic/resolution.20of.20singularities.20used.20non-scrubbed.20Anthropic.20code/near/653163400) and [his comparison of the code](https://github.com/pjscruggs/lean-analysis/blob/main/FINDINGS.md) suggested the idea of reusing the library. Similarity of code does not by itself establish the author or the terms of publication.
