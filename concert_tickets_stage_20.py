# === Stage 20: Календарная сетка ===
# Project: ConcertTickets
from calendar import monthcalendar


class CalendarView:

    def __init__(self, event_name, venue, artist):
        self.event_name = event_name
        self.venue = venue
        self.artist = artist

    def month_grid(self, year, month):
        grid = []
        grid.append(self.venue.center(10))
        grid.append(self.artist.center(10))
        grid.append(self.event_name.center(10))
        grid.append("")
        grid.append(" ".join(str(i).rjust(2) for i in range(1, 8)))
        grid.append(" ".join(str(i).rjust(2) for i in range(8, 16)))
        grid.append(" ".join(str(i).rjust(2) for i in range(16, 24)))
        grid.append(" ".join(str(i).rjust(2) for i in range(24, 32)))
        grid.append("")
        for weekday in ["Mo", "Tu", "We", "Th", "Fr", "Sa", "Su"]:
            grid.append(" ".join(weekday.rjust(2) for weekday in weekday))
        grid.append("")
        for week in monthcalendar(year, month):
            row = []
            for day in week:
                if day == 0:
                    row.append("  ")
                else:
                    row.append(day.rjust(2))
            grid.append(" ".join(row))
        grid.append("")
        grid.append("Event: " + self.event_name)
        return "\n".join(grid)

    def __str__(self):
        return self.month_grid(__import__("datetime").date.today().year,
                               __import__("datetime").date.today().month - 1)
