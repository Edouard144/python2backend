from python2backend.core.topics import load_topics


def test_every_topic_has_a_lesson():
    from python2backend.core.topics import read_lesson

    ids = {t.id for t in load_topics()}
    missing = sorted(topic_id for topic_id in ids if read_lesson(topic_id) is None)
    assert missing == []
