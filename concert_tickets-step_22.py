# === Stage 22: Ключевые метрики ===
# Project: ConcertTickets
import datetime


def parse_date(value):
    return datetime.date.fromisoformat(value.strip())


def calculate_project_metrics(events):
    total_events = len(events)
    total_seats = sum(len(event.seats) for event in events)
    total_revenue = sum(
        len(event.seats) * event.price
        for event in events
        if event.price is not None
    )
    if total_events:
        average_price = sum(e.price for e in events if e.price) / total_events
    else:
        average_price = 0.0
    upcoming = sum(1 for e in events if e.date > datetime.date.today())
    return {
        "total_events": total_events,
        "total_seats": total_seats,
        "total_revenue": total_revenue,
        "average_price": round(average_price, 2),
        "upcoming_events": upcoming,
    }


def print_project_metrics(metrics):
    print("Project Metrics")
    print("=" * 20)
    print("Total events: {}".format(metrics["total_events"]))
    print("Total seats:  {}".format(metrics["total_seats"]))
    print("Total revenue:{}".format(metrics["total_revenue"]))
    print("Average price:{}".format(metrics["average_price"]))
    print("Upcoming events:{}".format(metrics["upcoming_events"]))
