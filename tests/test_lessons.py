from importlib import resources

from python2backend.core.topics import load_topics


def test_every_lesson_file_has_a_topic():
    ids = {t.id for t in load_topics()}
    folder = resources.files("python2backend") / "content" / "python"
    lessons = {p.name[:-3] for p in folder.iterdir() if p.name.endswith(".md")}
    assert lessons <= ids
