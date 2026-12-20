# API Reference

The evidence representation is experimental.
Use the same identifier for the same step across all supplied completions.
Pass a complete witness set for each case.
An empty set means that case has no divergence witness.
Do not use it for an unresolved computation.

An empty mapping returns a page explaining that no comparison is available.
The illuminator cannot infer that no admissible completion exists from missing input.
Only the source investigation can establish completeness.

::: se_illuminator_partial_evidence.investigation

::: se_illuminator_partial_evidence.class_limit
