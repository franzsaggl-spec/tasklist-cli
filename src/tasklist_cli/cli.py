import typer

from tasklist_cli.commands import register_commands
from tasklist_cli.updater import maybe_auto_update

app = typer.Typer(
    add_completion=False,
    no_args_is_help=True,
    help="Simple task list CLI",
)

register_commands(app)


@app.callback()
def main() -> None:
    maybe_auto_update()


@app.command("version")
def version() -> None:
    from tasklist_cli import __version__

    typer.echo(__version__)


if __name__ == "__main__":
    app()
