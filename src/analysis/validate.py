"""Validate raw Bike Sharing dataset contracts.

Validation functions in this module are fail-fast quality gates for raw input
data. They intentionally return ``None`` when data is valid and raise
``ValueError`` when a contract rule is violated.
"""

from collections.abc import Mapping, Sequence
from datetime import date

import pandas as pd

from analysis.constants import (
    COUNT_COLUMNS,
    DAILY_CATEGORY_RANGES,
    DAILY_RAW_COLUMNS,
    DATE_COLUMN,
    EXPECTED_END_DATE,
    EXPECTED_START_DATE,
    HOURLY_CATEGORY_RANGES,
    HOURLY_RAW_COLUMNS,
    NORMALIZED_WEATHER_COLUMNS,
)


def validate_hourly_data(df: pd.DataFrame) -> None:
    """Validate the raw hourly dataset contract."""

    _validate_raw_data(
        df,
        dataset_name="hourly",
        expected_columns=HOURLY_RAW_COLUMNS,
        category_ranges=HOURLY_CATEGORY_RANGES,
        unique_key_columns=("dteday", "hr"),
    )


def validate_daily_data(df: pd.DataFrame) -> None:
    """Validate the raw daily dataset contract."""

    _validate_raw_data(
        df,
        dataset_name="daily",
        expected_columns=DAILY_RAW_COLUMNS,
        category_ranges=DAILY_CATEGORY_RANGES,
        unique_key_columns=("dteday",),
    )


def _validate_raw_data(
    df: pd.DataFrame,
    *,
    dataset_name: str,
    expected_columns: Sequence[str],
    category_ranges: Mapping[str, tuple[int, int]],
    unique_key_columns: Sequence[str],
) -> None:
    _validate_not_empty(df, dataset_name)
    _validate_exact_columns(df, expected_columns, dataset_name)
    _validate_no_nulls(df, expected_columns, dataset_name)
    _validate_date_range(df, dataset_name)
    _validate_non_negative_counts(df, dataset_name)
    _validate_count_identity(df, dataset_name)
    _validate_category_ranges(df, category_ranges, dataset_name)
    _validate_normalized_columns(df, dataset_name)
    _validate_unique_key(df, unique_key_columns, dataset_name)


def _validate_not_empty(df: pd.DataFrame, dataset_name: str) -> None:
    if df.empty:
        raise ValueError(f"{dataset_name} data is empty")


def _validate_exact_columns(
    df: pd.DataFrame,
    expected_columns: Sequence[str],
    dataset_name: str,
) -> None:
    actual_columns = set(df.columns)
    expected_column_set = set(expected_columns)

    missing_columns = [
        column for column in expected_columns if column not in actual_columns
    ]
    unexpected_columns = sorted(actual_columns - expected_column_set)

    if missing_columns:
        raise ValueError(
            f"{dataset_name} data is missing required columns: "
            f"{', '.join(missing_columns)}"
        )

    if unexpected_columns:
        raise ValueError(
            f"{dataset_name} data has unexpected columns: "
            f"{', '.join(unexpected_columns)}"
        )


def _validate_no_nulls(
    df: pd.DataFrame,
    expected_columns: Sequence[str],
    dataset_name: str,
) -> None:
    columns_with_nulls = [
        column for column in expected_columns if df[column].isna().any()
    ]

    if columns_with_nulls:
        raise ValueError(
            f"{dataset_name} data contains null values in columns: "
            f"{', '.join(columns_with_nulls)}"
        )


def _validate_date_range(df: pd.DataFrame, dataset_name: str) -> None:
    parsed_dates = pd.to_datetime(df[DATE_COLUMN], errors="coerce")

    if parsed_dates.isna().any():
        raise ValueError(f"{dataset_name} data contains invalid dates")

    min_date = _to_date(parsed_dates.min())
    max_date = _to_date(parsed_dates.max())

    if min_date < EXPECTED_START_DATE or max_date > EXPECTED_END_DATE:
        raise ValueError(
            f"{dataset_name} data has dates outside expected range "
            f"{EXPECTED_START_DATE.isoformat()} to {EXPECTED_END_DATE.isoformat()}"
        )


def _validate_non_negative_counts(df: pd.DataFrame, dataset_name: str) -> None:
    negative_count_columns = [
        column for column in COUNT_COLUMNS if (df[column] < 0).any()
    ]

    if negative_count_columns:
        raise ValueError(
            f"{dataset_name} data contains negative count values in columns: "
            f"{', '.join(negative_count_columns)}"
        )


def _validate_count_identity(df: pd.DataFrame, dataset_name: str) -> None:
    invalid_rows = df["cnt"] != df["casual"] + df["registered"]

    if invalid_rows.any():
        raise ValueError(
            f"{dataset_name} data violates count identity: "
            "cnt must equal casual + registered"
        )


def _validate_category_ranges(
    df: pd.DataFrame,
    category_ranges: Mapping[str, tuple[int, int]],
    dataset_name: str,
) -> None:
    invalid_columns: list[str] = []

    for column, (minimum, maximum) in category_ranges.items():
        if not df[column].between(minimum, maximum).all():
            invalid_columns.append(f"{column} expected {minimum}-{maximum}")

    if invalid_columns:
        raise ValueError(
            f"{dataset_name} data contains out-of-range category values: "
            f"{', '.join(invalid_columns)}"
        )


def _validate_normalized_columns(df: pd.DataFrame, dataset_name: str) -> None:
    invalid_columns = [
        column
        for column in NORMALIZED_WEATHER_COLUMNS
        if not df[column].between(0, 1).all()
    ]

    if invalid_columns:
        raise ValueError(
            f"{dataset_name} data contains normalized values outside 0-1 in "
            f"columns: {', '.join(invalid_columns)}"
        )


def _validate_unique_key(
    df: pd.DataFrame,
    unique_key_columns: Sequence[str],
    dataset_name: str,
) -> None:
    duplicate_mask = df.duplicated(subset=list(unique_key_columns))

    if duplicate_mask.any():
        raise ValueError(
            f"{dataset_name} data contains duplicate records for key columns: "
            f"{', '.join(unique_key_columns)}"
        )


def _to_date(value: pd.Timestamp) -> date:
    return value.date()

