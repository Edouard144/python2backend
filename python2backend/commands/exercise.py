import typer
from rich.console import Console

from python2backend.core.exercises import get_exercise

console = Console()


def exercise(topic_id: str = typer.Argument(..., help="Topic ID with an exercise.")) -> None:
    """Try an interactive exercise for a topic."""
    item = get_exercise(topic_id)
    if item is None:
        console.print(
            f"[yellow]No exercise is available for {topic_id} yet.[/yellow] "
            "Run `python2backend topics` to choose a topic."
        )
        raise typer.Exit(code=1)

    console.print(item.prompt)
    answer = typer.prompt("Your answer").strip()
    if answer.casefold() == item.answer.strip().casefold():
        console.print(f"[green]Correct![/green] {item.explanation}")
        return

    console.print(f"[yellow]Not quite.[/yellow] Hint: {item.hint}")
    console.print(f"Answer: {item.answer}. {item.explanation}")
