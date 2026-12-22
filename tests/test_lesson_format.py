import pytest

from python2backend.core.topics import load_topics, read_lesson

SECTIONS = ["## Concept", "## Why it matters", "## Code demonstration", "## Challenge", "## Further reading"]


@pytest.mark.parametrize("topic", load_topics(), ids=lambda t: t.id)
def test_written_lessons_follow_the_format(topic):
    lesson = read_lesson(topic.id)
    assert lesson is not None, f"Missing lesson file for {topic.id}"
    for section in SECTIONS:
        assert section in lesson
