"""malloryapi - Official Python client for the Mallory API."""

from malloryapi._pagination import (
    paginate_async,
    paginate_cursor_async,
    paginate_cursor_sync,
    paginate_sync,
)
from malloryapi._types import InferenceResponse, PaginatedResponse
from malloryapi.client import AsyncMalloryApi, MalloryApi
from malloryapi.exceptions import (
    APIError,
    AuthenticationError,
    NotFoundError,
    RateLimitError,
    ValidationError,
)
from malloryapi.resources._base import IngestScope, IntelScope

__all__ = [
    "MalloryApi",
    "AsyncMalloryApi",
    "PaginatedResponse",
    "InferenceResponse",
    "IntelScope",
    "IngestScope",
    "paginate_sync",
    "paginate_async",
    "paginate_cursor_sync",
    "paginate_cursor_async",
    "APIError",
    "AuthenticationError",
    "NotFoundError",
    "RateLimitError",
    "ValidationError",
]

try:
    from malloryapi._version import __version__
except ImportError:
    __version__ = "0.0.0dev"
