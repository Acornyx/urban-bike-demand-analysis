# Urban Bike Demand Analysis

Temporary project README for the initial repository setup.

This repository will contain a reproducible data analysis project for bike-sharing demand patterns in an urban mobility context. The final project will use the UCI Bike Sharing dataset to analyze demand by time, weather conditions, and user type.

At this stage, the repository only contains the Python dependency baseline and local environment setup instructions. The analysis pipeline, dataset, reports, and tests will be added in later milestones.

## Current Status

Project phase: initial setup.

Available now:

- `requirements.txt`
- `.gitignore`
- local virtual environment setup instructions

Not available yet:

- dataset files
- analysis source code
- notebooks
- reports
- figures
- tests
- runnable analysis pipeline

## Requirements

Use Python 3.13.2 for development. Python 3.10 or newer should work, but the project is currently validated with Python 3.13.2.

The project dependencies are intentionally minimal:

- `pandas`
- `numpy`
- `matplotlib`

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
