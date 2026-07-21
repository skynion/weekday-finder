"""Tests for the Weekday Finder application."""

import unittest

from weekday_finder import find_weekday


class FindWeekdayTests(unittest.TestCase):
    def test_known_date(self) -> None:
        self.assertEqual(find_weekday(7, 21, 2026), "Tuesday")

    def test_leap_day(self) -> None:
        self.assertEqual(find_weekday(2, 29, 2024), "Thursday")

    def test_date_before_1900(self) -> None:
        self.assertEqual(find_weekday(7, 4, 1776), "Thursday")

    def test_invalid_day_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            find_weekday(2, 30, 2025)

    def test_invalid_month_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            find_weekday(13, 1, 2025)


if __name__ == "__main__":
    unittest.main()
