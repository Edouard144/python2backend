import typer
from rich.console import Console

from python2backend.storage.database import db_path

console = Console()


def reset(
    yes: bool = typer.Option(False, "--yes", "-y", help="Skip the confirmation."),
) -> None:
    """Delete all saved progress."""
    if not yes:
        typer.confirm("This deletes all your progress. Continue?", abort=True)
    path = db_path()
    if path.exists():
        path.unlink()
    console.print("[green]Progress reset.[/green]")
