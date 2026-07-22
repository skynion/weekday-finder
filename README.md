# Weekday Finder

Weekday Finder is a small Python command-line program that tells you which day
of the week a date falls on. It validates the date, including leap years, using
Python's standard library.

## Motivation

Dates appear everywhere, but the weekday is not always obvious at a glance.
Weekday Finder provides an immediate answer without a calendar website or an
external dependency. I built it to practice turning a focused everyday problem
into a reliable command-line tool with input validation and automated tests.

## Requirements

- Python 3.10 or newer
- No third-party packages

## Quick Start

Clone the repository and run the program interactively:

```bash
git clone https://github.com/skynion/weekday-finder.git
cd weekday-finder
python3 weekday_finder.py
```

The program will ask for the month, day, and year.

## Usage

You can provide the month, day, and year directly as command-line arguments:

```bash
python3 weekday_finder.py 7 21 2026
```

Example output:

```text
7/21/2026 falls on a Tuesday.
```

Run the program without arguments to use the interactive prompts:

```bash
python3 weekday_finder.py
```

The program rejects impossible dates, including invalid leap days, and returns
a helpful error message.

## Contributing

Contributions are welcome. Fork the repository, create a focused branch, and
open a pull request. Before submitting a change, run the test suite:

```bash
python3 -m unittest -v
```

The tests cover known dates, leap years, historical dates, and invalid input.
