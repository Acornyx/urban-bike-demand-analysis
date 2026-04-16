"""Tests for raw data validation."""

import unittest

import pandas as pd

from analysis.load import load_daily_data, load_hourly_data
from analysis.validate import validate_daily_data, validate_hourly_data


class TestRawDataValidation(unittest.TestCase):
    def test_real_hourly_data_passes_validation(self) -> None:
        validate_hourly_data(load_hourly_data())

    def test_real_daily_data_passes_validation(self) -> None:
        validate_daily_data(load_daily_data())

    def test_missing_required_column_raises_clear_error(self) -> None:
        hourly = _sample_hourly_data().drop(columns=["cnt"])

        with self.assertRaisesRegex(ValueError, "missing required columns: cnt"):
            validate_hourly_data(hourly)

    def test_unexpected_column_raises_clear_error(self) -> None:
        daily = _sample_daily_data()
        daily["unexpected"] = "not part of raw schema"

        with self.assertRaisesRegex(ValueError, "unexpected columns: unexpected"):
            validate_daily_data(daily)

    def test_empty_data_raises_clear_error(self) -> None:
        hourly = _sample_hourly_data().head(0)

        with self.assertRaisesRegex(ValueError, "hourly data is empty"):
            validate_hourly_data(hourly)

    def test_negative_count_raises_clear_error(self) -> None:
        daily = _sample_daily_data()
        daily.loc[0, "registered"] = -1

        with self.assertRaisesRegex(ValueError, "negative count values"):
            validate_daily_data(daily)

    def test_count_identity_violation_raises_clear_error(self) -> None:
        hourly = _sample_hourly_data()
        hourly.loc[0, "cnt"] = 999

        with self.assertRaisesRegex(ValueError, "cnt must equal casual \\+ registered"):
            validate_hourly_data(hourly)

    def test_category_range_violation_raises_clear_error(self) -> None:
        daily = _sample_daily_data()
        daily.loc[0, "season"] = 5

        with self.assertRaisesRegex(ValueError, "season expected 1-4"):
            validate_daily_data(daily)

    def test_hour_range_violation_raises_clear_error(self) -> None:
        hourly = _sample_hourly_data()
        hourly.loc[0, "hr"] = 24

        with self.assertRaisesRegex(ValueError, "hr expected 0-23"):
            validate_hourly_data(hourly)

    def test_invalid_date_range_raises_clear_error(self) -> None:
        daily = _sample_daily_data()
        daily.loc[0, "dteday"] = pd.Timestamp("2010-12-31")

        with self.assertRaisesRegex(ValueError, "outside expected range"):
            validate_daily_data(daily)

    def test_normalized_value_violation_raises_clear_error(self) -> None:
        hourly = _sample_hourly_data()
        hourly.loc[0, "hum"] = 1.2

        with self.assertRaisesRegex(ValueError, "outside 0-1"):
            validate_hourly_data(hourly)

    def test_duplicate_key_raises_clear_error(self) -> None:
        hourly = _sample_hourly_data()
        hourly.loc[1, "hr"] = hourly.loc[0, "hr"]

        with self.assertRaisesRegex(ValueError, "duplicate records"):
            validate_hourly_data(hourly)


def _sample_hourly_data() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "instant": [1, 2],
            "dteday": pd.to_datetime(["2011-01-01", "2011-01-01"]),
            "season": [1, 1],
            "yr": [0, 0],
            "mnth": [1, 1],
            "hr": [0, 1],
            "holiday": [0, 0],
            "weekday": [6, 6],
            "workingday": [0, 0],
            "weathersit": [1, 1],
            "temp": [0.24, 0.22],
            "atemp": [0.2879, 0.2727],
            "hum": [0.81, 0.80],
            "windspeed": [0.0, 0.0],
            "casual": [3, 8],
            "registered": [13, 32],
            "cnt": [16, 40],
        }
    )


def _sample_daily_data() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "instant": [1],
            "dteday": pd.to_datetime(["2011-01-01"]),
            "season": [1],
            "yr": [0],
            "mnth": [1],
            "holiday": [0],
            "weekday": [6],
            "workingday": [0],
            "weathersit": [2],
            "temp": [0.344167],
            "atemp": [0.363625],
            "hum": [0.805833],
            "windspeed": [0.160446],
            "casual": [331],
            "registered": [654],
            "cnt": [985],
        }
    )


if __name__ == "__main__":
    unittest.main()

