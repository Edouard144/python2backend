from dataclasses import dataclass, field
from importlib import resources
from typing import Optional

import yaml


@dataclass(frozen=True)
class Topic:
    id: str
    title: str
    summary: str
    prerequisites: list = field(default_factory=list)
    stage: int = 1


def load_topics(stage: Optional[int] = None) -> list[Topic]:
    """Load topics from every topics*.yaml file, optionally for one stage."""
    folder = resources.files("python2backend") / "content" / "python"
    topics: list[Topic] = []
    for path in folder.iterdir():
        if path.name.startswith("topics") and path.name.endswith(".yaml"):
            data = yaml.safe_load(path.read_text(encoding="utf-8"))
            topics += [Topic(**item, stage=data["stage"]) for item in data["topics"]]
    topics.sort(key=lambda t: t.stage)
    if stage is not None:
        topics = [t for t in topics if t.stage == stage]
    return topics


def get_topic(topic_id: str) -> Optional[Topic]:
    return next((t for t in load_topics() if t.id == topic_id), None)


def read_lesson(topic_id: str) -> Optional[str]:
    """Return the lesson text, or None if it is not written yet."""
    path = resources.files("python2backend") / "content" / "python" / f"{topic_id}.md"
    if not path.is_file():
        return None
    return path.read_text(encoding="utf-8")
