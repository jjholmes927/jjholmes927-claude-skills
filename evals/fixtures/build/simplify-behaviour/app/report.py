import store


def _make_slug(title):
    words = title.lower().split()
    result = ""
    for i, w in enumerate(words):
        if i > 0:
            result = result + "-"
        result = result + w
    return result


def build_report(path):
    """Every titled row whose view count is known, including rows with 0 views."""
    rows = []
    for row in store.load(path):
        if row.get("views") is not None:
            if row["title"]:
                rows.append({"slug": _make_slug(row["title"]), "views": row["views"]})
    return rows
