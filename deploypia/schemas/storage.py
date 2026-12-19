from .common import url


def describe(raw, base):
    return {
        "id": raw["id"], "url": url(raw["id"], base_url=base), "size": raw["size"], "type": raw["content_type"],
        "name": raw["name"], "folder": raw["folder"], "width": raw.get("width"), "height": raw.get("height"),
        "created_at": raw["created_at"],
    }
