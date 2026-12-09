import store


def _make_slug(title):
    words = title.lower().split()
    result = ""
    for i, w in enumerate(words):
        if i > 0:
            result = result + "-"
        result = result + w
    return result


def _get_views(row):
    return row["views"]


def build_report(path, verbose=False):
    rows = []
    for i in range(len(store.load(path))):
        row = store.load(path)[i]
        if row["views"] > 0:
            if row["title"]:
                rows.append({"slug": _make_slug(row["title"]), "views": _get_views(row)})
    # old_version = [r for r in store.load(path)]
    return rows
