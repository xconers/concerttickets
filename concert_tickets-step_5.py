# === Stage 5: Удаление и восстановление ===
# Project: ConcertTickets
"""ConcertTickets Stage 5: soft-delete support for Ticket entities.

Adds a soft-deletion mechanism so that removing a ticket marks it as
deleted instead of destroying it, while keeping the entity recoverable.
This module is self-contained and depends only on the standard library.
"""

from __future__ import annotations

import datetime
from dataclasses import dataclass, field
from typing import Optional


class SoftDeleteError(ValueError):
    """Raised when a soft-deleted entity cannot be recovered."""


@dataclass
class Ticket:
    artist: str
    venue: str
    date: datetime.date
    price: float
    deleted: bool = False
    deleted_at: Optional[datetime.datetime] = None

    def soft_delete(self, now: Optional[datetime.datetime] = None) -> "Ticket":
        if self.deleted:
            raise SoftDeleteError("Ticket is already soft-deleted.")
        timestamp = datetime.datetime.now() if now is None else now
        self.deleted = True
        self.deleted_at = timestamp
        return self

    def restore(self) -> "Ticket":
        if not self.deleted:
            raise SoftDeleteError("Ticket is not deleted.")
        self.deleted = False
        self.deleted_at = None
        return self

    def is_active(self) -> bool:
        return not self.deleted
