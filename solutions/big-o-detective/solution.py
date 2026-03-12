"""
Big O Detective — Solution
Lesson 1 Practice Exercise: Identify and compare time complexities
"""

import time


# =============================================================================
# PART 1: Big O Classification
# =============================================================================

# O(1) — Constant time.
# No matter how large 'data' is, we always do exactly one operation: index lookup.
def get_first(data):
    return data[0]


# O(n) — Linear time.
# We visit each element once. If the list doubles, the work doubles.
def count_matches(data, target):
    count = 0
    for item in data:          # one pass through n elements
        if item == target:
            count += 1
    return count


# O(n²) — Quadratic time.
# Nested loops: for each of the n elements, we loop through all n elements again.
# Total operations ≈ n × n = n².
def all_pairs(data):
    pairs = []
    for i in data:             # outer loop: n iterations
        for j in data:         # inner loop: n iterations each time
            pairs.append((i, j))
    return pairs


# O(log n) — Logarithmic time.
# Each iteration we cut n in half. Starting from n, we reach 1 in log₂(n) steps.
def mystery(n):
    steps = 0
    while n > 1:
        n = n // 2             # halve n each time → log₂(n) iterations
        steps += 1
    return steps


# O(n log n) — Linearithmic time.
# sum() is O(n), sorted() is O(n log n), and list.index() is O(n).
# The dominant term is O(n log n) from sorted().
def process(data):
    total = sum(data)          # O(n)
    ordered = sorted(data)     # O(n log n) ← dominates
    pos = ordered.index(total) if total in ordered else -1  # O(n)
    return pos


# Print the classifications
print("=" * 60)
print("PART 1: Big O Classifications")
print("=" * 60)
classifications = [
    ("get_first(data)",          "O(1)",       "Single index access — same cost regardless of size"),
    ("count_matches(data, t)",   "O(n)",       "One loop over n elements"),
    ("all_pairs(data)",          "O(n²)",      "Nested loops — n × n pairs"),
    ("mystery(n)",               "O(log n)",   "Halves n each iteration"),
    ("process(data)",            "O(n log n)", "Dominated by sorted(), which uses Timsort"),
]
for name, complexity, reason in classifications:
    print(f"  {name:<30} {complexity:<12} {reason}")


# =============================================================================
# PART 2: Duplicate Detection — O(n²) vs O(n)
# =============================================================================

def has_duplicates_slow(data):
    """
    O(n²) — Compare every element against every other element.
    Outer loop picks a candidate; inner loop checks the rest of the list.
    For n=10,000 this is ~100,000,000 comparisons.
    """
    for i in range(len(data)):          # outer loop: n iterations
        for j in range(i + 1, len(data)):  # inner loop: up to n-1 iterations
            if data[i] == data[j]:
                return True
    return False


def has_duplicates_fast(data):
    """
    O(n) — Use a set as a 'seen' tracker.
    Set lookup and insertion are both O(1) on average (hash table).
    We only pass through the list once.
    Trade-off: uses O(n) extra space for the set.
    """
    seen = set()                # O(n) space
    for item in data:           # O(n) time — single pass
        if item in seen:        # O(1) average — hash lookup
            return True
        seen.add(item)          # O(1) average
    return False


def benchmark(func, data, label):
    """Time a function call and return elapsed milliseconds."""
    start = time.time()
    result = func(data)
    elapsed = (time.time() - start) * 1000  # convert to ms
    print(f"  {label:<25} result={result}  time={elapsed:.3f} ms")
    return elapsed


print("\n" + "=" * 60)
print("PART 2: Duplicate Detection Benchmark")
print("=" * 60)
print(f"  {'Function':<25} {'Result':<14} {'Time'}")
print(f"  {'-'*25} {'-'*14} {'-'*12}")

for size in [1000, 5000, 10_000]:
    # Build a list with NO duplicates first, then force one duplicate at the end.
    # The duplicate is at the very end so the slow version must scan the entire list —
    # this gives us the worst-case behavior for a fair comparison.
    test_data = list(range(size))
    test_data.append(size - 1)   # duplicate of the last element

    print(f"\n  Size = {size:,} (duplicate forced at end — worst case for slow version):")
    t_slow = benchmark(has_duplicates_slow, test_data, "has_duplicates_slow")
    t_fast = benchmark(has_duplicates_fast, test_data, "has_duplicates_fast")

    if t_slow > 0 and t_fast > 0:
        speedup = t_slow / t_fast
        print(f"  → Fast version was {speedup:.1f}x faster")

print("\n" + "=" * 60)
print("Key takeaway: O(n) with O(n) extra space vs O(n²) with O(1) extra space.")
print("For duplicate detection the set approach is almost always the right choice.")
print("=" * 60)
