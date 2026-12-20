"""Shared types for the Mallory API client."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class PaginatedResponse:
    """Response from a paginated list endpoint."""

    items: list[dict[str, Any]] = field(default_factory=list)
    total: int = 0
    offset: int = 0
    limit: int = 100
    metadata: dict[str, Any] = field(default_factory=dict)

    def __len__(self) -> int:
        return len(self.items)

    def __iter__(self):
        return iter(self.items)

    def __getitem__(self, index):
        return self.items[index]

    @property
    def has_more(self) -> bool:
        """Whether there are more pages available.

        Cursor-paged responses carry ``next_cursor`` instead of reliable
        ``offset``/``limit``/``total`` values, so the cursor decides.
        """
        if "next_cursor" in self.metadata:
            return bool(self.metadata["next_cursor"])
        return self.offset + self.limit < self.total


@dataclass
class InferenceResponse(PaginatedResponse):
    """Paginated inference results with product-resolution decision metadata."""

    resolution: dict[str, Any] | None = None
    normalized_request: dict[str, Any] | None = None
    mode: str | None = None
    coverage: dict[str, Any] | None = None
