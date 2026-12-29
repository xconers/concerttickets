# === Stage 15: Смена статуса ===
# Project: ConcertTickets
ALLOWED_TRANSITIONS = {
    "PENDING": {"PAID": "PAID", "CANCELLED": "CANCELLED", "REFUNDED": "REFUNDED"},
    "PAID": {"CONFIRMED": "CONFIRMED", "REFUNDED": "REFUNDED"},
    "CONFIRMED": {"REFUNDED": "REFUNDED"},
    "CANCELLED": {"REFUNDED": "REFUNDED"},
    "REFUNDED": set(),
}

DEFAULT_CAUSES = {
    "CANCELLED": "Order cancelled by user",
    "REFUNDED": "Refund requested",
    "PAID": "Payment processed",
    "CONFIRMED": "Tickets confirmed",
}


class Ticket:
    def __init__(self, ticket_id, artist, venue, date, price, status="PENDING"):
        self.ticket_id = ticket_id
        self.artist = artist
        self.venue = venue
        self.date = date
        self.price = price
        self.status = status

    def change_status(self, new_status, cause=None):
        if new_status not in ALLOWED_TRANSITIONS.get(self.status, set()):
            raise ValueError(
                "Invalid transition from {} to {}".format(self.status, new_status)
            )
        self.status = new_status
        if cause is None:
            cause = DEFAULT_CAUSES.get(new_status, "")
        self.last_change = {"status": new_status, "cause": cause}
        return self


def build_sample_ticket():
    return Ticket("T-1001", "Radiohead", "Royal Albert Hall", "2025-06-14", 120.0)


if __name__ == "__main__":
    ticket = build_sample_ticket()
    print("Initial status:", ticket.status)
    ticket.change_status("PAID", "Customer paid via card")
    print("After payment:", ticket.status)
    ticket.change_status("CONFIRMED")
    print("After confirmation:", ticket.status)
    print("Change history:", ticket.last_change)
    try:
        ticket.change_status("CANCELLED")
    except ValueError as error:
        print("Rejected:", error)
