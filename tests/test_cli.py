"""Check the installed package and its command surface."""

from importlib.metadata import version
import sys

import pytest

from se_illuminator_partial_evidence import cli
from se_illuminator_partial_evidence._version import __version__

COMMAND = "se-illuminator-partial-evidence"


def test_package_version_matches_distribution():
    assert __version__ == version(COMMAND)


@pytest.mark.parametrize("option", ["--help", "--version"])
def test_information_options(option, monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", [COMMAND, option])
    with pytest.raises(SystemExit) as result:
        cli.main()
    assert result.value.code == 0
    out, err = capsys.readouterr()
    assert not err
    if option == "--version":
        assert out.strip() == f"{COMMAND} {version(COMMAND)}"
    else:
        assert COMMAND in out
        assert "--help" in out
        assert "--version" in out


@pytest.mark.parametrize("argument", ["render", "--unknown", "--ver"])
def test_unsupported_argument(argument, monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", [COMMAND, argument])
    with pytest.raises(SystemExit) as result:
        cli.main()
    assert result.value.code == 2
    out, err = capsys.readouterr()
    assert not out
    assert argument in err
