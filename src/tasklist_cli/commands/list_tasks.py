from __future__ import annotations

import json
from pathlib import Path

import typer

from tasklist_cli.config import get_settings
from tasklist_cli.storage import load_db


def register(app: typer.Typer) -> None:
    @app.command("list")
    def list_tasks(
        done: bool = typer.Option(False, "--done", help="Show only done tasks"),
        pending: bool = typer.Option(False, "--pending", help="Show only pending tasks"),
        json_output: bool = typer.Option(True, "--json/--no-json", help="Machine-readable output"),
    ) -> None:
        if done and pending:
            raise typer.BadParameter("choose either --done or --pending, not both")

        db = load_db(Path(get_settings().db_path))
        tasks = db["tasks"]
        if done:
            tasks = [task for task in tasks if task["done"]]
        if pending:
            tasks = [task for task in tasks if not task["done"]]

        if json_output:
            typer.echo(json.dumps(tasks))
        else:
            if not tasks:
                typer.echo("No tasks")
                return
            for task in tasks:
                mark = "x" if task["done"] else " "
                typer.echo(f"[{mark}] {task['id']}: {task['title']} ({task['priority']})")
