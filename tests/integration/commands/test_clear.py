from typer.testing import CliRunner

from tasklist_cli.cli import app

runner = CliRunner()


def test_clear_requires_yes(db_path) -> None:
    result = runner.invoke(
        app,
        ["clear"],
        env={"TASKLIST_DB_PATH": str(db_path), "TASKLIST_DISABLE_AUTO_UPDATE": "1"},
    )
    assert result.exit_code == 2


def test_clear_yes(db_path) -> None:
    env = {"TASKLIST_DB_PATH": str(db_path), "TASKLIST_DISABLE_AUTO_UPDATE": "1"}
    runner.invoke(app, ["add", "a"], env=env)
    result = runner.invoke(app, ["clear", "--yes"], env=env)
    assert result.exit_code == 0
    assert '"cleared": true' in result.stdout or '"cleared":true' in result.stdout
