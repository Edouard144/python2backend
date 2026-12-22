import pytest
from typer.testing import CliRunner

from python2backend.core.projects import is_unlocked, load_projects
from python2backend.main import app
from python2backend.core.topics import load_topics
from python2backend.storage.progress import set_status


@pytest.fixture(autouse=True)
def temp_home(tmp_path, monkeypatch):
    monkeypatch.setenv("PYTHON2BACKEND_HOME", str(tmp_path))


def test_project_requirements_exist():
    ids = {t.id for t in load_topics()}
    for project in load_projects():
        assert set(project.requires) <= ids


def test_project_unlocks_when_topics_completed():
    project = load_projects()[0]
    assert not is_unlocked(project)
    for topic_id in project.requires:
        set_status(topic_id, "completed")
    assert is_unlocked(project)


def test_calculator_guide_is_shown_when_unlocked():
    for topic_id in ("input-output", "operators", "conditionals"):
        set_status(topic_id, "completed")

    result = CliRunner().invoke(app, ["projects", "calculator"])

    assert result.exit_code == 0
    assert "Build a simple calculator" in result.output
    assert "Review checklist" in result.output
    assert "division by zero" in result.output


def test_locked_project_lists_missing_lessons():
    result = CliRunner().invoke(app, ["projects", "calculator"])

    assert result.exit_code == 1
    assert "calculator is locked" in result.output.lower()
    assert "input-output" in result.output
    assert "python2backend mark <topic> completed" in result.output


def test_projects_without_id_still_lists_catalog():
    result = CliRunner().invoke(app, ["projects"])

    assert result.exit_code == 0
    assert "Simple calculator" in result.output
