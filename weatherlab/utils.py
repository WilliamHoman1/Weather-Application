import datetime

def format_datetime(date: str) -> str:
    """Given an formatted datetime, returns the date

    Given a string formatted like the following example:
    2025-02-08T16:00:00-05:00 returns a string formated
    like the following example: February 8, 2025
    """
    result: datetime.datetime = datetime.datetime.fromisoformat(date)
    return f"{result.strftime("%B")} {result.day}, {result.year}"
