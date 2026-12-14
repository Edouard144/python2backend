from rich.console import Console
from rich.table import Table

from python2backend.core.projects import is_unlocked, load_projects

console = Console()


def projects() -> None:
    """Explore practical projects."""
    table = Table(title="Practical Projects", show_lines=True)
    table.add_column("ID", style="cyan")
    table.add_column("Project", style="bold")
    table.add_column("Description")
    table.add_column("Status")
    for p in load_projects():
        status = "[green]unlocked[/green]" if is_unlocked(p) else "[yellow]locked[/yellow]"
        table.add_row(p.id, p.title, p.description, status)
    console.print(table)
