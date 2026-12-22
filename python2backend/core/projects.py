from dataclasses import dataclass, field
from importlib import resources

import yaml

from python2backend.storage.progress import all_statuses


@dataclass(frozen=True)
class Project:
    id: str
    title: str
    description: str
    requires: list = field(default_factory=list)
    guide: str = ""


def load_projects() -> list[Project]:
    path = resources.files("python2backend") / "content" / "projects" / "projects.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    return [Project(**item) for item in data["projects"]]


def is_unlocked(project: Project) -> bool:
    saved = all_statuses()
    return all(saved.get(r) == "completed" for r in project.requires)
