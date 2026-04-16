"""Shared project constants."""

from datetime import date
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

COMMON_RAW_COLUMNS = (
    "instant",
    "dteday",
    "season",
    "yr",
    "mnth",
    "holiday",
    "weekday",
    "workingday",
    "weathersit",
    "temp",
    "atemp",
    "hum",
    "windspeed",
    "casual",
    "registered",
    "cnt",
)

HOURLY_RAW_COLUMNS = (
    "instant",
    "dteday",
    "season",
    "yr",
    "mnth",
    "hr",
    "holiday",
    "weekday",
    "workingday",
    "weathersit",
    "temp",
    "atemp",
    "hum",
    "windspeed",
    "casual",
    "registered",
    "cnt",
)

DAILY_RAW_COLUMNS = COMMON_RAW_COLUMNS

COUNT_COLUMNS = ("casual", "registered", "cnt")
NORMALIZED_WEATHER_COLUMNS = ("temp", "atemp", "hum", "windspeed")

EXPECTED_START_DATE = date(2011, 1, 1)
EXPECTED_END_DATE = date(2012, 12, 31)

COMMON_CATEGORY_RANGES = {
    "season": (1, 4),
    "yr": (0, 1),
    "mnth": (1, 12),
    "holiday": (0, 1),
    "weekday": (0, 6),
    "workingday": (0, 1),
    "weathersit": (1, 4),
}

HOURLY_CATEGORY_RANGES = {
    **COMMON_CATEGORY_RANGES,
    "hr": (0, 23),
}

DAILY_CATEGORY_RANGES = COMMON_CATEGORY_RANGES.copy()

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
