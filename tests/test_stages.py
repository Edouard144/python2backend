from python2backend.core.topics import load_topics


def test_filter_by_stage():
    assert len(load_topics(stage=1)) == 15
    assert {t.stage for t in load_topics(stage=2)} == {2}


def test_topic_ids_are_unique():
    ids = [t.id for t in load_topics()]
    assert len(ids) == len(set(ids))


def test_topics_are_sorted_by_stage():
    stages = [t.stage for t in load_topics()]
    assert stages == sorted(stages)
