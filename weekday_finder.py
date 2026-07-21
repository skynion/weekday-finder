"""Find the day of the week for a calendar date."""

from __future__ import annotations

import argparse
from datetime import date


def find_weekday(month: int, day: int, year: int) -> str:
    """Return the full weekday name for a valid calendar date.

    ``datetime.date`` performs the calendar validation for us and raises a
    ``ValueError`` when the date does not exist.
    """

    return date(year, month, day).strftime("%A")


def build_parser() -> argparse.ArgumentParser:
    """Create the command-line argument parser."""

    parser = argparse.ArgumentParser(
        description="Find which day of the week a date falls on."
    )
    parser.add_argument("month", type=int, nargs="?", help="month (1-12)")
    parser.add_argument("day", type=int, nargs="?", help="day of the month")
    parser.add_argument("year", type=int, nargs="?", help="four-digit year")
    return parser


def prompt_for_date() -> tuple[int, int, int]:
    """Ask the user for a month, day, and year."""

    print("Weekday Finder")
    print("Enter a date to discover its day of the week.\n")
    month = int(input("Month (1-12): "))
    day = int(input("Day: "))
    year = int(input("Year: "))
    return month, day, year


def main() -> int:
    """Run the command-line application."""

    args = build_parser().parse_args()
    supplied = (args.month, args.day, args.year)

    if all(value is None for value in supplied):
        try:
            month, day, year = prompt_for_date()
        except ValueError:
            print("Error: month, day, and year must be whole numbers.")
            return 1
    elif any(value is None for value in supplied):
        print("Error: provide all three values: month, day, and year.")
        return 1
    else:
        month, day, year = supplied

    try:
        weekday = find_weekday(month, day, year)
    except ValueError as error:
        print(f"Error: {error}.")
        return 1

    print(f"{month}/{day}/{year} falls on a {weekday}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
