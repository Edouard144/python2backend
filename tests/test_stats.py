import pytest

from python2backend.commands.stats import stats
from python2backend.core.curriculum import load_stages
from python2backend.core.topics import load_topics


def test_stats_command_runs():
    """stats command should execute without error."""
    stats()


def test_stats_counts_all_topics():
    """All stages topics should be counted."""
    all_topics = load_topics()
    stages = load_stages()

    # Stage 1: 15 topics
    # Stage 2: 19 topics
    # Stage 3: 13 topics
    assert len(all_topics) == 47
    assert len(stages) >= 3


def test_stats_includes_stage3():
    """Stage 3 topics should be included."""
    all_topics = load_topics()
    stage3 = [t for t in all_topics if t.stage == 3]
    assert len(stage3) == 13