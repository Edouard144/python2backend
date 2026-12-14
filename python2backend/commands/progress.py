from typing import Optional

import typer
from rich.console import Console
from rich.table import Table

from python2backend.core.curriculum import load_stages
from python2backend.core.topics import get_topic, load_topics
from python2backend.storage.progress import STATUSES, all_statuses, set_status

console = Console()


def progress(
    stage: Optional[int] = typer.Option(None, "--stage", "-s", help="Show topics of one stage."),
) -> None:
    """Show your learning progress."""
    saved = all_statuses()
    all_topics = load_topics()

    summary = Table(title="Learning Progress")
    summary.add_column("Stage", justify="right", style="cyan")
    summary.add_column("Title", style="bold")
    summary.add_column("Done", justify="right")
    for s in load_stages():
        in_stage = [t for t in all_topics if t.stage == s.id]
        if not in_stage:
            summary.add_row(f"{s.id:02d}", s.title, "[dim]coming soon[/dim]")
            continue
        done = sum(1 for t in in_stage if saved.get(t.id) == "completed")
        summary.add_row(f"{s.id:02d}", s.title, f"{done * 100 // len(in_stage)}%")
    console.print(summary)

    counts = {s: 0 for s in STATUSES}
    for t in all_topics:
        counts[saved.get(t.id, "not_started")] += 1
    console.print(
        f"Completed: {counts['completed']} | "
        f"Learning: {counts['learning']} | "
        f"Needs revision: {counts['needs_revision']}"
    )

    if stage is not None:
        table = Table(title=f"Stage {stage:02d}: Topics")
        table.add_column("Topic", style="cyan")
        table.add_column("Status")
        for t in load_topics(stage):
            table.add_row(t.title, saved.get(t.id, "not_started").replace("_", " "))
        console.print(table)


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
