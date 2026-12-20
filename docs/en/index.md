# SE Partial Evidence Illuminator

Investigate which conclusions and witnesses persist across admissible completions of partial evidence.

> Can we know a step diverges without knowing which step?

Consider three records in sequence.
The first has value A, the last has value B, and the middle value is unobserved.
If the middle value must be A or B, one step always changes.
Which step changes depends on the missing record.

| Middle value | First step | Second step |
| ------------ | ---------- | ----------- |
| A            | Same       | Diverges    |
| B            | Diverges   | Same        |

Both completions have a witness, but no step witnesses divergence in both.
[Operational Identity Experiment 04](https://github.com/structural-explainability/se-theory-operational-identity/blob/main/src/se_theory_operational_identity/models/refinery/README.md#experiment-04-audits-on-partial-and-proposed-surfaces) supplies the two cases and establishes their scope.
The illuminator compares the reported results without rerunning the solver.
The failure is determined, while the failing step remains undetermined until the middle value is observed.

[Explore the interactive example](two-step.html) in your browser.
Follow the [commands](commands.md) to regenerate it or see the [API](api/index.md) to supply your own completions.
