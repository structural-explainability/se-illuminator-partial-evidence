# SE Partial Evidence Illuminator

Investigate which conclusions and witnesses persist across admissible completions of partial evidence.

## Investigations

| Investigation | What changes? | What can you learn? |
| --- | --- | --- |
| [Operational Identity · Experiment 04](two-step.html) | Try a missing value. | The audit can fail even when its failing step remains unknown. |
| [Persistence · R5.7](class-limit.html) | Limit the number of classes. | An added constraint can settle an open judgment or rule out every grouping. |

## Operational Identity

> Can we know a step diverges without knowing which step?

| Middle value A | Middle value B |
| --- | --- |
| [![A to A to B. The second step changes.](assets/screenshots/two-step-middle-a.png)](two-step.html) | [![A to B to B. The first step changes.](assets/screenshots/two-step-middle-b.png)](two-step.html) |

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

## Persistence

> When must 0 and 2 share a class?

| At most 2 classes | At most 3 classes |
| --- | --- |
| [![Items 0 and 2 must share a class.](assets/screenshots/class-limit-2.png)](class-limit.html) | [![Items 0 and 2 can belong to separate classes.](assets/screenshots/class-limit-3.png)](class-limit.html) |

Item 1 must be separate from 0 and 2.
Try the [class-limit investigation](class-limit.html) with at most two classes, then with just one.
The recorded distinctions stay fixed as you change the assumption.

See the [commands](commands.md) to regenerate either page and the [API](api/index.md) for Python use.
