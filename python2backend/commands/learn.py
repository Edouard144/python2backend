from typing import Optional

import typer
from rich.console import Console
from rich.markdown import Markdown
from rich.table import Table

from python2backend.core.dependencies import missing_prerequisites
from python2backend.core.topics import get_topic, load_topics, read_lesson
from python2backend.storage.progress import get_status, set_status

console = Console()


def topics(
    stage: Optional[int] = typer.Option(None, "--stage", "-s", help="Only show this stage."),
) -> None:
    """List all available topics."""
    items = load_topics(stage)
    if not items:
        console.print(
            f"[yellow]No topics found for stage {stage}.[/yellow] "
            "Run `python2backend roadmap` to see available stages."
        )
        return
    table = Table(title="Topics" if stage is None else f"Stage {stage:02d}: Topics")
    table.add_column("Stage", justify="right", style="dim")
    table.add_column("ID", style="cyan")
    table.add_column("Title", style="bold")
    table.add_column("Summary")
    for t in items:
        table.add_row(f"{t.stage:02d}", t.id, t.title, t.summary)
    console.print(table)


def learn(topic_id: str = typer.Argument(..., help="Topic ID, see `topics`.")) -> None:
    """Read a lesson."""
    topic = get_topic(topic_id)
    if topic is None:
        console.print(f"[red]Unknown topic:[/red] {topic_id}. Run `python2backend topics`.")
        raise typer.Exit(code=1)

    missing = missing_prerequisites(topic_id)
    if missing:
        names = ", ".join(t.title for t in missing)
        console.print(f"[yellow]Tip: finish first → {names}[/yellow]\n")

    lesson = read_lesson(topic_id)
    if lesson is None:
        console.print(f"[yellow]{topic.title}[/yellow] is not written yet. Coming soon.")
        return
    console.print(Markdown(lesson))

    if get_status(topic_id) == "not_started":
        set_status(topic_id, "learning")
