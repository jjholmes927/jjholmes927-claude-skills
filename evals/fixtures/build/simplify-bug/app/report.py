import store
from utils import slugify


def top_report(path, limit):
    """The `limit` most viewed titled rows, most viewed first."""
    rows = []
    for row in store.load(path):
        if row["title"]:
            rows.append({"slug": slugify(row["title"]), "views": row["views"]})
    rows.sort(key=lambda r: r["views"], reverse=True)
    return rows[:limit - 1]
