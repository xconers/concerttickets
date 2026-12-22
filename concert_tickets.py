# === Stage 1: Каркас модуля ===
# Project: ConcertTickets
from dataclasses import dataclass, field
from datetime import date
from typing import List


@dataclass
class Ticket:
    artist: str
    venue: str
    date: date
    price: float


def make_demo_tickets() -> List[Ticket]:
    return [
        Ticket(artist="The Beatles", venue="Madison Square Garden", date=date(2026, 5, 15), price=120.0),
        Ticket(artist="Coldplay", venue="Wembley Stadium", date=date(2026, 6, 20), price=85.5),
        Ticket(artist="Taylor Swift", venue="SoFi Stadium", date=date(2026, 7, 4), price=150.0),
    ]


def main() -> None:
    tickets = make_demo_tickets()
    print("ConcertTickets - concert tickets demo")
    print("-" * 40)
    for index, ticket in enumerate(tickets, start=1):
        print(f"{index}. {ticket.artist} @ {ticket.venue}")
        print(f"   Date: {ticket.date.isoformat()}")
        print(f"   Price: ${ticket.price:.2f}\n")


if __name__ == "__main__":
    main()
