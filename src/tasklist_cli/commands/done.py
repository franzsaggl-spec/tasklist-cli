from __future__ import annotations

import json
from pathlib import Path

import typer

from tasklist_cli.config import get_settings
from tasklist_cli.storage import load_db, save_db


def register(app: typer.Typer) -> None:
    @app.command("done")
    def mark_done(task_id: int) -> None:
        db_path = Path(get_settings().db_path)
        db = load_db(db_path)
        for task in db["tasks"]:
            if int(task["id"]) == task_id:
                task["done"] = True
                save_db(db_path, db)
                typer.echo(json.dumps(task))
                return

        raise typer.BadParameter(f"task id {task_id} not found")
