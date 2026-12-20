"""Compare supplied divergence witnesses across admissible completions."""

from collections.abc import Mapping
from hashlib import sha256
from pathlib import Path
from string import Template

from se_illumination_kit.investigation import (
    Evidence,
    Finding,
    render_investigation,
    render_provenance,
)

from se_illuminator_partial_evidence._version import __version__


def investigate(
    completions: Mapping[str, frozenset[str]],
    *,
    evidence: Evidence,
    question: str,
    observation: str,
    assumption: str,
    reproduce: str,
) -> str:
    """Compare the existence and uniformity of witnesses in a finite model.

    Args:
        completions: Supplied cases and their complete divergence witness sets.
        evidence: Source metadata for the supplied comparison.
        question: Question about divergence under partial observation.
        observation: What was recorded before considering completions.
        assumption: Conditions defining the supplied set of completions.
        reproduce: Instructions to repeat the analysis.
    """
    if not isinstance(completions, Mapping):
        raise TypeError("Expected a mapping of completions to witness sets")
    if not completions:
        return render_investigation(
            question=question,
            shows="No completions supplied. No comparison is available.",
            limits="Missing cases do not establish an empty admissible space. Even an established empty space gives no audit outcome here.",
            evidence=evidence,
            recorded=[
                Finding("Observation", observation, "Recorded evidence"),
                Finding("Assumption", assumption, "Declared model"),
            ],
            hypotheses={},
            reproduce=reproduce,
        )
    alternatives = {}
    for label, witnesses in completions.items():
        if not isinstance(witnesses, frozenset) or any(
            not isinstance(w, str) or not w.strip() for w in witnesses
        ):
            raise ValueError("Supply a frozenset of nonempty witness IDs")
        alternatives[label] = [
            Finding("Hypothesis", label, assumption),
            Finding(
                "Divergence witnesses",
                ", ".join(sorted(witnesses)) or "None",
                "Supplied for this completion",
            ),
        ]
    common = frozenset.intersection(*completions.values())
    count = sum(bool(w) for w in completions.values())
    total = len(completions)
    outcome = f"{count} of {total} supplied completions have a divergence witness."
    uniform = (
        "Common to every supplied completion: " + ", ".join(sorted(common))
        if common
        else "No single witness works for every supplied completion."
    )
    return render_investigation(
        question=question,
        shows=f"{outcome} {uniform}",
        limits="Only supplied cases are compared. The originating investigation determines admissibility and completeness. This comparison provides computational evidence, not a formal proof.",
        recorded=[
            Finding("Observation", observation, "Recorded evidence"),
            Finding("Assumption", assumption, "Declared model"),
            Finding("Computed result", outcome, "Count of nonempty witness sets"),
            Finding("Computed result", uniform, "Intersection of witness sets"),
        ],
        hypotheses=alternatives,
        evidence=evidence,
        reproduce=reproduce,
    )


def _view(key: str, middle: str, witness: int | None) -> str:
    """Show the recorded chain or one of the two source cases."""

    def edge(step: int) -> str:
        if witness is None:
            kind, result = "unknown", "Unresolved"
        elif step == witness:
            kind, result = "bad", "Diverges"
        else:
            kind, result = "same", "Same"
        return (
            f'<div class="edge {kind}"><span>Step {step}</span>'
            f'<i aria-hidden="true"></i><span>{result}</span></div>'
        )

    if witness is None:
        title = "Conclusion from recorded evidence · Audit fails"
        finding = "A and B differ. At least one step must change, but the observations do not identify it."
        status = "Unobserved"
    else:
        title = f"Hypothetical · Middle = {middle} · Audit fails"
        finding = f"Step {witness} changes from A to B. Step {3 - witness} keeps the same value."
        status = "Hypothetical"
    return f"""<div class="view {key}">
<div class="chain">
<div class="node">Record 1<b>A</b>Observed</div>{edge(1)}
<div class="node middle">Record 2<b>{middle}</b>{status}</div>{edge(2)}
<div class="node">Record 3<b>B</b>Observed</div>
</div>
<div class="reading" id="read-{key}"><b>{title}</b>{finding}</div>
</div>"""


def example() -> str:
    """Render the retrospective cases reported by Operational Identity Experiment 04."""
    folder = Path(__file__).parent
    data = (folder / "sequence.txt").read_bytes()
    template = (folder / "two_step.html").read_bytes()
    # The narrative applies only to this published pair of witness assignments.
    cases = [line.split() for line in data.decode().splitlines()]
    if cases != [["A", "2"], ["B", "1"]]:
        raise ValueError("Expected the two reported Experiment 04 cases")
    views = [_view("recorded", "?", None)]
    rows = []
    for middle, step in cases:
        witness = int(step)
        views.append(_view(middle.lower(), middle, witness))
        cells = "".join(
            '<td class="fail">Diverges</td>' if i == witness else "<td>Same</td>"
            for i in (1, 2)
        )
        rows.append(
            f'<tr class="row-{middle.lower()}"><th scope="row">{middle}</th>'
            f'{cells}<td class="fail">Fails</td></tr>'
        )
    evidence = Evidence(
        schema="Operational Identity · Experiment 04 · Retrospective",
        semantics="Each line in sequence.txt gives a possible middle value and its divergent step. The two lines transcribe the reported results for observed endpoints A and B.",
        records=data,
        inputs={"sequence.txt": sha256(data).hexdigest()},
        code={
            "investigation.py": sha256(Path(__file__).read_bytes()).hexdigest(),
            "two_step.html": sha256(template).hexdigest(),
        },
        generated=f"SE Partial Evidence Illuminator {__version__}",
    )
    return Template(template.decode()).substitute(
        views="".join(views),
        rows="".join(rows),
        count=len(cases),
        provenance=render_provenance(
            evidence, "se-illuminator-partial-evidence --example investigation.html"
        ),
    )
