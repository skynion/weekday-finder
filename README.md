# Weekday Finder

Weekday Finder is a small Python command-line program that tells you which day
of the week a date falls on. It validates the date, including leap years, using
Python's standard library.

## Requirements

- Python 3.10 or newer
- No third-party packages

## Run it interactively

```bash
python3 weekday_finder.py
```

The program will ask for the month, day, and year.

## Run it with arguments

```bash
python3 weekday_finder.py 7 21 2026
```

Example output:

```text
7/21/2026 falls on a Tuesday.
```

## Run the tests

```bash
python3 -m unittest -v
```

The tests cover known dates, leap years, historical dates, and invalid input.
