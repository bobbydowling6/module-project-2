"""
Student Score Analysis — Solution
Lesson 7 Practice Exercise: pandas operations without manual loops
"""

import pandas as pd

data = {
    "student":       ["Alice", "Bob", "Charlie", "Diana", "Eve",
                      "Frank", "Grace", "Henry", "Iris", "Jack"],
    "course":        ["Python", "Python", "SQL", "SQL", "Python",
                      "SQL", "Python", "SQL", "Python", "SQL"],
    "score":         [92, 78, 85, 91, 88, 72, 95, 68, 84, 90],
    "hours_studied": [20, 12, 18, 22, 15, 8, 25, 10, 16, 19],
    "passed":        [True, True, True, True, True, False, True, False, True, True],
}
df = pd.DataFrame(data)

print("=" * 60)
print("Raw Data")
print("=" * 60)
print(df.to_string(index=False))


# --- Q1: Students in each course ---
# value_counts() counts occurrences of each unique value in a Series.
# Equivalent to a GROUP BY COUNT in SQL.
print("\n" + "=" * 60)
print("Q1 — Students per course (value_counts)")
print("=" * 60)
print(df["course"].value_counts().to_string())


# --- Q2: Average score per course ---
# groupby() splits the DataFrame by the 'course' column.
# .mean() then computes the mean of each numeric column within each group.
# We select just the 'score' column so we don't average every column.
print("\n" + "=" * 60)
print("Q2 — Average score per course (groupby + mean)")
print("=" * 60)
avg_score = df.groupby("course")["score"].mean().round(1)
print(avg_score.to_string())


# --- Q3: Top 3 students by score ---
# sort_values() sorts rows; nlargest() is a convenient shortcut.
# We use nlargest for clarity — it returns the n rows with the highest values.
print("\n" + "=" * 60)
print("Q3 — Top 3 students by score (nlargest)")
print("=" * 60)
top3 = df.nlargest(3, "score")[["student", "course", "score"]]
print(top3.to_string(index=False))


# --- Q4: Average hours studied: passed vs not passed ---
# Boolean column 'passed' works perfectly as a groupby key.
# This shows whether students who study more actually pass — spoiler: yes.
print("\n" + "=" * 60)
print("Q4 — Avg hours studied by pass/fail (groupby on boolean)")
print("=" * 60)
avg_hours = df.groupby("passed")["hours_studied"].mean().round(1)
avg_hours.index = avg_hours.index.map({True: "Passed", False: "Failed"})
print(avg_hours.to_string())


# --- Q5: Add 'grade' column ---
# pd.cut() bins continuous values into discrete intervals — perfect for grade bands.
# We use cut() instead of np.select() or apply() for its readability and vectorisation.
# right=False means the left edge is included: [90, 100) rather than (89, 100].
print("\n" + "=" * 60)
print("Q5 — Add 'grade' column (pd.cut for grade bands)")
print("=" * 60)
df["grade"] = pd.cut(
    df["score"],
    bins=[0, 70, 80, 90, 101],        # boundaries: <70, 70-79, 80-89, 90+
    labels=["F", "C", "B", "A"],
    right=False,                       # left-inclusive intervals: [70,80)
)
print(df[["student", "score", "grade"]].to_string(index=False))


# --- Q6: Grade distribution per course ---
# Combine groupby with value_counts to see the grade breakdown per course.
# unstack() pivots the inner index (grade) into columns for easy reading.
# fill_value=0 replaces NaN with 0 where a grade band has no students.
print("\n" + "=" * 60)
print("Q6 — Grade distribution per course (groupby + value_counts + unstack)")
print("=" * 60)
grade_dist = (
    df.groupby("course")["grade"]
    .value_counts()
    .unstack(fill_value=0)
    [["A", "B", "C", "F"]]   # reorder columns for clarity
)
print(grade_dist.to_string())
