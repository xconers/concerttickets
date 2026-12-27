# === Stage 9: Поиск по нескольким словам ===
# Project: ConcertTickets
"""ConcertTickets Stage 9: word search over tickets with '-' exclusions.

A self-contained, dependency-free search module.
"""

from __future__ import annotations

import re
from typing import Iterable, List, Optional


def _split_query(query: str) -> List[str]:
    """Split a raw query into individual tokens.

    A '-' immediately followed by words marks an exclusion.
    """
    tokens: List[str] = []
    for chunk in re.split(r"\s+", query.strip()):
        if not chunk:
            continue
        if chunk.startswith("-"):
            exclude = chunk[1:].strip()
            if exclude:
                tokens.append(("exclude", exclude))
        else:
            tokens.append(("include", chunk))
    return tokens


class TicketSearch:
    """Search tickets by artist or venue words, with optional exclusions."""

    def __init__(self, tickets: Iterable["Ticket"]):
        self._tickets: List["Ticket"] = list(tickets)

    def search(self, query: str) -> List["Ticket"]:
        """Return tickets matching every 'include' word, excluding matches.

        Matching is case-insensitive and substring-based.
        """
        tokens = _split_query(query)
        includes = [tok for kind, tok in tokens if kind == "include"]
        excludes = [tok for kind, tok in tokens if kind == "exclude"]

        if not includes:
            return list(self._tickets)

        query_lower = " ".join(includes).lower()
        exclude_lower = " ".join(excludes).lower()

        results: List["Ticket"] = []
        for ticket in self._tickets:
            haystack = f"{ticket.artist} {ticket.venue}".lower()
            if query_lower in haystack:
                if exclude_lower and exclude_lower in haystack:
                    continue
                results.append(ticket)
        return results


class Ticket:
    """A single concert ticket."""

    def __init__(
        self,
        artist: str,
        venue: str,
        date: str,
        price: float,
    ) -> None:
        self.artist = artist
        self.venue = venue
        self.date = date
        self.price = price

    def __repr__(self) -> str:
        return (
            f"Ticket(artist={self.artist!r}, "
            f"venue={self.venue!r}, date={self.date!r}, "
            f"price={self.price!r})"
        )


class Event:
    """A concert event grouping tickets under a common artist."""

    def __init__(self, name: str, tickets: Iterable[Ticket]) -> None:
        self.name = name
        self.tickets: List[Ticket] = list(tickets)

    def search(self, query: str) -> List[Ticket]:
        searcher = TicketSearch(self.tickets)
        return searcher.search(query)


if __name__ == "__main__":
    event = Event("Pink Floyd", [
        Ticket("Pink Floyd", "Arena A", "2025-06-01", 120.0),
        Ticket("Pink Floyd", "Arena B", "2025-06-02", 150.0),
        Ticket("Pink Floyd", "Arena C", "2025-06-03", 130.0),
    ])

    print("Artist match:", event.search("pink floyd"))
    print("Venue match:", event.search("-arena b"))
    print("Both:", event.search("pink floyd -arena b"))
    print("No match:", event.search("queen"))
