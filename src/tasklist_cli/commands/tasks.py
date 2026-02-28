from __future__ import annotations

import json
from pathlib import Path

import typer

from tasklist_cli.config import get_settings
from tasklist_cli.storage import load_db, next_id, save_db

app = typer.Typer(help="Task management commands")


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


@app.command("clear")
def clear(yes: bool = typer.Option(False, "--yes", help="Confirm delete all tasks")) -> None:
    if not yes:
        raise typer.BadParameter("pass --yes to clear all tasks")

    db_path = Path(get_settings().db_path)
    save_db(db_path, {"tasks": []})
    typer.echo(json.dumps({"cleared": True}))
