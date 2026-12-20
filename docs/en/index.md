# SE Partial Evidence Illuminator

Investigate which conclusions and witnesses persist across admissible completions of partial evidence.

## What Can Be Established from Incomplete Evidence?

Incomplete evidence does not necessarily prevent a definite conclusion.

Sometimes the available evidence establishes that a requirement
has been violated, even when it is insufficient to identify
where the violation occurred.

In other cases, an additional assumption can settle a previously
undetermined question without introducing any new observations.

The interactive investigations below explore these possibilities.

## Investigations

| Investigation                                         | Research question                                                                                                 |
| ----------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| [Operational Identity · Experiment 04](two-step.html) | Can an audit failure be established without identifying which step failed?                                        |
| [Persistence · R5.7](class-limit.html)                | Can a restriction on the number of equivalence classes determine whether two items must belong to the same class? |

## Operational Identity

> Can an audit failure be established without identifying which step failed?

### Example: A Damaged Shipment

A package leaves a warehouse in good condition.
It passes through a distribution center and arrives at its destination damaged.

The inspection record from the distribution center is missing.

| Inspection point    | Recorded condition |
| ------------------- | ------------------ |
| Warehouse           | Undamaged          |
| Distribution center | Unknown            |
| Destination         | Damaged            |

Assuming the inspections are accurate and the package remains damaged
once damaged, two possibilities remain.

| Condition at distribution center | When did the damage occur?                           |
| -------------------------------- | ---------------------------------------------------- |
| Undamaged                        | Between the distribution center and the destination. |
| Damaged                          | Between the warehouse and the distribution center.   |

The damage is established.
Where it occurred remains undetermined.

Recovering the missing inspection record would distinguish
the two possibilities.

### Structural Representation

The shipment example illustrates a more general structural question.

> Consider three records in sequence, connected by two processing steps.

An audit requires a particular value to remain unchanged across each step.

- The first record contains A.
- The middle value is unobserved.
- The last record contains B.

The differing endpoints establish that the value changed somewhere
along the sequence.

Where did the change occur?

[**Open the interactive investigation**](two-step.html)

### Exploring the Missing Value

Under the conditions of this experiment, the middle value must be A or B.
Both possibilities are admissible.

An _admissible completion_ is a way of supplying missing information
that satisfies the declared conditions of an investigation.

| Middle value A                                                                                      | Middle value B                                                                                     |
| --------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------- |
| [![A to A to B. The second step changes.](assets/screenshots/two-step-middle-a.png)](two-step.html) | [![A to B to B. The first step changes.](assets/screenshots/two-step-middle-b.png)](two-step.html) |

| Middle value | First step | Second step | Audit |
| ------------ | ---------- | ----------- | ----- |
| A            | Same       | Diverges    | Fails |
| B            | Diverges   | Same        | Fails |

### Conclusions and Witnesses

The audit fails under both admissible completions.

Each completion identifies a particular step where the value changes.
That step is a _witness_ to the audit failure.

Reading across the rows, every admissible completion has a failing step.

Reading down the columns, neither step fails in every admissible completion.

**The audit failure is determined.**
**The location of the failure remains undetermined.**

Observing the middle value would locate the failure.

Exploring hypothetical values illustrates what would follow
from each possible observation.
The recorded evidence remains unchanged.

### Scientific Basis

