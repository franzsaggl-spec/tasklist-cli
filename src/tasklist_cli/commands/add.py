from __future__ import annotations

import json
from pathlib import Path

import typer

from tasklist_cli.config import get_settings
from tasklist_cli.storage import load_db, next_id, save_db


def register(app: typer.Typer) -> None:
    @app.command("add")
    def add(
        title: str,
        priority: str = typer.Option("normal", "--priority", help="low|normal|high"),
        json_output: bool = typer.Option(True, "--json/--no-json", help="Machine-readable output"),
    ) -> None:
        if priority not in {"low", "normal", "high"}:
            raise typer.BadParameter("priority must be one of: low, normal, high")

        db_path = Path(get_settings().db_path)
        db = load_db(db_path)
        task = {"id": next_id(db["tasks"]), "title": title, "done": False, "priority": priority}
        db["tasks"].append(task)
        save_db(db_path, db)

        if json_output:
            typer.echo(json.dumps(task))
        else:
            typer.echo(f"Added task #{task['id']}: {title}")
