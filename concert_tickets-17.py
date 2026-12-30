# === Stage 17: Скользящее среднее ===
# Project: ConcertTickets
"""ConcertTickets: rolling average over a numeric indicator related to a ticket."""

from collections import deque


def rolling_average(values, window):
    """Return the rolling mean of a numeric sequence with a fixed window.

    Each emitted value is the average of up to ``window`` trailing elements,
    so the first ``window - 1`` results are computed from the available prefix.
    ``values`` must be an iterable of numbers; ``window`` must be a positive
    integer.
    """
    if window <= 0:
        raise ValueError("window must be a positive integer")
    total = 0.0
    count = 0
    windowed = deque(maxlen=window)
    for value in values:
        total += value
        windowed.append(value)
        count += 1
        if count >= window:
            yield total / window
        elif count > 0:
            yield total / count


def ticket_trend(tickets):
    """Compute the rolling average of a numeric field across a ticket list.

    ``tickets`` is a list of objects exposing an ``indicator`` attribute (for
    example a sales count, demand score, or price in dollars). The function
    returns a list whose length equals ``len(tickets)`` and whose ``i``-th
    element is the average of the first ``i + 1`` indicators.
    """
    if not tickets:
        return []
    indicators = [ticket.indicator for ticket in tickets]
    return list(rolling_average(indicators, len(indicators)))


def ticket_trend_windowed(tickets, window):
    """Compute the rolling average using a fixed, configurable window.

    ``tickets`` is a list of objects exposing an ``indicator`` attribute.
    ``window`` is the number of trailing tickets averaged together. The
    result has length ``len(tickets)``; the first ``window - 1`` entries use
    the available prefix of the sequence.
    """
    if not tickets:
        return []
    indicators = [ticket.indicator for ticket in tickets]
    return list(rolling_average(indicators, window))


def moving_average(tickets, window):
    """Alias kept for callers that already use the ``moving_average`` name.

    Behaves identically to :func:`ticket_trend_windowed` but defaults the
    window to the full ticket length, matching the classic cumulative-average
    semantics used throughout the ConcertTickets project.
    """
    if not tickets:
        return []
    indicators = [ticket.indicator for ticket in tickets]
    return list(rolling_average(indicators, len(indicators)))
