"""Deploypia Storage SDK. Uses requests only."""
from .client import Deploypia, create_client
from .resources import Storage
from .schemas import DeploypiaApiError, url
from .settings import DEFAULT_BASE_URL, VERSION

__version__ = VERSION
__all__ = ["Deploypia", "DeploypiaApiError", "DEFAULT_BASE_URL", "Storage", "create_client", "url"]
