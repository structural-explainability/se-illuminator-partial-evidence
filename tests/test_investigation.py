"""Check the finite witness comparison and the installed example."""

import sys

import pytest
from se_illumination_kit.investigation import Evidence

from se_illuminator_partial_evidence import cli
from se_illuminator_partial_evidence.investigation import investigate


def test_example(monkeypatch, tmp_path):
    out = tmp_path / "case.html"
    monkeypatch.setattr(sys, "argv", ["pe", "--example", str(out)])
    cli.main()
    page = out.read_text(encoding="utf8")
    assert "2 of 2 completions fail" in page
    assert "No single witness" in page and "mathematical underdetermination" in page
    assert "Middle = A · Audit fails</b>Step 2 changes" in page
    assert "Middle = B · Audit fails</b>Step 1 changes" in page
    assert page.count('class="fail">Diverges') == 2
    assert 'id="recorded"' in page and 'id="read-recorded"' in page
    assert "Unobserved" in page and "Hypothetical" in page
    assert "no formal proof" in page and "Experiment 04" in page
    with pytest.raises(SystemExit):
        cli.main()
    assert out.read_text(encoding="utf8") == page


def _render(cases):
    return investigate(
        cases,
        evidence=Evidence("test", "test", cases, {"a": "a" * 64}, {"b": "b" * 64}),
        question="Which step?",
        observation="Unknown",
        assumption="Finite",
        reproduce="Test",
    )


def test_common_witness():
    assert "Common to every supplied completion: x" in _render(
        {"A": frozenset({"x", "y"}), "B": frozenset({"x"})}
    )


def test_unwitnessed_completion():
    assert "1 of 2" in _render({"A": frozenset(), "B": frozenset({"x"})})


@pytest.mark.parametrize("cases", [{"A": "x"}, {"A": frozenset({""})}])
def test_invalid_cases(cases):
    with pytest.raises(ValueError):
        _render(cases)


def test_no_cases_is_not_a_negative_result():
    page = _render({})
    assert "No comparison is available" in page
    assert "0 of 0" not in page and "No single witness" not in page
    assert _render({"A": frozenset()}).count("0 of 1") > 0


def test_supplied_scope():
    page = _render({"A": frozenset({"step"})})
    assert "Only supplied cases" in page
    assert "formal proof" in page


def test_unknown_witnesses_are_not_empty_sets():
    with pytest.raises(ValueError):
        _render({"A": None})


def test_invalid_input_is_not_an_empty_mapping():
    with pytest.raises(TypeError):
        _render(None)
