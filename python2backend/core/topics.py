from dataclasses import dataclass, field
from importlib import resources

import yaml


@dataclass(frozen=True)
class Topic:
    id: str
    title: str
    summary: str
    prerequisites: list = field(default_factory=list)


def load_topics() -> list[Topic]:
    """Load all topics of stage 1."""
    path = resources.files("python2backend") / "content" / "python" / "topics.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    return [Topic(**item) for item in data["topics"]]


def get_topic(topic_id: str) -> Topic | None:
    return next((t for t in load_topics() if t.id == topic_id), None)


def read_lesson(topic_id: str) -> str | None:
    """Return the lesson text, or None if it is not written yet."""
    path = resources.files("python2backend") / "content" / "python" / f"{topic_id}.md"
    if not path.is_file():
        return None
    return path.read_text(encoding="utf-8")
