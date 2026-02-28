from typer.testing import CliRunner

from tasklist_cli.cli import app

runner = CliRunner()


def test_add_json_default(db_path) -> None:
    result = runner.invoke(
        app,
        ["add", "buy milk"],
        env={"TASKLIST_DB_PATH": str(db_path), "TASKLIST_DISABLE_AUTO_UPDATE": "1"},
    )
    assert result.exit_code == 0
    assert '"title": "buy milk"' in result.stdout or '"title":"buy milk"' in result.stdout


def test_add_priority_validation(db_path) -> None:
    result = runner.invoke(
        app,
        ["add", "x", "--priority", "urgent"],
        env={"TASKLIST_DB_PATH": str(db_path), "TASKLIST_DISABLE_AUTO_UPDATE": "1"},
    )
    assert result.exit_code == 2
