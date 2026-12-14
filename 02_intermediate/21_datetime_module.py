"""
The datetime module: working with dates, times, and durations --
creating them, formatting them to strings, parsing strings back into
dates, and computing differences with timedelta.
"""

from datetime import datetime, date, timedelta


if __name__ == "__main__":
    now = datetime.now()
    today = date.today()
    print(f"Right now: {now}")
    print(f"Today's date only: {today}")

    # --- Constructing specific dates/times directly ---
    birthday = date(1998, 7, 15)
    meeting = datetime(2026, 9, 20, 14, 30)  # year, month, day, hour, minute
    print(f"\nA specific date: {birthday}")
    print(f"A specific datetime: {meeting}")

    # --- Formatting: datetime -> string (strftime = "string format time") ---
    formatted = now.strftime("%Y-%m-%d %H:%M:%S")
    friendly = now.strftime("%A, %d %B %Y")  # e.g. "Friday, 18 September 2026"
    print(f"\nFormatted (ISO-ish): {formatted}")
    print(f"Formatted (friendly): {friendly}")

    # --- Parsing: string -> datetime (strptime = "string parse time") ---
    date_string = "2026-01-15"
    parsed = datetime.strptime(date_string, "%Y-%m-%d")
    print(f"\nParsed '{date_string}' -> {parsed} (type: {type(parsed).__name__})")

    # --- timedelta: represents a DURATION, used for date arithmetic ---
    one_week_later = today + timedelta(days=7)
    print(f"\nOne week from today: {one_week_later}")

    difference = meeting.date() - today
    print(f"Days until the meeting: {difference.days}")

    # --- Comparing dates ---
    print(f"\nIs the meeting in the future? {meeting > now}")

    # --- Age calculation (a common real-world use case) ---
    age_days = (today - birthday).days
    print(f"Days since that birthday: {age_days} (~{age_days // 365} years)")

    print("\nCommon format codes:")
    print("  %Y = 4-digit year   %m = month (01-12)   %d = day (01-31)")
    print("  %H = hour (00-23)   %M = minute           %S = second")
    print("  %A = full weekday name   %B = full month name")

    print("\nPitfall: datetime.now() is 'naive' (no timezone attached) --")
    print("comparing naive and timezone-AWARE datetimes raises a TypeError.")
    print("For real applications spanning timezones, use `zoneinfo` (3.9+)")
    print("or store everything in UTC and convert only for display.")
