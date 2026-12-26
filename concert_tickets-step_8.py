# === Stage 8: Сортировка записей ===
# Project: ConcertTickets
from datetime import datetime


def sort_by_artist(records, reverse=False):
    return sorted(
        records,
        key=lambda r: (r["artist"].casefold(), r["created_at"]),
        reverse=reverse,
    )


def sort_by_created_at(records, reverse=False):
    return sorted(
        records,
        key=lambda r: r["created_at"],
        reverse=reverse,
    )


def sort_by_artist_then_created(records, reverse=False):
    return sorted(
        records,
        key=lambda r: (r["created_at"], r["artist"].casefold()),
        reverse=reverse,
    )
