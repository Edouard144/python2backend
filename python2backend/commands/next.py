import typer
from rich.console import Console

from python2backend.core.dependencies import next_topics

console = Console()


def next_topic() -> None:
    """Show the single best topic to learn next."""
    upcoming = next_topics()
    if not upcoming:
        console.print("[green]Nothing left to learn right now. Great work![/green]")
        return
    topic = upcoming[0]
    console.print(f"[bold]Next up:[/bold] [cyan]{topic.id}[/cyan]: {topic.title}")
    console.print(f"Run [cyan]python2backend learn {topic.id}[/cyan] to start.")
