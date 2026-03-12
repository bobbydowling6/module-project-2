"""
main.py — Complete Solution entry point
Runs the full DataPipeline and prints a summary of results.
"""

import os
from pipeline import DataPipeline

DATA_PATH = os.path.join(os.path.dirname(__file__), "data", "messy_employee_survey.csv")


def main():
    print("=" * 60)
    print("Employee Survey Data Pipeline")
    print("=" * 60)

    pipeline = DataPipeline(DATA_PATH)
    results  = pipeline.run()

    print("\n" + "=" * 60)
    print("Pipeline complete. Summary:")
    print("=" * 60)
    print(f"  Avg salary (Engineering) : "
          f"${results['avg_salary_by_dept'].get('Engineering', float('nan')):,.0f}")
    print(f"  Experience–Salary corr   : {results['experience_salary_correlation']}")
    print(f"  Top location by headcount: {results['headcount_by_location'].idxmax()}")


if __name__ == "__main__":
    main()
