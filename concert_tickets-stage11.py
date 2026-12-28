# === Stage 11: Быстрые фильтры ===
# Project: ConcertTickets
from datetime import datetime, timedelta

TODAY = datetime.now()
WEEK_START = TODAY - timedelta(days=TODAY.weekday())

def is_today(ticket):
    return ticket["date"] == TODAY

def is_this_week(ticket):
    return WEEK_START <= ticket["date"] <= TODAY

def is_expired(ticket):
    return ticket["date"] < TODAY

def filter_by_period(tickets, period):
    if period == "today":
        return [t for t in tickets if is_today(t)]
    if period == "this_week":
        return [t for t in tickets if is_this_week(t)]
    if period == "expired":
        return [t for t in tickets if is_expired(t)]
    raise ValueError(f"Unknown period: {period}")
