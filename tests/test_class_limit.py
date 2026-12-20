"""Check the four class limits and the export command."""

import sys

import pytest

from se_illuminator_partial_evidence import cli
from se_illuminator_partial_evidence.class_limit import class_limit


@pytest.mark.parametrize(
    ("key", "count", "decision"),
    [
        (0, 2, "Still open"),
        (3, 2, "Still open"),
        (2, 1, "Forced together"),
        (1, 0, "No admissible grouping"),
    ],
)
def test_limits(key, count, decision):
    panel = class_limit().split(f'id="c{key}"')[1].split("</section>")[0]
    assert panel.count(">Allowed<") == count
    assert f"{count} of 2 allowed" in panel
    assert decision in panel
    if key == 2:
        assert "Together</h3><strong>Allowed" in panel
        assert "Separate</h3><strong>Excluded" in panel


def test_export(monkeypatch, tmp_path):
    path = tmp_path / "limit.html"
    monkeypatch.setattr(sys, "argv", ["pe", "--class-limit", str(path)])
    cli.main()
    assert path.read_text(encoding="utf8") == class_limit()
    with pytest.raises(SystemExit):
        cli.main()
    monkeypatch.setattr(
        sys, "argv", ["pe", "--class-limit", str(path), "--example", str(path)]
    )
    with pytest.raises(SystemExit):
        cli.main()
    assert path.read_text(encoding="utf8") == class_limit()
