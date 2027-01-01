# === Stage 21: Ближайшие события ===
# Project: ConcertTickets
from datetime import date


def days_until(event_date):
    """Return the number of days from today to the given event date."""
    return (event_date - date.today()).days


def upcoming_events(events):
    """Print events sorted by date with the number of days until each one.

    Args:
        events: An iterable of dictionaries with at least 'date' keys,
                where each date is a datetime.date or datetime.datetime.
    """
    today = date.today()
    ordered = sorted(events, key=lambda item: item["date"])
    for event in ordered:
        days = days_until(event["date"])
        if days < 0:
            print(f"{event['artist']} at {event['venue']} ({event['date']}): "
                  f"{-days} day(s) ago")
        else:
            print(f"{event['artist']} at {event['venue']} ({event['date']}): "
                  f"{days} day(s) away")
    return ordered
