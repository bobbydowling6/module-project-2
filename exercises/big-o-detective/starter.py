"""
Exercise: Big O Detective
Module 2 — Advanced Python & Data Handling
Estimated time: 25 minutes

Objective: Analyze Python functions and classify their time complexity,
then write and benchmark two duplicate-finding functions.
"""

import time


# ============================================================
# PART 1 — Classify These Functions
# For each function, fill in the Big O and explain why.
# ============================================================

def get_first(data):
    return data[0]
# TODO: What is the Big O of get_first? Why?
# Big O: ___
# Reason: ___


def count_matches(data, target):
    count = 0
    for item in data:
        if item == target:
            count += 1
    return count
# TODO: What is the Big O of count_matches? Why?
# Big O: ___
# Reason: ___


def all_pairs(data):
    pairs = []
    for i in data:             # outer loop
        for j in data:         # inner loop
            pairs.append((i, j))
    return pairs
# TODO: What is the Big O of all_pairs? Why?
# Big O: ___
# Reason: ___


def mystery(n):
    steps = 0
    while n > 1:
        n = n // 2
        steps += 1
    return steps
# TODO: What is the Big O of mystery? Why?
# Big O: ___
# Reason: ___


def process(data):
    total = sum(data)
    ordered = sorted(data)
    pos = ordered.index(total) if total in ordered else -1
    return pos
# TODO: What is the Big O of process? Why?
#       Hint: what is the Big O of sum()? of sorted()? Which dominates?
# Big O: ___
# Reason: ___


# ============================================================
# PART 2 — Write and Benchmark Two Duplicate Finders
# ============================================================

def has_duplicates_slow(data):
    """Check for duplicates using nested loops. Should be O(n²).

    Args:
        data: A list of numbers
    Returns:
        True if any duplicates exist, False otherwise
    """
    # TODO: Implement using two nested for loops.
    # Outer loop: pick each element by index.
    # Inner loop: compare it against every element that comes after it.
    # Return True as soon as you find a match; return False at the end.
    pass


def has_duplicates_fast(data):
    """Check for duplicates using a set. Should be O(n).

    Args:
        data: A list of numbers
    Returns:
        True if any duplicates exist, False otherwise
    """
    # TODO: Implement using a set called 'seen'.
    # Loop through data once. If the item is already in 'seen', return True.
    # Otherwise add it to 'seen'. Return False if you finish without finding one.
    pass


def benchmark(func, data, label):
    """Time a function call and return elapsed milliseconds."""
    start = time.time()
    result = func(data)
    elapsed = (time.time() - start) * 1000
    print(f"  {label:<25} result={result}  time={elapsed:.3f} ms")
    return elapsed


# ============================================================
# BENCHMARKING — run this after implementing both functions
# ============================================================
if __name__ == "__main__":
    print("=" * 60)
    print("Duplicate Detection Benchmark")
    print("=" * 60)
    print(f"  {'Function':<25} {'Result':<14} {'Time'}")
    print(f"  {'-'*25} {'-'*14} {'-'*12}")

    for size in [1000, 5000, 10_000]:
        # Build a list with no duplicates, then force one at the very end.
        # Putting the duplicate last is worst-case for the slow version.
        test_data = list(range(size))
        test_data.append(size - 1)   # duplicate of the last element

        print(f"\n  Size = {size:,}:")
        t_slow = benchmark(has_duplicates_slow, test_data, "has_duplicates_slow")
        t_fast = benchmark(has_duplicates_fast, test_data, "has_duplicates_fast")

        if t_slow and t_fast:
            print(f"  → Fast version was {t_slow / t_fast:.1f}x faster")
