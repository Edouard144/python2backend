import typer

from python2backend import __version__

app = typer.Typer(
    help="From Python beginner to backend developer.",
    no_args_is_help=True,
)


def version_callback(value: bool) -> None:
    if value:
        typer.echo(f"python2backend {__version__}")
        raise typer.Exit()


@app.callback()
def main(
    version: bool = typer.Option(
        None, "--version", "-v", callback=version_callback, is_eager=True,
        help="Show the version and exit.",
    ),
) -> None:
    """python2backend command line interface."""


if __name__ == "__main__":
    app()
