import typer

from tasklist_cli.commands.add import register as register_add
from tasklist_cli.commands.clear import register as register_clear
from tasklist_cli.commands.done import register as register_done
from tasklist_cli.commands.list_tasks import register as register_list
from tasklist_cli.commands.remove import register as register_remove


def register_commands(app: typer.Typer) -> None:
    register_add(app)
    register_list(app)
    register_done(app)
    register_remove(app)
    register_clear(app)
