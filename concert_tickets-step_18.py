# === Stage 18: Серии по дням ===
# Project: ConcertTickets
from collections import Counter


def group_consecutive_days(tickets):
    """Group tickets into runs of consecutive calendar days.

    Each returned group is a list of tickets sorted by date,
    and only runs containing at least two tickets are kept.
    The input list is not modified.
    """
    ordered = sorted(tickets, key=lambda ticket: ticket.date)
    groups = _build_groups(ordered)
    return [group for group in groups if len(group) >= 2]


def _build_groups(ordered_tickets):
    """Split a date-sorted ticket list into consecutive-day runs.

    A run continues as long as each following ticket's date is
    exactly one day after the previous ticket's date.
    """
    if not ordered_tickets:
        return []

    groups = [[ordered_tickets[0]]]
    for current, previous in zip(ordered_tickets[1:], ordered_tickets[:-1]):
        if _is_consecutive_day(current.date, previous.date):
            groups[-1].append(current)
        else:
            groups.append([current])
    return groups


def _is_consecutive_day(later_date, earlier_date):
    """Return True when later_date is exactly one calendar day after earlier_date."""
    if later_date <= earlier_date:
        return False
    delta = _date_delta(later_date, earlier_date)
    return delta == 1 if delta is not None else False


def _date_delta(later_date, earlier_date):
    """Return the number of days between two dates, or None if types differ."""
    if type(later_date) is not type(earlier_date):
        return None
    return later_date.toordinal() - earlier_date.toordinal()


def longest_run(tickets):
    """Return the longest consecutive-day run, or an empty list if none exists."""
    return max(group_consecutive_days(tickets), key=len, default=[])


def count_runs(tickets):
    """Return the number of consecutive-day runs with length at least two."""
    return len(group_consecutive_days(tickets))


def summarize_runs(tickets):
    """Return a Counter of run lengths, e.g. {2: 3, 3: 1}."""
    lengths = Counter(len(group) for group in group_consecutive_days(tickets))
    return Counter(length for length in lengths if length >= 2)


def find_run_on(tickets, target_date):
    """Return all tickets belonging to any run that includes target_date."""
    matches = []
    for group in group_consecutive_days(tickets):
        if target_date in [ticket.date for ticket in group]:
            matches.extend(group)
    return matches
