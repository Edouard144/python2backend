import pytest

from python2backend.core.projects import is_unlocked, load_projects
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
