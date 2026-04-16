# Urban Bike Demand Analysis

Temporary project README for the initial repository setup.

This repository will contain a reproducible data analysis project for bike-sharing demand patterns in an urban mobility context. The final project will use the UCI Bike Sharing dataset to analyze demand by time, weather conditions, and user type.

At this stage, the repository contains the Python dependency baseline, local environment setup instructions, the raw UCI Bike Sharing dataset, and the first raw data loading and validation modules. The full analysis pipeline and reports will be added in later milestones.

## Current Status

Project phase: initial setup.

Available now:

- `requirements.txt`
- `.gitignore`
- local virtual environment setup instructions
- raw dataset files under `data/raw/`
- dataset provenance notes and checksums
- raw data loading and validation code under `src/analysis/`
- initial unit tests under `tests/`

Not available yet:

- notebooks
- reports
- figures
- runnable analysis pipeline

## Requirements

Use Python 3.13.2 for development. Python 3.10 or newer should work, but the project is currently validated with Python 3.13.2.

The project dependencies are intentionally minimal:

- `pandas`
- `numpy`
- `matplotlib`

## Dataset

The raw dataset is stored under `data/raw/`.

Current raw files:

- `data/raw/Readme.txt`
- `data/raw/day.csv`
- `data/raw/hour.csv`
- `data/raw/source_url.txt`
- `data/raw/checksums.txt`

Dataset source:

- UCI Machine Learning Repository: <https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset>
- DOI: <https://doi.org/10.24432/C5W894>
- License: Creative Commons Attribution 4.0 International (CC BY 4.0)

The raw files must remain unchanged. Future transformations will write generated outputs to `data/processed/`.

Verify raw data integrity:

```bash
shasum -a 256 -c data/raw/checksums.txt
```

Expected output:

```text
data/raw/Readme.txt: OK
data/raw/day.csv: OK
data/raw/hour.csv: OK
```

## Local Setup

Clone the repository:

```bash
git clone https://github.com/Acornyx/urban-bike-demand-analysis.git
cd urban-bike-demand-analysis
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

Upgrade `pip`:

```bash
python -m pip install --upgrade pip
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Validate the environment:

```bash
python -c "import pandas, numpy, matplotlib; print('Environment ready')"
```

If the command prints `Environment ready`, the local Python environment is correctly configured.

### VS Code Interpreter

If you use VS Code, select the project virtual environment as the Python interpreter. Otherwise, Pylance may show import errors such as `Import "pandas" could not be resolved from source` even when the package is installed.

Open the Command Palette:

```text
Cmd + Shift + P
```

Run:

```text
Python: Select Interpreter
```

Select:

```text
.venv/bin/python
```

You can verify the selected interpreter from the VS Code terminal:

```bash
which python
```

Expected path:

```text
/path/to/urban-bike-demand-analysis/.venv/bin/python
```

## Run Tests

The project uses a `src/` layout. Run tests with `PYTHONPATH=src`:

```bash
PYTHONPATH=src python -m unittest discover tests
```

At this stage, the tests verify that the raw hourly and daily CSV files can be loaded and validated through the project code.

## Load Raw Data

Example usage from Python:

```python
from analysis.load import load_daily_data, load_hourly_data

daily = load_daily_data()
hourly = load_hourly_data()
```

The loading layer reads raw files only. It does not clean, validate, aggregate, or write outputs.

## Validate Raw Data

Example usage from Python:

```python
from analysis.load import load_daily_data, load_hourly_data
from analysis.validate import validate_daily_data, validate_hourly_data

daily = load_daily_data()
hourly = load_hourly_data()

validate_daily_data(daily)
validate_hourly_data(hourly)
```

Validation checks include required columns, date range, category ranges, non-negative counts, `cnt = casual + registered`, normalized weather fields, and duplicate key records.

## Development Notes

The virtual environment is local-only and must not be committed to Git. It is ignored through `.gitignore`.

Internal planning documents are also intentionally excluded from version control. Public-facing documentation will be added as the implementation progresses.

## Planned Execution Command

Once the analysis pipeline is implemented, the project will expose a command similar to:

```bash
bash scripts/run_analysis.sh
```

That command is not available yet.

## Planned Project Outputs

Future versions of this repository will generate:

- processed datasets under `data/processed/`
- demand summary metrics
- static figures under `reports/figures/`
- a written findings report under `reports/findings.md`
- automated validation and unit tests
