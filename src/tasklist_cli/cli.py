import typer

from tasklist_cli.commands.tasks import app as tasks_app
from tasklist_cli.updater import maybe_auto_update

app = typer.Typer(
    add_completion=False,
    no_args_is_help=True,
    help="Simple task list CLI (AI-agent-first output)",
)

app.add_typer(tasks_app)


@app.callback()
def main() -> None:
    maybe_auto_update()


@app.command("version")
def version() -> None:
    from tasklist_cli import __version__

    typer.echo(__version__)


if __name__ == "__main__":
    app()
