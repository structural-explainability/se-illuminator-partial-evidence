# SE Partial Evidence Illuminator

[![PyPI](https://img.shields.io/pypi/v/se-illuminator-partial-evidence?logo=pypi&label=pypi)](https://pypi.org/project/se-illuminator-partial-evidence/)
[![Docs Site](https://img.shields.io/badge/docs-site-blue?logo=github)](https://structural-explainability.github.io/se-illuminator-partial-evidence/)
[![Repo](https://img.shields.io/badge/repo-GitHub-black?logo=github)](https://github.com/structural-explainability/se-illuminator-partial-evidence)
[![Python versions](https://img.shields.io/pypi/pyversions/se-illuminator-partial-evidence?logo=python)](https://pypi.org/project/se-illuminator-partial-evidence/)
[![uv managed](https://img.shields.io/badge/uv-managed-DE5FE9?logo=uv)](https://docs.astral.sh/uv/)
[![ty type checked](https://img.shields.io/badge/ty-type_checked-DE5FE9)](https://docs.astral.sh/ty/)
[![Zensical docs](https://img.shields.io/badge/Zensical-docs-blue)](https://zensical.org/)
[![License](https://img.shields.io/badge/license-MIT-yellow.svg)](https://github.com/structural-explainability/se-illuminator-partial-evidence/blob/main/LICENSE)

[![CI](https://github.com/structural-explainability/se-illuminator-partial-evidence/actions/workflows/ci-python-zensical.yml/badge.svg?branch=main)](https://github.com/structural-explainability/se-illuminator-partial-evidence/actions/workflows/ci-python-zensical.yml)
[![Docs-Deploy](https://github.com/structural-explainability/se-illuminator-partial-evidence/actions/workflows/deploy-zensical.yml/badge.svg?branch=main)](https://github.com/structural-explainability/se-illuminator-partial-evidence/actions/workflows/deploy-zensical.yml)
[![Pre-Release](https://github.com/structural-explainability/se-illuminator-partial-evidence/actions/workflows/pre-release.yml/badge.svg?branch=main)](https://github.com/structural-explainability/se-illuminator-partial-evidence/actions/workflows/pre-release.yml)
[![Release](https://github.com/structural-explainability/se-illuminator-partial-evidence/actions/workflows/release-pypi.yml/badge.svg)](https://github.com/structural-explainability/se-illuminator-partial-evidence/actions/workflows/release-pypi.yml)
[![Links](https://github.com/structural-explainability/se-illuminator-partial-evidence/actions/workflows/links.yml/badge.svg?branch=main)](https://github.com/structural-explainability/se-illuminator-partial-evidence/actions/workflows/links.yml)
[![Dependabot](https://img.shields.io/badge/Dependabot-enabled-brightgreen.svg)](https://github.com/structural-explainability/se-illuminator-partial-evidence/security)

> Investigate which conclusions and witnesses persist
> across admissible completions of partial evidence.

Try both investigations in a browser without installing Python.

- [Change the missing value and see which step diverges](https://structural-explainability.github.io/se-illuminator-partial-evidence/en/two-step.html)
- [Change the class limit and see when two items must stay together](https://structural-explainability.github.io/se-illuminator-partial-evidence/en/class-limit.html)

## Operational Identity · Experiment 04

Can we know a step diverges without knowing which step?

| Middle value A | Middle value B |
| --- | --- |
| [![A to A to B. The second step changes.](https://raw.githubusercontent.com/structural-explainability/se-illuminator-partial-evidence/main/docs/en/assets/screenshots/two-step-middle-a.png)](https://structural-explainability.github.io/se-illuminator-partial-evidence/en/two-step.html) | [![A to B to B. The first step changes.](https://raw.githubusercontent.com/structural-explainability/se-illuminator-partial-evidence/main/docs/en/assets/screenshots/two-step-middle-b.png)](https://structural-explainability.github.io/se-illuminator-partial-evidence/en/two-step.html) |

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

[Explore the interactive example](https://structural-explainability.github.io/se-illuminator-partial-evidence/en/two-step.html) in your browser.

## Persistence · R5.7

When must 0 and 2 share a class?

| At most 2 classes | At most 3 classes |
| --- | --- |
| [![Items 0 and 2 must share a class.](https://raw.githubusercontent.com/structural-explainability/se-illuminator-partial-evidence/main/docs/en/assets/screenshots/class-limit-2.png)](https://structural-explainability.github.io/se-illuminator-partial-evidence/en/class-limit.html) | [![Items 0 and 2 can belong to separate classes.](https://raw.githubusercontent.com/structural-explainability/se-illuminator-partial-evidence/main/docs/en/assets/screenshots/class-limit-3.png)](https://structural-explainability.github.io/se-illuminator-partial-evidence/en/class-limit.html) |

Item 1 must be separate from both neighbors.
Change the maximum number of classes to see when the neighbors must be grouped together and when no grouping is possible.

[Explore the class-limit investigation](https://structural-explainability.github.io/se-illuminator-partial-evidence/en/class-limit.html) in your browser.

## Command-line usage

From a checkout with Python 3.15 and uv, run the following commands.

```shell
uv run se-illuminator-partial-evidence --help
uv run se-illuminator-partial-evidence --version
uv run se-illuminator-partial-evidence --example investigation.html
uv run se-illuminator-partial-evidence --class-limit class-limit.html
```

Open `investigation.html` in a browser.
Select either hypothetical middle value to inspect its witness.
With a keyboard, press Tab to reach the configuration controls and use the arrow keys to switch views.
Choose **Restore recorded view** to return to the original evidence.

Open `class-limit.html` and select a maximum number of classes.
Choose **No limit** to restore the unconstrained comparison.
Use a new filename for each export to preserve earlier investigations.

## Responsibilities

Domain applications supply the admissible completions and their divergence witnesses.
The illuminator counts completions with a witness and intersects the witness sets using stable identifiers.
Only the supplied possibilities enter the comparison.
An omitted possibility can change both conclusions.

[SE Illumination Kit](https://github.com/structural-explainability/se-illumination-kit) provides shared provenance and a page for comparing supplied witness sets.
[SE Visualization Kit](https://github.com/structural-explainability/se-visualization-kit) develops reusable visual representations and interactions.

---

## Authority Manifest

[.accountability/surfaces.toml](https://github.com/structural-explainability/se-illuminator-partial-evidence/blob/main/.accountability/surfaces.toml)

## Changelog

[CHANGELOG.md](https://github.com/structural-explainability/se-illuminator-partial-evidence/blob/main/CHANGELOG.md)

## Citation

[CITATION.cff](https://github.com/structural-explainability/se-illuminator-partial-evidence/blob/main/CITATION.cff)

## Documentation

[SE Partial Evidence Illuminator Documentation](https://structural-explainability.github.io/se-illuminator-partial-evidence/)

## Documentation Source

[docs/en](https://github.com/structural-explainability/se-illuminator-partial-evidence/tree/main/docs/en)

## License

[MIT](https://github.com/structural-explainability/se-illuminator-partial-evidence/blob/main/LICENSE)

## Repository

[se-illuminator-partial-evidence](https://github.com/structural-explainability/se-illuminator-partial-evidence)

## Repository Manifest

[SE_MANIFEST.toml](https://github.com/structural-explainability/se-illuminator-partial-evidence/blob/main/SE_MANIFEST.toml)
