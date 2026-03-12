# Data Processing Pipeline — Complete Solution

## Setup

```bash
pip install -r requirements.txt
```

## Run

```bash
python main.py
```

## Output

| File | Description |
|------|-------------|
| `output/charts.png` | Three-panel visualization |
| `output/clean_employees.csv` | Cleaned dataset ready for analysis |

## What the pipeline does

1. **Load** — reads `data/messy_employee_survey.csv`
2. **Clean** — deduplicates, standardizes names/departments/locations, converts salary/scores to numeric, removes invalid values, parses dates
3. **Analyze** — computes avg salary by dept, avg satisfaction by dept, headcount by location, experience–salary correlation, and satisfaction by location
4. **Visualize** — saves three charts to `output/charts.png`
5. **Export** — writes cleaned CSV to `output/clean_employees.csv`
