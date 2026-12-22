from pathlib import Path

from typer.testing import CliRunner

from python2backend.core.exercises import get_exercise
from python2backend.main import app

runner = CliRunner()


def test_exercise_is_available_from_variables_lesson():
    lesson = Path("python2backend/content/python/variables.md").read_text(encoding="utf-8")
    assert "python2backend exercise variables" in lesson
    assert get_exercise("variables") is not None


def test_exercise_accepts_correct_answer():
    result = runner.invoke(app, ["exercise", "variables"], input="18\n")

    assert result.exit_code == 0
    assert "Correct!" in result.output
    assert "most recently assigned value" in result.output


def test_exercise_explains_incorrect_answer_without_running_it():
    result = runner.invoke(app, ["exercise", "variables"], input="print(18)\n")

    assert result.exit_code == 0
    assert "Not quite." in result.output
    assert "second assignment replaces" in result.output
    assert "Answer: 18" in result.output


def test_unavailable_exercise_suggests_topics():
    result = runner.invoke(app, ["exercise", "loops"])

    assert result.exit_code == 1
    assert "python2backend topics" in result.output