[Operational Identity Experiment 04](https://github.com/structural-explainability/se-theory-operational-identity/blob/main/src/se_theory_operational_identity/models/refinery/README.md#experiment-04-audits-on-partial-and-proposed-surfaces)
supplies the two cases and establishes their scope.

The illuminator compares the recorded computational results
without rerunning the solver.

## Persistence

> Can an additional assumption determine whether two items
> must belong to the same equivalence class?

### Example: Three Photographs, How Many Vehicles?

Three photographs show vehicles entering a facility.

An investigator establishes that:

- The vehicles in photographs 1 and 2 are different.
- The vehicles in photographs 2 and 3 are different.

The available photographic evidence does not establish
whether photographs 1 and 3 show the same vehicle.

Suppose an independent inventory establishes that only two vehicles
could have entered the facility.

Photographs 1 and 3 must therefore show the same vehicle.

If three vehicles were possible, that conclusion would no longer follow.

The photographs have not changed.
The additional information restricts the possible interpretations.

### Structural Representation

The vehicle example illustrates a more general structural question.

Consider three items, numbered 0, 1, and 2.

Two distinctions have been recorded.

- Item 0 is distinct from item 1.
- Item 1 is distinct from item 2.

The relationship between items 0 and 2 has not been specified.

Under the identity criterion being investigated,
items considered identical belong to the same _equivalence class_.

> Must items 0 and 2 belong to the same class?

[**Open the interactive investigation**](class-limit.html)

### Exploring an Additional Assumption

The investigation introduces a restriction on the maximum number
of equivalence classes permitted.

The recorded distinctions remain unchanged.

| At most 2 classes                                                                              | At most 3 classes                                                                                          |
| ---------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| [![Items 0 and 2 must share a class.](assets/screenshots/class-limit-2.png)](class-limit.html) | [![Items 0 and 2 can belong to separate classes.](assets/screenshots/class-limit-3.png)](class-limit.html) |

| Maximum classes permitted | What follows?                                              |
| ------------------------- | ---------------------------------------------------------- |
| 3                         | Items 0 and 2 may belong to the same or different classes. |
| 2                         | Items 0 and 2 must belong to the same class.               |
| 1                         | No grouping satisfies the recorded distinctions.           |

### Evidence and Assumptions

The recorded distinctions alone leave the relationship between
items 0 and 2 undetermined.

With at most two classes, item 1 must occupy a class separate
from both other items.
Items 0 and 2 must therefore share the remaining class.

With at most one class, the recorded distinctions cannot be satisfied.
There are no admissible completions.

**An additional assumption** can **settle an undetermined relationship**
or **eliminate every admissible completion.**

The conclusion depends on the restriction introduced.

Whether that restriction is justified in a particular application
is a separate question.

### Scientific Basis

This investigation draws on
[Persistence](https://github.com/structural-explainability/se-theory-persistence)
research result R5.7.

The example illustrates the limits of reasoning from equivalence laws
and recorded identity and distinction commitments alone.

An additional constraint on the number of equivalence classes
can establish a relationship that those commitments leave undetermined.

## Relationship Between the Investigations

Both investigations examine what follows from partial evidence
under declared conditions.

They differ in what is varied and what remains fixed.

| Aspect                | Operational Identity                    | Persistence                                      |
| --------------------- | --------------------------------------- | ------------------------------------------------ |
| Recorded evidence     | Fixed                                   | Fixed                                            |
| Assumptions           | Fixed                                   | Varied                                           |
| Alternatives examined | Possible values of an unobserved record | Permitted groupings under different class limits |
| Central distinction   | A conclusion and its witnesses          | Recorded evidence and additional assumptions     |

The first investigation illustrates how a conclusion can persist
across admissible completions while its witnesses differ.

The second illustrates how changing the conditions of admissibility
can change which conclusions follow.

Together, they illustrate two fundamental questions
in Structural Explainability.

- Which conclusions follow from the available evidence under the declared assumptions?
- How do those conclusions depend on the assumptions themselves?

## Related Questions

Similar questions arise in data integration, software assurance,
engineering analysis, and other investigations involving incomplete evidence.

- Can a requirement violation be established without locating its source?
- Which relationships remain undetermined under the available evidence?
- Which assumptions are necessary to establish a conclusion?
- Could a different assumption change the conclusion?
- What additional observations would distinguish the remaining possibilities?
- Which assumptions could be violated without producing a detectable
  change in the available observations?

The applicability of these structural relationships across different
domains is an ongoing area of SE research.

## Reproducibility

Both interactive investigations are available directly in a browser.

The following resources support further investigation and independent
reproduction of the visualizations.

- [Commands](commands.md) - regenerate the interactive investigations.
- [Python API](api/index.md) - examine the programmatic interface.
- [Source Repository](https://github.com/structural-explainability/se-illuminator-partial-evidence) - inspect the implementation.
