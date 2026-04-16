"""Tests for raw data loading."""

import tempfile
import unittest
from pathlib import Path

import pandas as pd

from analysis.load import load_daily_data, load_hourly_data


class TestRawDataLoading(unittest.TestCase):
    def test_load_hourly_data_returns_expected_dataset(self) -> None:
        hourly = load_hourly_data()

        self.assertIsInstance(hourly, pd.DataFrame)
        self.assertEqual(len(hourly), 17_379)
        self.assertIn("hr", hourly.columns)
        self.assertIn("dteday", hourly.columns)
        self.assertIn("casual", hourly.columns)
        self.assertIn("registered", hourly.columns)
        self.assertIn("cnt", hourly.columns)
        self.assertTrue(pd.api.types.is_datetime64_any_dtype(hourly["dteday"]))

    def test_load_daily_data_returns_expected_dataset(self) -> None:
        daily = load_daily_data()

        self.assertIsInstance(daily, pd.DataFrame)
        self.assertEqual(len(daily), 731)
        self.assertNotIn("hr", daily.columns)
        self.assertIn("dteday", daily.columns)
        self.assertIn("casual", daily.columns)
        self.assertIn("registered", daily.columns)
        self.assertIn("cnt", daily.columns)
        self.assertTrue(pd.api.types.is_datetime64_any_dtype(daily["dteday"]))

    def test_load_hourly_data_raises_clear_error_when_file_is_missing(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            with self.assertRaisesRegex(FileNotFoundError, "hour.csv"):
                load_hourly_data(Path(temp_dir))

    def test_load_daily_data_raises_clear_error_when_file_is_missing(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            with self.assertRaisesRegex(FileNotFoundError, "day.csv"):
                load_daily_data(Path(temp_dir))


if __name__ == "__main__":
    unittest.main()

