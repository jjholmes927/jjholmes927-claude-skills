import store
from utils import slugify


def build_report(path):
    rows = []
    for row in store.load(path):
        if row["views"] > 0 and row["title"]:
            rows.append({"slug": slugify(row["title"]), "views": row["views"]})
    return rows
