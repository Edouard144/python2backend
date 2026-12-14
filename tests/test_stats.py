import pytest

from python2backend.core.stats import compute_stats
from python2backend.core.topics import load_topics
from python2backend.storage.progress import set_status


@pytest.fixture(autouse=True)
def temp_home(tmp_path, monkeypatch):
    monkeypatch.setenv("PYTHON2BACKEND_HOME", str(tmp_path))


def test_stats_counts():
    data = compute_stats()
    assert data["topics"] == len(load_topics())
    assert data["lessons_written"] <= data["topics"]
    assert data["completed"] == 0


def test_stats_reflect_progress():
    set_status("variables", "completed")
    assert compute_stats()["completed"] == 1