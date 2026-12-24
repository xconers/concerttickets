# === Stage 2: Проверка полей ===
# Project: ConcertTickets
from datetime import date


def normalize_artist(artist: str) -> str:
    return " ".join(artist.strip().split()).lower()


def normalize_venue(venue: str) -> str:
    return " ".join(venue.strip().split()).lower()


def normalize_date(raw_date: str) -> date:
    while True:
        raw_date = raw_date.strip()
        try:
            return date.fromisoformat(raw_date)
        except ValueError:
            print("Please enter a valid date in YYYY-MM-DD format.")
            raw_date = input("Enter date: ")


def normalize_price(raw_price: str) -> float:
    while True:
        raw_price = raw_price.strip()
        try:
            return float(raw_price)
        except ValueError:
            print("Please enter a valid number for the price.")
            raw_price = input("Enter price: ")


def validate_ticket(artist: str, venue: str, ticket_date: date, price: float) -> list:
    errors = []

    if artist == "":
        errors.append("Artist name cannot be empty.")

    if venue == "":
        errors.append("Venue name cannot be empty.")

    if ticket_date.year < 1900 or ticket_date.year > date.today().year + 5:
        errors.append("Ticket date must be between 1900 and 5 years from now.")

    if ticket_date < date.today():
        errors.append("Ticket date cannot be in the past.")

    if price <= 0:
        errors.append("Ticket price must be a positive number.")

    return errors


def validate_ticket_data(artist: str, venue: str, ticket_date_str: str, price: str) -> tuple:
    ticket_date = normalize_date(ticket_date_str)
    price = normalize_price(price)
    errors = validate_ticket(artist, venue, ticket_date, price)

    if errors:
        for error in errors:
            print(error)
        return None, None

    return normalize_artist(artist), normalize_venue(venue), ticket_date, price
