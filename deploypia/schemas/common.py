from urllib.parse import quote, urlencode

from ..settings import DEFAULT_BASE_URL


class DeploypiaApiError(Exception):
    """Raised for every non-success answer, with the HTTP status and the raw response body."""

    def __init__(self, message, status, body=None):
        super().__init__(message)
        self.status = status
        self.body = body

    @property
    def detail(self):
        return self.body.get("detail") if isinstance(self.body, dict) else None


def url(file_id, w=None, h=None, fit=None, format=None, base_url=DEFAULT_BASE_URL):
    """Builds a picture link. No network call."""
    params = [(k, str(round(v)) if k in ("w", "h") else v) for k, v in (("w", w), ("h", h), ("fit", fit), ("format", format)) if v]
    query = urlencode(params)
    return "%s/storage/d/%s%s" % (base_url.rstrip("/"), quote(str(file_id), safe=""), "?" + query if query else "")
