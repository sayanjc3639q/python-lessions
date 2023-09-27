# Topic: Datetime and Time Modules

from datetime import date, timedelta
today = date(2023, 8, 9)
next_week = today + timedelta(days=7)
print(today.isoformat(), next_week.isoformat())

# Logic:
# datetime.date and timedelta perform calendar arithmetic and ISO formatting cleanly.
