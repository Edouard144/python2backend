from python2backend.core.topics import Topic, load_topics


def search_topics(query: str) -> list[Topic]:
    """Find topics whose id, title or summary contains the query."""
    q = query.lower().strip()
    return [
        t
        for t in load_topics()
        if q in t.id.lower() or q in t.title.lower() or q in t.summary.lower()
    ]
