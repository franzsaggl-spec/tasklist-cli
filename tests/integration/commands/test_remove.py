from typer.testing import CliRunner

from tasklist_cli.cli import app

runner = CliRunner()


def test_remove_task(db_path) -> None:
    env = {"TASKLIST_DB_PATH": str(db_path), "TASKLIST_DISABLE_AUTO_UPDATE": "1"}
    runner.invoke(app, ["add", "a"], env=env)
    result = runner.invoke(app, ["remove", "1"], env=env)
    assert result.exit_code == 0
    assert '"removed": 1' in result.stdout or '"removed":1' in result.stdout


def test_remove_missing_task(db_path) -> None:
    result = runner.invoke(
        app,
        ["remove", "7"],
        env={"TASKLIST_DB_PATH": str(db_path), "TASKLIST_DISABLE_AUTO_UPDATE": "1"},
    )
    assert result.exit_code == 2
