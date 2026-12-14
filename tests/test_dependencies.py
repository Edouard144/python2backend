import pytest

from python2backend.core.dependencies import missing_prerequisites, next_topics
from python2backend.core.search import search_topics
from python2backend.storage.progress import set_status


@pytest.fixture(autouse=True)
def temp_home(tmp_path, monkeypatch):
    monkeypatch.setenv("PYTHON2BACKEND_HOME", str(tmp_path))


def test_missing_prerequisites():
    assert [t.id for t in missing_prerequisites("variables")] == ["what-is-python"]
    set_status("what-is-python", "completed")
    assert missing_prerequisites("variables") == []


def test_next_topics_starts_with_root():
    assert [t.id for t in next_topics()] == ["what-is-programming"]


def test_search():
    ids = [t.id for t in search_topics("variable")]
    assert "variables" in ids
    assert "variable-scope" in ids
    assert search_topics("zzz") == []
