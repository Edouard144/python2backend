from python2backend.core.curriculum import load_stages
from python2backend.core.topics import load_topics


def test_stages_load():
    assert len(load_stages()) == 8


def test_prerequisites_exist():
    ids = {t.id for t in load_topics()}
    for topic in load_topics():
        assert set(topic.prerequisites) <= ids
