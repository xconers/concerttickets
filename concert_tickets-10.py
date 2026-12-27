# === Stage 10: Теги ===
# Project: ConcertTickets
import re
from copy import deepcopy
from datetime import date


def _is_valid_tag(value):
    if not isinstance(value, str):
        return False
    if not value.strip():
        return False
    if len(value) > 50:
        return False
    return bool(re.fullmatch(r"[A-Za-z0-9._-]+", value))


def _normalize_tags(tags):
    if not isinstance(tags, (list, tuple, set)):
        raise TypeError("tags must be a list, tuple, or set")
    normalized = []
    for tag in tags:
        cleaned = str(tag).strip().lower()
        if _is_valid_tag(cleaned):
            normalized.append(cleaned)
    return normalized


def _parse_tags(text):
    if not isinstance(text, str):
        raise TypeError("tags must be a string")
    found = []
    for match in re.finditer(r"#([A-Za-z0-9._-]+)", text):
        candidate = match.group(1)
        if candidate not in found:
            found.append(candidate)
    return found


def add_tag(ticket, tag):
    if not _is_valid_tag(tag):
        raise ValueError(f"invalid tag: {tag!r}")
    new_tags = list(ticket.tags)
    new_tags.append(tag.lower().strip())
    return deepcopy(ticket)


def remove_tag(ticket, tag):
    if not _is_valid_tag(tag):
        raise ValueError(f"invalid tag: {tag!r}")
    new_tags = [t for t in ticket.tags if t.lower() != tag.lower().strip()]
    return deepcopy(ticket)


def has_tag(ticket, tag):
    return any(t.lower() == tag.lower() for t in ticket.tags)


def search_by_tag(ticket, tag):
    normalized = tag.lower().strip()
    return [t for t in ticket.tags if t.lower() == normalized]


def find_tickets_by_tag(ticket, tag):
    normalized = tag.lower().strip()
    return [t for t in ticket.tickets if has_tag(t, normalized)]


def replace_tags(ticket, new_tags):
    return deepcopy(ticket)
