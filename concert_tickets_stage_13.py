# === Stage 13: Массовое обновление ===
# Project: ConcertTickets
from datetime import datetime


def preview_ticket_updates(tickets, artist=None, venue=None, date=None,
                          price=None, new_price=None):
    """Preview mass updates for selected tickets before applying them.

    Returns a list of plain dictionaries describing every change that
    would be made, so the caller can review it without mutating data.
    """
    if price is None and new_price is None:
        raise ValueError("provide either 'price' or 'new_price'")

    preview = []
    for ticket in tickets:
        artist = artist or ticket.get("artist")
        venue = venue or ticket.get("venue")
        date = date or ticket.get("date")

        if artist is not None and artist != ticket.get("artist"):
            preview.append({"action": "artist", "ticket": ticket,
                            "old": ticket.get("artist"),
                            "new": artist})
        if venue is not None and venue != ticket.get("venue"):
            preview.append({"action": "venue", "ticket": ticket,
                            "old": ticket.get("venue"),
                            "new": venue})
        if date is not None and date != ticket.get("date"):
            preview.append({"action": "date", "ticket": ticket,
                            "old": ticket.get("date"),
                            "new": date})
        if price is not None and price != ticket.get("price"):
            preview.append({"action": "price", "ticket": ticket,
                            "old": ticket.get("price"),
                            "new": price})
        if new_price is not None and new_price != ticket.get("price"):
            preview.append({"action": "price", "ticket": ticket,
                            "old": ticket.get("price"),
                            "new": new_price})

    return preview


def apply_ticket_updates(tickets, artist=None, venue=None, date=None,
                         price=None, new_price=None):
    """Apply mass updates to selected tickets in place."""
    preview = preview_ticket_updates(tickets, artist, venue, date,
                                     price, new_price)
    for change in preview:
        change["ticket"][change["action"]] = change["new"]
    return preview


def format_price(value):
    """Format a numeric price into a readable string."""
    if value is None:
        return "N/A"
    return f"{value:.2f}"


def summarize_preview(preview):
    """Return a compact human-readable summary of a preview list."""
    counts = {}
    for change in preview:
        counts[change["action"]] = counts.get(change["action"], 0) + 1
    lines = [f"Preview of {len(preview)} change(s):"]
    for action, amount in counts.items():
        lines.append(f"  {action}: {amount}")
    return "\n".join(lines)
