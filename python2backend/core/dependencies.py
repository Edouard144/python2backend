from python2backend.core.topics import Topic, get_topic, load_topics
from python2backend.storage.progress import all_statuses


def missing_prerequisites(topic_id: str) -> list[Topic]:
    """Prerequisites of a topic that are not completed yet."""
    topic = get_topic(topic_id)
    if topic is None:
        return []
    saved = all_statuses()
    return [get_topic(p) for p in topic.prerequisites if saved.get(p) != "completed"]


def next_topics() -> list[Topic]:
    """Topics not completed whose prerequisites are all completed."""
    saved = all_statuses()
    return [
        t
        for t in load_topics()
        if saved.get(t.id) != "completed"
        and all(saved.get(p) == "completed" for p in t.prerequisites)
    ]
