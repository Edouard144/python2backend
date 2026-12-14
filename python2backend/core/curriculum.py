from dataclasses import dataclass
from importlib import resources

import yaml


@dataclass(frozen=True)
class Stage:
    id: int
    title: str
    objective: str


def load_stages() -> list[Stage]:
    """Load all learning stages from roadmap.yaml."""
    path = resources.files("python2backend") / "content" / "roadmap.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    return [Stage(**item) for item in data["stages"]]
