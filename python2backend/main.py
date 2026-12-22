import typer

from python2backend import __version__
from python2backend.commands.check import check
from python2backend.commands.exercise import exercise
from python2backend.commands.learn import learn, topics
from python2backend.commands.next import next_topic
from python2backend.commands.progress import mark, progress
from python2backend.commands.projects import projects
from python2backend.commands.reset import reset
from python2backend.commands.roadmap import roadmap
from python2backend.commands.search import search
from python2backend.commands.start import start
from python2backend.commands.stats import stats

app = typer.Typer(
    help="From Python beginner to backend developer.",
    no_args_is_help=True,
)

app.command("start")(start)
app.command("roadmap")(roadmap)
app.command("learn")(learn)
app.command("topics")(topics)
app.command("progress")(progress)
app.command("mark")(mark)
app.command("check")(check)
app.command("exercise")(exercise)
app.command("search")(search)
app.command("projects")(projects)
app.command("next")(next_topic)
app.command("reset")(reset)
app.command("stats")(stats)


def version_callback(value: bool) -> None:
    if value:
        typer.echo(f"python2backend {__version__}")
        raise typer.Exit()


@app.callback()
def main(
    version: bool = typer.Option(
        None,
        "--version",
        "-v",
        callback=version_callback,
        is_eager=True,
        help="Show the version and exit.",
    ),
) -> None:
    """python2backend command line interface."""


if __name__ == "__main__":
    app()
