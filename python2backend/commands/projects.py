from typing import Optional

import typer
from rich.console import Console
from rich.markdown import Markdown
from rich.table import Table

from python2backend.core.projects import is_unlocked, load_projects
from python2backend.storage.progress import all_statuses

console = Console()


def projects(project_id: Optional[str] = typer.Argument(None, help="Project ID to open.")) -> None:
    """Explore practical projects."""
    items = load_projects()
    if project_id is not None:
        project = next((item for item in items if item.id == project_id), None)
        if project is None:
            console.print(
                f"[red]Unknown project:[/red] {project_id}. "
                "Run `python2backend projects`."
            )
            raise typer.Exit(code=1)
        if not is_unlocked(project):
            saved = all_statuses()
            missing = [
                topic_id for topic_id in project.requires if saved.get(topic_id) != "completed"
            ]
            console.print(
                f"[yellow]{project.title} is locked.[/yellow] "
                "Complete these lessons first:"
            )
            for topic_id in missing:
                console.print(f"  [cyan]{topic_id}[/cyan] - run `python2backend learn {topic_id}`")
            console.print("Mark a lesson complete with `python2backend mark <topic> completed`.")
            raise typer.Exit(code=1)
        if not project.guide:
            console.print(f"[yellow]A guide for {project.title} is not available yet.[/yellow]")
            raise typer.Exit(code=1)
        console.print(Markdown(project.guide))
        return

    table = Table(title="Practical Projects", show_lines=True)
    table.add_column("ID", style="cyan")
    table.add_column("Project", style="bold")
    table.add_column("Description")
    table.add_column("Status")
    for p in items:
        status = "[green]unlocked[/green]" if is_unlocked(p) else "[yellow]locked[/yellow]"
        table.add_row(p.id, p.title, p.description, status)
    console.print(table)
