# === Stage 4: Редактирование записей ===
# Project: ConcertTickets
from datetime import date

ALLOWED_FIELDS = ("artist", "venue", "price")


def update_ticket(ticket, field_values):
    if not isinstance(ticket, dict):
        raise ValueError("ticket must be a dict")
    for field in ALLOWED_FIELDS:
        if field in field_values:
            if field == "price":
                value = field_values[field]
                if not isinstance(value, (int, float)) or isinstance(value, bool):
                    raise ValueError("price must be a number")
                if value <= 0:
                    raise ValueError("price must be positive")
            else:
                if not field_values[field]:
                    raise ValueError(f"field {field} must not be empty")
            ticket[field] = field_values[field]
    return ticket


def validate_date(value):
    if not isinstance(value, date):
        raise ValueError("date must be a date object")


def edit_ticket_by_id(ticket_id, field_values):
    tickets = _load_tickets()
    for ticket in tickets:
        if ticket.get("id") == ticket_id:
            ticket = update_ticket(ticket, field_values)
            _save_tickets(tickets)
            return ticket
    raise KeyError(f"ticket with id {ticket_id} not found")


def _load_tickets():
    raise NotImplementedError
