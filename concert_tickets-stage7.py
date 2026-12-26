# === Stage 7: Фильтрация записей ===
# Project: ConcertTickets
from datetime import date


def filter_by_venue(tickets, venue):
    """Return tickets whose venue field matches the given value."""
    return [ticket for ticket in tickets if ticket["venue"] == venue]


def filter_by_date_range(tickets, start, end):
    """Return tickets whose date lies within the [start, end] inclusive range."""
    return [ticket for ticket in tickets if start <= ticket["date"] <= end]


def filter_tickets(tickets, venue=None, start=None, end=None):
    """Apply venue and/or date-range filters to a list of ticket records.

    Each ticket is a dict with the keys: artist, venue, date (date), price.
    Only the provided filters are applied. A ticket passes when it satisfies
    every filter that has a value.
    """
    result = tickets
    if venue is not None:
        result = filter_by_venue(result, venue)
    if start is not None:
        result = filter_by_date_range(result, start, end)
    return result


if __name__ == "__main__":
    sample = [
        {"artist": "Band A", "venue": "Hall 1", "date": date(2025, 3, 1), "price": 30.0},
        {"artist": "Band B", "venue": "Hall 2", "date": date(2025, 4, 15), "price": 50.0},
        {"artist": "Band C", "venue": "Hall 1", "date": date(2025, 5, 20), "price": 40.0},
    ]
    chosen = filter_tickets(sample, venue="Hall 1", start=date(2025, 3, 1), end=date(2025, 4, 30))
    for ticket in chosen:
        print(ticket)
