from rich.console import Console
from rich.panel import Panel

console = Console()


def start() -> None:
    """Introduce the learning journey."""
    console.print(
        Panel.fit(
            "[bold]From Python Beginner to Backend Developer.[/bold]\n\n"
            "Learn with understanding. Practise with discipline. "
            "Build with confidence.\n\n"
            "Run [cyan]python2backend roadmap[/cyan] to see the full path.",
            title="python2backend",
            border_style="green",
        )
    )
