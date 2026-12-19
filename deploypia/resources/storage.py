from urllib.parse import quote

from ..schemas import DeploypiaApiError, describe


def parse(res):
    try:
        body = res.json() if res.content else None
    except ValueError:
        body = None
    if not res.ok:
        message = (body or {}).get("error") if isinstance(body, dict) else None
        raise DeploypiaApiError(message or "Request failed with %s" % res.status_code, res.status_code, body)
    return body


class Storage:
    def __init__(self, key, base, session):
        self._key, self._base, self._s = key, base, session

    def _call(self, method, path, **kw):
        return parse(self._s.request(method, self._base + path, headers={"Authorization": "Bearer " + self._key}, **kw))

    def upload(self, file, folder=None, name=None, accept_rules=False):
        """file is a path, bytes or an open binary file. Returns id, url, size, type and more."""
        if isinstance(file, str):
            with open(file, "rb") as fh:
                data = fh.read()
            name = name or file.replace("\\", "/").rsplit("/", 1)[-1]
        elif isinstance(file, (bytes, bytearray)):
            data = bytes(file)
        else:
            data = file.read()
            name = name or getattr(file, "name", None) and str(file.name).rsplit("/", 1)[-1]
        name = name or "file"
        fields = {"name": name}
        if folder:
            fields["folder"] = folder
        if accept_rules:
            fields["accept_rules"] = "1"
        return describe(self._call("POST", "/storage/files", data=fields, files={"file": (name, data)}), self._base)

    def list(self, folder=None, q=None, kind=None, sort=None, limit=None, offset=None):
        params = {k: v for k, v in (("folder", folder), ("q", q), ("kind", kind), ("sort", sort), ("limit", limit), ("offset", offset)) if v is not None}
        raw = self._call("GET", "/storage/files", params=params)
        return {"items": [describe(r, self._base) for r in raw["items"]], "total": raw["total"], "limit": raw["limit"], "offset": raw["offset"]}

    def delete(self, file_id):
        self._call("DELETE", "/storage/files/" + quote(str(file_id), safe=""))

    def move(self, file_id, folder):
        return describe(self._call("PATCH", "/storage/files/" + quote(str(file_id), safe=""), json={"folder": folder}), self._base)

    def create_upload_token(self, folder=None, max_bytes=None, ttl_seconds=None, uses=None):
        """A short-lived token a browser uploads with, so the API key stays on the server."""
        body = {k: v for k, v in (("folder", folder), ("max_bytes", max_bytes), ("ttl_seconds", ttl_seconds), ("uses", uses)) if v is not None}
        return self._call("POST", "/storage/upload-tokens", json=body)
