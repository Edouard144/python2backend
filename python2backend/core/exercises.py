from dataclasses import dataclass
from importlib import resources
from typing import Optional

import yaml


@dataclass(frozen=True)
class Exercise:
    topic_id: str
    prompt: str
    answer: str
    hint: str
    explanation: str


def get_exercise(topic_id: str) -> Optional[Exercise]:
    """Load the exercise for a topic, if one is available."""
    path = resources.files("python2backend") / "content" / "exercises.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    exercise = data.get("exercises", {}).get(topic_id)
    if exercise is None:
        return None
    return Exercise(topic_id=topic_id, **exercise)
