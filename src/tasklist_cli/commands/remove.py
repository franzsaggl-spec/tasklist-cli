from __future__ import annotations

import json
from pathlib import Path

import typer

from tasklist_cli.config import get_settings
from tasklist_cli.storage import load_db, save_db


def register(app: typer.Typer) -> None:
    @app.command("remove")
    def remove(task_id: int) -> None:
        db_path = Path(get_settings().db_path)
        db = load_db(db_path)
        new_tasks = [task for task in db["tasks"] if int(task["id"]) != task_id]
        if len(new_tasks) == len(db["tasks"]):
            raise typer.BadParameter(f"task id {task_id} not found")
        db["tasks"] = new_tasks
        save_db(db_path, db)
        typer.echo(json.dumps({"removed": task_id}))
