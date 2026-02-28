from __future__ import annotations

import json
from pathlib import Path

import typer

from tasklist_cli.config import get_settings
from tasklist_cli.storage import save_db


def register(app: typer.Typer) -> None:
    @app.command("clear")
    def clear(yes: bool = typer.Option(False, "--yes", help="Confirm delete all tasks")) -> None:
        if not yes:
            raise typer.BadParameter("pass --yes to clear all tasks")

        db_path = Path(get_settings().db_path)
        save_db(db_path, {"tasks": []})
        typer.echo(json.dumps({"cleared": True}))
