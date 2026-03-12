"""
pipeline.py — Complete Solution
DataPipeline: load → clean → analyze → visualize → export
"""

import os
import re

import matplotlib
matplotlib.use("Agg")   # non-interactive backend — works without a display
import matplotlib.pyplot as plt
import pandas as pd


class DataPipeline:
    """
    A reusable data processing pipeline for employee survey data.

    Design decision: each stage (clean, analyze, visualize, export) is a
    separate method so students can run them independently during development
    and understand where each transformation happens.  The `run()` method
    chains them all together for production use.
    """

    # Canonical spellings for departments and locations.
    # We map every messy variant to one of these keys.
    DEPT_MAP = {
        "engineering": "Engineering",
        "eng":         "Engineering",
        "marketing":   "Marketing",
        "mktg":        "Marketing",
        "sales":       "Sales",
        "hr":          "HR",
        "human resources": "HR",
        "h.r.":        "HR",
        "finance":     "Finance",
        "fin":         "Finance",
    }

    LOC_MAP = {
        "new york":        "New York",
        "nyc":             "New York",
        "chicago":         "Chicago",
        "chi":             "Chicago",
        "austin":          "Austin",
        "austin, tx":      "Austin",
        "atx":             "Austin",
        "seattle":         "Seattle",
        "sea":             "Seattle",
        "remote":          "Remote",
        "work from home":  "Remote",
    }

    def __init__(self, filepath):
        """
        Load the CSV into a DataFrame.
        Raises FileNotFoundError if the path doesn't exist.
        """
        try:
            self.df = pd.read_csv(filepath)
        except FileNotFoundError:
            raise FileNotFoundError(f"Data file not found: {filepath}")
        except Exception as e:
            raise RuntimeError(f"Failed to load data: {e}") from e

        self._original_shape = self.df.shape
        print(f"Loaded {self.df.shape[0]} rows × {self.df.shape[1]} columns from {filepath}")

    # -------------------------------------------------------------------------
    # CLEAN
    # -------------------------------------------------------------------------

    def clean(self):
        """
        Apply all cleaning steps in sequence and print a summary.
        Returns self so calls can be chained: pipeline.clean().analyze()
        """
        df = self.df

        # 1. Remove duplicate employee_id rows.
        #    Keep the first occurrence; drop subsequent duplicates.
        #    Design choice: we prefer the earlier record on the assumption that
        #    the first survey response is the most complete.
        before = len(df)
        df = df.drop_duplicates(subset=["employee_id"], keep="first")
        print(f"  [clean] Removed {before - len(df)} duplicate employee_id rows")

        # 2. Standardize name — strip whitespace, convert to Title Case.
        df["name"] = df["name"].str.strip().str.title()

        # 3. Normalize department names.
        #    .str.strip().str.lower() gives us a clean lookup key; DEPT_MAP
        #    provides the canonical value.  fillna keeps original if unknown.
        df["department"] = (
            df["department"]
            .str.strip()
            .str.lower()
            .map(self.DEPT_MAP)
        )
        unknown_depts = df["department"].isna().sum()
        if unknown_depts:
            print(f"  [clean] {unknown_depts} rows have unrecognized department — set to NaN")

        # 4. Normalize office locations using the same pattern.
        df["office_location"] = (
            df["office_location"]
            .str.strip()
            .str.lower()
            .map(self.LOC_MAP)
        )
        unknown_locs = df["office_location"].isna().sum()
        if unknown_locs:
            print(f"  [clean] {unknown_locs} rows have unrecognized office_location — set to NaN")

        # 5. Convert salary to a clean float.
        #    Some values look like "$75,000.00" — remove "$" and "," before parsing.
        def parse_salary(val):
            try:
                cleaned = re.sub(r"[$,]", "", str(val))
                result = float(cleaned)
                return result if result > 0 else None   # negative = invalid
            except (ValueError, TypeError):
                return None

        df["salary"] = df["salary"].apply(parse_salary)
        missing_salary = df["salary"].isna().sum()
        print(f"  [clean] {missing_salary} salary values are missing or invalid (set to NaN)")

        # 6. Convert years_experience to numeric; cap the outlier at 50.
        #    150 years of experience is clearly a data entry error.
        df["years_experience"] = pd.to_numeric(df["years_experience"], errors="coerce")
        outliers = (df["years_experience"] > 50).sum()
        if outliers:
            df.loc[df["years_experience"] > 50, "years_experience"] = None
            print(f"  [clean] {outliers} years_experience outlier(s) > 50 removed")

        # 7. Validate satisfaction_score: must be 1–10.
        df["satisfaction_score"] = pd.to_numeric(df["satisfaction_score"], errors="coerce")
        invalid_sat = ((df["satisfaction_score"] < 1) | (df["satisfaction_score"] > 10)).sum()
        if invalid_sat:
            df.loc[
                (df["satisfaction_score"] < 1) | (df["satisfaction_score"] > 10),
                "satisfaction_score"
            ] = None
            print(f"  [clean] {invalid_sat} satisfaction_score value(s) out of 1–10 range removed")

        # 8. Parse survey_date.
        #    Multiple formats coexist: MM/DD/YYYY, YYYY-MM-DD, DD-MM-YYYY.
        #    We try each format string explicitly — this avoids ambiguity warnings
        #    and is more robust than relying on pandas' auto-detection.
        def parse_date(val):
            if pd.isna(val):
                return pd.NaT
            for fmt in ["%m/%d/%Y", "%Y-%m-%d", "%d-%m-%Y"]:
                try:
                    return pd.to_datetime(val, format=fmt)
                except (ValueError, TypeError):
                    pass
            return pd.NaT

        df["survey_date"] = df["survey_date"].apply(parse_date)
        unparsed = df["survey_date"].isna().sum()
        if unparsed:
            print(f"  [clean] {unparsed} survey_date value(s) could not be parsed")

        self.df = df

        print(f"\n  [clean] Final shape: {df.shape[0]} rows × {df.shape[1]} columns")
        print(f"  [clean] Missing values per column:\n{df.isnull().sum().to_string()}")
        return self

    # -------------------------------------------------------------------------
    # ANALYZE
    # -------------------------------------------------------------------------

    def analyze(self):
        """
        Compute summary statistics and return a results dict.
        Prints formatted tables to stdout.
        """
        df = self.df
        results = {}

        print("\n" + "=" * 60)
        print("ANALYSIS RESULTS")
        print("=" * 60)

        # 1. Average salary by department
        avg_salary = df.groupby("department")["salary"].mean().round(0)
        results["avg_salary_by_dept"] = avg_salary
        print("\nAverage Salary by Department:")
        print(avg_salary.to_string())

        # 2. Average satisfaction by department
        avg_sat = df.groupby("department")["satisfaction_score"].mean().round(2)
        results["avg_satisfaction_by_dept"] = avg_sat
        print("\nAverage Satisfaction Score by Department:")
        print(avg_sat.to_string())

        # 3. Headcount by office location
        headcount = df["office_location"].value_counts()
        results["headcount_by_location"] = headcount
        print("\nHeadcount by Office Location:")
        print(headcount.to_string())

        # 4. Experience–salary correlation
        #    We use Pearson correlation: +1 = perfect positive, 0 = no relationship.
        #    Drop rows where either is NaN before computing.
        corr_df = df[["years_experience", "salary"]].dropna()
        correlation = corr_df["years_experience"].corr(corr_df["salary"])
        results["experience_salary_correlation"] = round(correlation, 3)
        print(f"\nExperience–Salary Correlation: {correlation:.3f}")
        if correlation > 0.5:
            print("  → Strong positive relationship: more experience = higher salary")
        elif correlation > 0.2:
            print("  → Moderate positive relationship")
        else:
            print("  → Weak or no linear relationship")

        # 5. Additional insight: satisfaction by location
        sat_by_loc = df.groupby("office_location")["satisfaction_score"].mean().round(2)
        results["avg_satisfaction_by_location"] = sat_by_loc
        print("\nAverage Satisfaction Score by Location:")
        print(sat_by_loc.to_string())

        self._results = results
        return results

    # -------------------------------------------------------------------------
    # VISUALIZE
    # -------------------------------------------------------------------------

    def visualize(self, output_path="output/charts.png"):
        """
        Create and save at least 2 charts.
        output_path: where to save the PNG file.
        """
        df = self.df
        os.makedirs(os.path.dirname(output_path) if os.path.dirname(output_path) else ".", exist_ok=True)

        fig, axes = plt.subplots(1, 3, figsize=(16, 5))
        fig.suptitle("Employee Survey Analysis", fontsize=14, fontweight="bold")

        # --- Chart 1: Average salary by department (bar) ---
        avg_salary = df.groupby("department")["salary"].mean().dropna().sort_values(ascending=False)
        axes[0].bar(avg_salary.index, avg_salary.values, color="steelblue")
        axes[0].set_title("Avg Salary by Department")
        axes[0].set_xlabel("Department")
        axes[0].set_ylabel("Average Salary ($)")
        axes[0].tick_params(axis="x", rotation=15)
        # Format y-axis as currency
        axes[0].yaxis.set_major_formatter(
            plt.FuncFormatter(lambda x, _: f"${x:,.0f}")
        )

        # --- Chart 2: Satisfaction score histogram ---
        sat_clean = df["satisfaction_score"].dropna()
        axes[1].hist(sat_clean, bins=10, range=(1, 11), color="darkorange", edgecolor="white")
        axes[1].set_title("Satisfaction Score Distribution")
        axes[1].set_xlabel("Score (1–10)")
        axes[1].set_ylabel("Number of Employees")
        axes[1].set_xticks(range(1, 11))

        # --- Chart 3 (Bonus): Headcount by location (horizontal bar) ---
        headcount = df["office_location"].value_counts().dropna()
        axes[2].barh(headcount.index, headcount.values, color="seagreen")
        axes[2].set_title("Headcount by Office Location")
        axes[2].set_xlabel("Number of Employees")

        plt.tight_layout()
        plt.savefig(output_path, dpi=120, bbox_inches="tight")
        plt.close()
        print(f"\nCharts saved to: {output_path}")

    # -------------------------------------------------------------------------
    # EXPORT
    # -------------------------------------------------------------------------

    def export(self, output_path="output/clean_employees.csv"):
        """
        Save the cleaned DataFrame to a CSV file.
        """
        try:
            os.makedirs(os.path.dirname(output_path) if os.path.dirname(output_path) else ".", exist_ok=True)
            self.df.to_csv(output_path, index=False)
            print(f"Cleaned data exported to: {output_path}")
        except Exception as e:
            raise RuntimeError(f"Failed to export data: {e}") from e

    # -------------------------------------------------------------------------
    # RUN — execute the full pipeline
    # -------------------------------------------------------------------------

    def run(self):
        """
        Execute clean → analyze → visualize → export in sequence.
        Returns the results dict from analyze().
        """
        self.clean()
        results = self.analyze()

        # Derive output paths relative to the script's directory
        base_dir = os.path.dirname(__file__)
        charts_path = os.path.join(base_dir, "output", "charts.png")
        csv_path    = os.path.join(base_dir, "output", "clean_employees.csv")

        self.visualize(charts_path)
        self.export(csv_path)

        return results
