import typer
from rich.console import Console
from rich.table import Table

from python2backend.core.search import search_topics

console = Console()


def search(query: str = typer.Argument(..., help="Word to look for.")) -> None:
    """Search lessons and topics."""
    results = search_topics(query)
    if not results:
        console.print(f"[yellow]No topics match '{query}'.[/yellow]")
        return
    table = Table(title=f"Results for '{query}'")
    table.add_column("ID", style="cyan")
    table.add_column("Title", style="bold")
    for t in results:
        table.add_row(t.id, t.title)
    console.print(table)
