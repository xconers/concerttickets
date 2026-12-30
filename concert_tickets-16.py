# === Stage 16: Месячный отчёт ===
# Project: ConcertTickets
from datetime import datetime


def parse_date(value):
    return datetime.strptime(value, "%Y-%m-%d").date()


def month_key(date):
    return (date.year, date.month)


def group_by_month(records):
    grouped = {}
    for record in records:
        key = month_key(parse_date(record["date"]))
        grouped.setdefault(key, []).append(record)
    return grouped


def monthly_totals(records):
    grouped = group_by_month(records)
    totals = {}
    for key, month_records in grouped.items():
        year, month = key
        sales = sum(float(r["price"]) for r in month_records)
        tickets = len(month_records)
        totals[key] = {"year": year, "month": month, "sales": sales, "tickets": tickets}
    return totals


def month_name(year, month):
    return datetime(year, month, 1).strftime("%B %Y")


def compare_with_previous(total):
    previous = totals.get((total["year"] - 1, total["month"]))
    if not previous:
        return None
    sales_change = total["sales"] - previous["sales"]
    percent_change = (sales_change / previous["sales"] * 100) if previous["sales"] else 0.0
    ticket_change = total["tickets"] - previous["tickets"]
    return {
        "previous_sales": previous["sales"],
        "sales_change": sales_change,
        "percent_change": round(percent_change, 2),
        "ticket_change": ticket_change,
    }


def monthly_report(records, current_month):
    totals = monthly_totals(records)
    current = totals.get((current_month.year, current_month.month))
    if not current:
        return None
    comparison = compare_with_previous(current)
    return {
        "period": month_name(current["year"], current["month"]),
        "sales": current["sales"],
        "tickets": current["tickets"],
        "average_price": round(current["sales"] / current["tickets"], 2) if current["tickets"] else 0.0,
        "comparison": comparison,
    }
