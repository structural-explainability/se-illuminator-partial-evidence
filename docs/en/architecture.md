# Architecture

## Operational Identity

Domain applications supply the admissible completions and their divergence witnesses.
The illuminator counts completions with a witness and intersects the witness sets using stable identifiers.
Only the supplied possibilities enter the comparison.
An omitted possibility can change both conclusions.

[SE Illumination Kit](https://github.com/structural-explainability/se-illumination-kit) provides shared provenance and a page for comparing supplied witness sets.
[SE Visualization Kit](https://github.com/structural-explainability/se-visualization-kit) develops reusable visual representations and interactions.

A missing witness set and an empty set have different meanings.
Supply an empty set only when the completion has no divergence witness.

## Reading the Three-Record Investigation

The source reports an unresolved propagation result for each step.
That computational result alone leaves open whether a more complete calculation would identify the failing step.
Two admissible completions with different witnesses establish underdetermination in this example.

The illuminator transcribes the two reported cases and displays the observations separately from hypothetical choices.
The originating investigation establishes the closed domain and the failure criterion.
The comparison is computational evidence for this finite example.
It does not constitute a formal proof.

## Persistence

The [Persistence scenario](https://github.com/structural-explainability/se-theory-persistence/blob/main/src/se_theory_persistence/models/z3/scenarios/class_limit.toml) supplies the three items, the two distinctions, and the two-class constraint.
The example lists the two groupings consistent with the distinctions before imposing a limit.
Changing the limit filters those groupings without changing the evidence.
The one-class case has no admissible grouping and yields no judgment about the endpoints.
