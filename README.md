# Module Project 2 — Employee Survey Pipeline

This repository contains a small data pipeline that cleans, analyzes, visualizes,
and exports an employee survey dataset.

Quick start

1. Install dependencies (Python 3.8+ recommended):

```bash
python3 -m pip install pandas matplotlib
```

2. Run the pipeline:

```bash
cd project/starter
python main.py
```

3. Outputs will be written to the `output/` directory:

- `output/charts.png` — generated charts
- `output/clean_employees.csv` — cleaned dataset

Notes

- `project/starter/pipeline.py` implements the `DataPipeline` class. The file was
  updated to use a headless matplotlib backend and to ensure output directories
  are created before saving files.
- This repo was updated and pushed to https://github.com/bobbydowling6/module-project-2

If you want a different README structure or extra sections (license, tests,
contributing), tell me what to include and I'll update it.
