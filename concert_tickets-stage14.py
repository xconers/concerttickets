# === Stage 14: Статусы записей ===
# Project: ConcertTickets
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Dict, Tuple


class TicketStatus(Enum):
    """Lifecycle statuses for a concert ticket."""

    RESERVED = "reserved"
    AVAILABLE = "available"
    SOLD = "sold"
    REFUNDED = "refunded"
    EXPIRED = "expired"


# Allowed transitions between ticket statuses.
# Key: (current_status, action) -> set of reachable statuses.
_TRANSITIONS: Dict[Tuple[TicketStatus, str], set[TicketStatus]] = {
    (TicketStatus.AVAILABLE, "reserve"): {TicketStatus.RESERVED},
    (TicketStatus.RESERVED, "confirm"): {TicketStatus.SOLD},
    (TicketStatus.RESERVED, "cancel"): {TicketStatus.AVAILABLE},
    (TicketStatus.SOLD, "refund"): {TicketStatus.REFUNDED},
    (TicketStatus.REFUNDED, "reissue"): {TicketStatus.AVAILABLE},
    (TicketStatus.EXPIRED, "reissue"): {TicketStatus.AVAILABLE},
}


def transition_valid(current: TicketStatus, action: str) -> bool:
    """Return True if the given action is a valid transition from current status."""
    return current in _TRANSITIONS and action in _TRANSITIONS[current]


def next_statuses(current: TicketStatus, action: str) -> set[TicketStatus]:
    """Return the set of statuses reachable from current via the given action."""
    return _TRANSITIONS.get((current, action), set())


@dataclass
class Ticket:
    """A concert ticket with an artist, venue, date, price, and lifecycle status."""

    artist: str
    venue: str
    date: str
    price: float
    status: TicketStatus = TicketStatus.AVAILABLE

    def can_transition(self, action: str) -> bool:
        return transition_valid(self.status, action)

    def apply(self, action: str) -> TicketStatus:
        if not self.can_transition(action):
            raise ValueError(
                f"Invalid transition: {self.status.value} --{action}--> "
                f"{next_statuses(self.status, action).value if next_statuses(self.status, action) else 'NONE'}"
            )
        self.status = next_statuses(self.status, action).pop()
        return self.status

    def __str__(self) -> str:
        return (
            f"Ticket(artist={self.artist!r}, venue={self.venue!r}, "
            f"date={self.date!r}, price={self.price}, status={self.status.value})"
        )
