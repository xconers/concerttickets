# === Stage 3: Хранилище в памяти ===
# Project: ConcertTickets
"""In-memory storage for concert ticket entities."""


class TicketError(Exception):
    """Raised when a ticket cannot be stored or retrieved."""


class TicketStore:
    """A simple in-memory collection of ticket entities keyed by id."""

    def __init__(self):
        self._tickets = {}

    def add(self, ticket):
        """Store a ticket. Raises TicketError if the id is not unique."""
        if not hasattr(ticket, "id") or ticket.id is None:
            raise TicketError("Ticket must have an id")
        if ticket.id in self._tickets:
            raise TicketError(f"Ticket id {ticket.id} already exists")
        self._tickets[ticket.id] = ticket
        return ticket

    def get(self, ticket_id):
        """Return the ticket with the given id or None if not found."""
        return self._tickets.get(ticket_id)

    def list(self):
        """Return a shallow copy of all stored tickets."""
        return list(self._tickets.values())

    def __len__(self):
        return len(self._tickets)
