from typer.testing import CliRunner

from tasklist_cli.cli import app

runner = CliRunner()


def test_done_marks_task(db_path) -> None:
    env = {"TASKLIST_DB_PATH": str(db_path), "TASKLIST_DISABLE_AUTO_UPDATE": "1"}
    runner.invoke(app, ["add", "a"], env=env)
    result = runner.invoke(app, ["done", "1"], env=env)
    assert result.exit_code == 0
    assert '"done": true' in result.stdout or '"done":true' in result.stdout


def test_done_missing_task(db_path) -> None:
    result = runner.invoke(
        app,
        ["done", "99"],
        env={"TASKLIST_DB_PATH": str(db_path), "TASKLIST_DISABLE_AUTO_UPDATE": "1"},
    )
    assert result.exit_code == 2
