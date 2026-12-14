from rich.console import Console
from rich.table import Table

from python2backend.core.curriculum import load_stages

console = Console()


def roadmap() -> None:
    """Display all learning stages."""
    table = Table(title="Learning Roadmap", show_lines=True)
    table.add_column("Stage", justify="right", style="cyan")
    table.add_column("Title", style="bold")
    table.add_column("Objective")

    for stage in load_stages():
        table.add_row(f"{stage.id:02d}", stage.title, stage.objective)

    console.print(table)
