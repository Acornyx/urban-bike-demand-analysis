"""Shared project constants.

The constants in this module are intentionally limited to stable filesystem
locations and raw dataset metadata. Data validation rules live in dedicated
validation modules as the project evolves.
"""

from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"

HOURLY_DATA_FILENAME = "hour.csv"
DAILY_DATA_FILENAME = "day.csv"
RAW_README_FILENAME = "Readme.txt"

HOURLY_DATA_PATH = RAW_DATA_DIR / HOURLY_DATA_FILENAME
DAILY_DATA_PATH = RAW_DATA_DIR / DAILY_DATA_FILENAME
RAW_README_PATH = RAW_DATA_DIR / RAW_README_FILENAME

DATE_COLUMN = "dteday"

COMMON_RAW_DTYPES = {
    "instant": "int64",
    "season": "int64",
    "yr": "int64",
    "mnth": "int64",
    "holiday": "int64",
    "weekday": "int64",
    "workingday": "int64",
    "weathersit": "int64",
    "temp": "float64",
    "atemp": "float64",
    "hum": "float64",
    "windspeed": "float64",
    "casual": "int64",
    "registered": "int64",
    "cnt": "int64",
}

HOURLY_RAW_DTYPES = {
    **COMMON_RAW_DTYPES,
    "hr": "int64",
}

DAILY_RAW_DTYPES = COMMON_RAW_DTYPES.copy()
