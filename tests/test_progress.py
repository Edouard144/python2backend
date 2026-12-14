import pytest

from python2backend.storage.progress import all_statuses, get_status, set_status


@pytest.fixture(autouse=True)
def temp_home(tmp_path, monkeypatch):
    monkeypatch.setenv("PYTHON2BACKEND_HOME", str(tmp_path))


def test_default_status():
    assert get_status("variables") == "not_started"


def test_set_and_update_status():
    set_status("variables", "learning")
    set_status("variables", "completed")
    assert get_status("variables") == "completed"
    assert all_statuses() == {"variables": "completed"}


def test_invalid_status():
    with pytest.raises(ValueError):
        set_status("variables", "banana")
