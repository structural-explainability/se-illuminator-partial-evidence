"""Explore the two partitions in the Persistence class-limit example."""

from hashlib import sha256
from pathlib import Path
from string import Template

from se_illumination_kit.investigation import Evidence, render_provenance

from se_illuminator_partial_evidence._version import __version__


def _panel(limit: int | None, cases: list[str]) -> str:
    """Filter the two supplied partitions by their class count."""
    cards = []
    remaining = 0
    for case in cases:
        groups = case.split()
        allowed = limit is None or len(groups) <= limit
        remaining += allowed
        status = "Allowed" if allowed else "Excluded"
        diagram = "".join(
            '<span class="group">'
            + "".join(f"<b>{item}</b>" for item in group)
            + "</span>"
            for group in groups
        )
        relation = "Together" if len(groups) == 2 else "Separate"
        description = (
            "0 and 2 share a class. 1 is alone."
            if len(groups) == 2
            else "Each item is in its own class."
        )
        cards.append(f"""<article class="{"yes" if allowed else "no"}">
<div class="bar"><h3>{relation}</h3><strong>{status}</strong></div>
<div class="diagram" aria-hidden="true">{diagram}</div>
<p>{description}</p><small>{len(groups)} classes needed</small></article>""")
    judgment, reason = [
        (
            "No admissible grouping",
            "Even 0 and 1 must be apart. One class contradicts the evidence, so there is no endpoint judgment.",
        ),
        (
            "Forced together",
            "Item 1 needs its own class. With only one other class available, 0 and 2 must share it.",
        ),
        (
            "Still open",
            "Both groupings satisfy the distinctions. They give opposite answers for 0 and 2.",
        ),
    ][remaining]
    label = f"At most {limit}" if limit else "No limit"
    key = limit or 0
    return f"""<input type="radio" id="c{key}" name="limit" aria-describedby="result{key}"{" checked" if not limit else ""}>
<label for="c{key}">{label}</label>
<section class="view">
<div class="pair">{"".join(cards)}</div>
<div class="reading" id="result{key}"><span>{label} · {remaining} of 2 allowed</span>
<h2>{judgment}</h2><p>{reason}</p></div></section>"""


def class_limit() -> str:
    """Render the fixed three-item Persistence investigation as offline HTML."""
    folder = Path(__file__).parent
    data = (folder / "partitions.txt").read_bytes()
    cases = data.decode().splitlines()
    if cases != ["02 1", "0 1 2"]:
        raise ValueError("Unexpected partitions for Persistence R5.7")
    template = (folder / "class_limit.html").read_bytes()
    evidence = Evidence(
        schema="Persistence · Class limit · R5.7",
        semantics="Each line is one grouping of the three items. Spaces separate classes. The two rows encode the possibilities before applying a limit.",
        records=cases,
        inputs={"partitions.txt": sha256(data).hexdigest()},
        code={
            "class_limit.py": sha256(Path(__file__).read_bytes()).hexdigest(),
            "class_limit.html": sha256(template).hexdigest(),
        },
        generated=f"SE Partial Evidence Illuminator {__version__}",
    )
    return Template(template.decode()).substitute(
        panels="".join(_panel(n, cases) for n in (None, 3, 2, 1)),
        provenance=render_provenance(
            evidence, "se-illuminator-partial-evidence --class-limit class-limit.html"
        ),
    )
