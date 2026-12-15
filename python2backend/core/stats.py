import typer
from rich.console import Console
from rich.table import Table

from python2backend.core.curriculum import load_stages
from python2backend.core.topics import load_topics
from python2backend.storage.progress import STATUSES, all_statuses

console = Console()


def compute_stats() -> dict:
    """Return learning statistics as a dict."""
    saved = all_statuses()
    all_topics = load_topics()

    total = len(all_topics)
    completed = sum(1 for t in all_topics if saved.get(t.id) == "completed")
    learning = sum(1 for t in all_topics if saved.get(t.id) == "learning")
    needs_revision = sum(1 for t in all_topics if saved.get(t.id) == "needs_revision")
    not_started = total - completed - learning - needs_revision

    lessons_written = sum(1 for t in all_topics if _has_lesson_file(t.id))

    return {
        "topics": total,
        "completed": completed,
        "learning": learning,
        "needs_revision": needs_revision,
        "not_started": not_started,
        "lessons_written": lessons_written,
    }


def _has_lesson_file(topic_id: str) -> bool:
    """Check if a lesson file exists for the topic."""
    from importlib import resources
    folder = resources.files("python2backend") / "content" / "python"
    return (folder / f"{topic_id}.md").is_file()


def stats() -> None:
    """Show learning statistics."""
    data = compute_stats()

    overall = Table(title="Overall Statistics")
    overall.add_column("Metric", style="cyan")
    overall.add_column("Value", justify="right", style="bold")

    overall.add_row("Total topics", str(data["topics"]))
    overall.add_row("Completed", f"{data['completed']} ({data['completed'] * 100 // data['topics'] if data['topics'] else 0}%)")
    overall.add_row("Learning", f"{data['learning']} ({data['learning'] * 100 // data['topics'] if data['topics'] else 0}%)")
    overall.add_row("Needs revision", f"{data['needs_revision']} ({data['needs_revision'] * 100 // data['topics'] if data['topics'] else 0}%)")
    overall.add_row("Not started", f"{data['not_started']} ({data['not_started'] * 100 // data['topics'] if data['topics'] else 0}%)")
    console.print(overall)

    for s in load_stages():
        in_stage = [t for t in load_topics() if t.stage == s.id]
        if not in_stage:
            continue
        saved = all_statuses()
        done = sum(1 for t in in_stage if saved.get(t.id) == "completed")
        stage_table = Table(title=f"Stage {s.id:02d}: {s.title}")
        stage_table.add_column("Metric", style="cyan")
        stage_table.add_column("Value", justify="right", style="bold")
        stage_table.add_row("Total", str(len(in_stage)))
        stage_table.add_row("Completed", f"{done} ({done * 100 // len(in_stage)}%)")
        stage_table.add_row("Learning", str(sum(1 for t in in_stage if saved.get(t.id) == "learning")))
        stage_table.add_row("Needs revision", str(sum(1 for t in in_stage if saved.get(t.id) == "needs_revision")))
        stage_table.add_row("Not started", str(len(in_stage) - done - sum(1 for t in in_stage if saved.get(t.id) == "learning") - sum(1 for t in in_stage if saved.get(t.id) == "needs_revision")))
        console.print(stage_table)

    by_status = Table(title="By Status")
    by_status.add_column("Status", style="cyan")
    by_status.add_column("Count", justify="right")
    by_status.add_column("Topics")
    for status in STATUSES:
        topics_in_status = [t.id for t in load_topics() if all_statuses().get(t.id) == status]
        by_status.add_row(status.replace("_", " ").title(), str(len(topics_in_status)), ", ".join(topics_in_status) if topics_in_status else "[dim]none[/dim]")
    console.print(by_status)