"""Load raw Bike Sharing dataset files.

This module is deliberately narrow: it reads raw CSV files from disk and
returns pandas DataFrames. It does not clean, validate, aggregate, or write
outputs. Those responsibilities belong to later pipeline stages.
"""

from collections.abc import Mapping
from pathlib import Path

import pandas as pd

from analysis.constants import (
    DAILY_DATA_FILENAME,
    DAILY_RAW_DTYPES,
    DATE_COLUMN,
    HOURLY_DATA_FILENAME,
    HOURLY_RAW_DTYPES,
    RAW_DATA_DIR,
)


def load_hourly_data(raw_data_dir: Path | str = RAW_DATA_DIR) -> pd.DataFrame:
    """Load the raw hourly bike-sharing dataset.

    Args:
        raw_data_dir: Directory containing the raw UCI dataset files.

    Returns:
        DataFrame with the contents of ``hour.csv``.

    Raises:
        FileNotFoundError: If ``hour.csv`` is not present.
        ValueError: If pandas cannot parse the CSV file.
    """

    return _read_raw_csv(
        Path(raw_data_dir) / HOURLY_DATA_FILENAME,
        dtypes=HOURLY_RAW_DTYPES,
        parse_dates=[DATE_COLUMN],
    )


def load_daily_data(raw_data_dir: Path | str = RAW_DATA_DIR) -> pd.DataFrame:
    """Load the raw daily bike-sharing dataset.

    Args:
        raw_data_dir: Directory containing the raw UCI dataset files.

    Returns:
        DataFrame with the contents of ``day.csv``.

    Raises:
        FileNotFoundError: If ``day.csv`` is not present.
        ValueError: If pandas cannot parse the CSV file.
    """

    return _read_raw_csv(
        Path(raw_data_dir) / DAILY_DATA_FILENAME,
        dtypes=DAILY_RAW_DTYPES,
        parse_dates=[DATE_COLUMN],
    )


def _read_raw_csv(
    file_path: Path,
    *,
    dtypes: Mapping[str, str],
    parse_dates: list[str],
) -> pd.DataFrame:
    if not file_path.is_file():
        raise FileNotFoundError(f"Required raw data file not found: {file_path}")

    try:
        return pd.read_csv(file_path, dtype=dtypes, parse_dates=parse_dates)
    except pd.errors.ParserError as exc:
        raise ValueError(f"Unable to parse raw data file: {file_path}") from exc
    except ValueError as exc:
        raise ValueError(f"Unexpected raw data schema while reading: {file_path}") from exc

