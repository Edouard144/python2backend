import typer
from rich.console import Console
from rich.table import Table

from python2backend.core.topics import get_topic, load_topics
from python2backend.storage.progress import STATUSES, all_statuses, set_status

console = Console()


def progress() -> None:
    """Show your learning progress."""
    saved = all_statuses()
    table = Table(title="Learning Progress")
    table.add_column("Topic", style="cyan")
    table.add_column("Status")

    counts = {s: 0 for s in STATUSES}
    for topic in load_topics():
        status = saved.get(topic.id, "not_started")
        counts[status] += 1
        table.add_row(topic.title, status.replace("_", " "))

    console.print(table)
    console.print(
        f"Completed: {counts['completed']} | "
        f"Learning: {counts['learning']} | "
        f"Needs revision: {counts['needs_revision']}"
    )


def mark(
    topic_id: str = typer.Argument(..., help="Topic ID."),
    status: str = typer.Argument(..., help=f"One of: {', '.join(STATUSES)}"),
) -> None:
    """Set the status of a topic."""
    if get_topic(topic_id) is None:
        console.print(f"[red]Unknown topic:[/red] {topic_id}")
        raise typer.Exit(code=1)
    if status not in STATUSES:
        console.print(f"[red]Invalid status.[/red] Use one of: {', '.join(STATUSES)}")
        raise typer.Exit(code=1)
    set_status(topic_id, status)
    console.print(f"[green]{topic_id}[/green] marked as {status.replace('_', ' ')}.")
