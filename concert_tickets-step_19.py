# === Stage 19: Прогноз сроков ===
# Project: ConcertTickets
from datetime import datetime, timedelta


def parse_date(text):
    """Parse a date string in 'YYYY-MM-DD' format."""
    return datetime.strptime(text.strip(), "%Y-%m-%d").date()


def format_date(date_obj):
    """Format a date object to 'YYYY-MM-DD' string."""
    return date_obj.strftime("%Y-%m-%d")


def predict_sale_dates(artist, venues, past_intervals):
    """
    Predict the sale dates for a concert based on previous intervals.

    Args:
        artist (str): The artist name.
        venues (list of str): The list of venues.
        past_intervals (list of tuple): Each tuple contains (date, price).

    Returns:
        list of dict: Each dict contains 'date', 'venue', 'price'.
    """
    if not past_intervals:
        return []

    base_date = min(parse_date(date) for date, _ in past_intervals)

    interval_days = 30
    for _, price in past_intervals:
        if price > 0:
            interval_days = max(interval_days, (base_date + interval_days - base_date).days)

    predictions = []
    for index, venue in enumerate(venues):
        sale_date = base_date + timedelta(days=interval_days * (index + 1))
        predictions.append({
            "artist": artist,
            "venue": venue,
            "date": format_date(sale_date),
            "price": None,
        })

    return predictions


def analyze_sales_trend(past_intervals):
    """Analyze the sales trend from past intervals."""
    if not past_intervals:
        return "No data"

    dates = [parse_date(date) for date, _ in past_intervals]
    prices = [price for _, price in past_intervals]

    if len(prices) < 2:
        return "Insufficient data"

    first_price = prices[0]
    last_price = prices[-1]

    if last_price > first_price:
        trend = "rising"
    elif last_price < first_price:
        trend = "falling"
    else:
        trend = "stable"

    return trend


def generate_report(artist, venues, past_intervals):
    """Generate a report of predicted sale dates."""
    predictions = predict_sale_dates(artist, venues, past_intervals)
    trend = analyze_sales_trend(past_intervals)

    report = []
    report.append("Concert Tickets Report")
    report.append("======================")
    report.append(f"Artist: {artist}")
    report.append(f"Trend: {trend}")
    report.append("")
    report.append("Predicted Sale Dates:")
    report.append("---------------------")

    for prediction in predictions:
        report.append(
            f"{prediction['date']} | {prediction['venue']} | Price: {prediction['price']}"
        )

    return "\n".join(report)
