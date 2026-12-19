import requests

from .resources import Storage
from .schemas import url
from .settings import DEFAULT_BASE_URL


class Deploypia:
    def __init__(self, api_key, base_url=DEFAULT_BASE_URL, session=None):
        if not api_key:
            raise ValueError("Deploypia needs an api_key")
        self.base_url = base_url.rstrip("/")
        self.storage = Storage(api_key, self.base_url, session or requests.Session())

    def url(self, file_id, **options):
        return url(file_id, base_url=self.base_url, **options)


def create_client(api_key, base_url=DEFAULT_BASE_URL, session=None):
    """Creates a client in the same style as the other SDKs."""
    return Deploypia(api_key, base_url=base_url, session=session)
