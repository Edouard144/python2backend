from typing import Optional

import typer
from rich.console import Console

from python2backend.core.dependencies import missing_prerequisites, next_topics
from python2backend.core.topics import get_topic

console = Console()


def check(
    topic_id: Optional[str] = typer.Argument(None, help="Topic ID (optional)."),
) -> None:
    """Check prerequisites, or see what to learn next."""
    if topic_id is None:
        upcoming = next_topics()
        if not upcoming:
            console.print("[green]All topics completed. Great work![/green]")
            return
        console.print("[bold]Ready to learn:[/bold]")
        for t in upcoming:
            console.print(f"  [cyan]{t.id}[/cyan]: {t.title}")
        return

    if get_topic(topic_id) is None:
        console.print(
            f"[red]Unknown topic:[/red] {topic_id}. Run `python2backend topics` "
            "to see valid topic IDs."
        )
        raise typer.Exit(code=1)

    missing = missing_prerequisites(topic_id)
    if not missing:
        console.print(f"[green]You are ready for {topic_id}.[/green]")
        return
    console.print(f"[yellow]Finish these first for {topic_id}:[/yellow]")
    for t in missing:
        console.print(f"  [cyan]{t.id}[/cyan]: {t.title}")
