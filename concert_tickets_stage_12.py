# === Stage 12: Поиск дубликатов ===
# Project: ConcertTickets
from datetime import date

def normalize_artist(value):
    text = value.strip().lower()
    for keyword in ("feat", "ft", "x", "ft.", "vs"):
        text = text.replace(keyword, " ")
    return " ".join(text.split())

def normalize_venue(value):
    text = value.strip().lower()
    for keyword in ("hall", "auditorium", "arena", "theatre", "theater"):
        text = text.replace(keyword, "")
    return " ".join(text.split())

def normalize_price(value):
    text = value.strip().lower().replace(",", "")
    text = "".join(ch for ch in text if ch.isdigit())
    return int(text) if text else 0

def normalize_date(value):
    if isinstance(value, date):
        return value.isoformat()
    text = value.strip().lower()
    for fmt in ("%d.%m.%Y", "%m/%d/%Y", "%Y-%m-%d", "%d %B %Y", "%d %b %Y"):
        try:
            return date.fromisoformat(text.replace(".", "-").replace("/", "-"))
        except ValueError:
            continue
    try:
        parsed = date.fromisoformat(text.replace(".", "-").replace("/", "-"))
        return parsed.isoformat()
    except ValueError:
        return ""

def normalize_ticket(ticket):
    return (
        normalize_artist(ticket.get("artist", "")),
        normalize_venue(ticket.get("venue", "")),
        normalize_price(ticket.get("price", "")),
        normalize_date(ticket.get("date", "")),
    )

def find_duplicate_tickets(tickets):
    signature_to_tickets = {}
    for ticket in tickets:
        signature = normalize_ticket(ticket)
        signature_to_tickets.setdefault(signature, []).append(ticket)
    duplicates = []
    for signature, group in signature_to_tickets.items():
        if len(group) > 1:
            duplicates.extend(group)
    return duplicates

def has_duplicate_tickets(tickets):
    seen = set()
    for ticket in tickets:
        signature = normalize_ticket(ticket)
        if signature in seen:
            return True
        seen.add(signature)
    return False

def count_duplicate_groups(tickets):
    seen = set()
    for ticket in tickets:
        signature = normalize_ticket(ticket)
        if signature in seen:
            continue
        seen.add(signature)
    return sum(1 for signature in seen if any(
        normalize_ticket(other) == signature for other in tickets
    ))
