from pytest import MonkeyPatch
from typer.testing import CliRunner

from tasklist_cli.cli import app

runner = CliRunner()


def test_help() -> None:
    result = runner.invoke(app, ["--help"])
    assert result.exit_code == 0
    assert "Simple task list CLI" in result.stdout


def test_help_with_auto_update_disabled(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.setenv("TASKLIST_DISABLE_AUTO_UPDATE", "1")
    result = runner.invoke(app, ["--help"])
    assert result.exit_code == 0
