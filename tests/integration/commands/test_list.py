from typer.testing import CliRunner

from tasklist_cli.cli import app

runner = CliRunner()


def test_list_pending_and_done_filters(db_path) -> None:
    env = {"TASKLIST_DB_PATH": str(db_path), "TASKLIST_DISABLE_AUTO_UPDATE": "1"}
    runner.invoke(app, ["add", "a"], env=env)
    runner.invoke(app, ["add", "b"], env=env)
    runner.invoke(app, ["done", "1"], env=env)

    done_result = runner.invoke(app, ["list", "--done"], env=env)
    assert done_result.exit_code == 0
    assert '"id": 1' in done_result.stdout or '"id":1' in done_result.stdout

    pending_result = runner.invoke(app, ["list", "--pending"], env=env)
    assert pending_result.exit_code == 0
    assert '"id": 2' in pending_result.stdout or '"id":2' in pending_result.stdout


def test_list_invalid_combined_filters(db_path) -> None:
    result = runner.invoke(
        app,
        ["list", "--done", "--pending"],
        env={"TASKLIST_DB_PATH": str(db_path), "TASKLIST_DISABLE_AUTO_UPDATE": "1"},
    )
    assert result.exit_code == 2


def test_list_handles_empty_db_file(db_path) -> None:
    db_path.write_text("")
    result = runner.invoke(
        app,
        ["list"],
        env={"TASKLIST_DB_PATH": str(db_path), "TASKLIST_DISABLE_AUTO_UPDATE": "1"},
    )
    assert result.exit_code == 0
    assert result.stdout.strip() == "[]"
