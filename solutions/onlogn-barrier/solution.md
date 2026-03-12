# The O(n log n) Barrier
## Module 2 — Advanced Python, Lesson 1 Stretch Challenge

---

## Why Can't We Sort Faster Than O(n log n)?

Here's the intuition: when you sort a list using comparisons ("is A bigger than B?"), you're essentially navigating a decision tree. Every comparison splits the possibilities in half. To sort n items, there are n! (n-factorial) possible orderings — and your algorithm has to distinguish between all of them.

A binary decision tree with n! leaves needs at least log₂(n!) levels deep. By Stirling's approximation, log₂(n!) ≈ n log₂ n. So the minimum number of comparisons any comparison-based sort can need is O(n log n). That's the floor — you can't get below it no matter how clever your algorithm is.

Merge sort, heapsort, and Timsort all hit this lower bound. Quicksort hits it *on average* but can degrade to O(n²) in the worst case.

**In practice:** O(n log n) feels fast. Sorting 1 million items takes ~20 million comparisons. That's fine. But for 1 billion items, you're looking at 30 billion comparisons — that's when you start caring.

---

## Can We Ever Beat O(n log n)?

Yes — but only if you **stop comparing**. Counting sort and radix sort exploit the structure of integer data rather than comparing elements to each other.

**Constraints required:**
- Keys must be integers (or mappable to integers)
- The range of values must be known and reasonably small (say, 0–k)

These aren't always available — you can't counting-sort a list of arbitrary strings or floats — but when they are, you can sort in **O(n + k)** time, which approaches O(n) when k is small relative to n.

---

## Counting Sort — Python Implementation

```python
def counting_sort(arr: list[int], max_val: int) -> list[int]:
    """
    Sort a list of non-negative integers in O(n + max_val) time.

    How it works:
    1. Count how many times each value appears (no comparisons!)
    2. Convert counts to cumulative positions
    3. Place each element at its correct position

    Args:
        arr:     List of non-negative integers to sort.
        max_val: The maximum possible value in arr.

    Returns:
        A new sorted list.
    """
    if not arr:
        return []

    # Step 1: Count occurrences of each value.
    # counts[i] = how many times value i appears in arr.
    counts = [0] * (max_val + 1)
    for n in arr:
        counts[n] += 1

    # Step 2: Build the output by replaying the counts.
    # This is the O(n + k) pass — no element-to-element comparison anywhere.
    result = []
    for value, freq in enumerate(counts):
        result.extend([value] * freq)

    return result


# ---- Demo ----

if __name__ == "__main__":
    import random

    # Small example to show correctness
    data = [4, 2, 7, 1, 4, 2, 0, 3, 7, 1]
    print(f"Input:  {data}")
    print(f"Sorted: {counting_sort(data, max_val=7)}")
    # Expected: [0, 1, 1, 2, 2, 3, 4, 4, 7, 7]

    # Benchmark against Python's built-in sort
    import time

    n = 100_000
    max_val = 1_000  # values between 0 and 1000 — small range, counting sort wins here

    big_list = [random.randint(0, max_val) for _ in range(n)]

    t0 = time.perf_counter()
    counting_sort(big_list, max_val)
    t1 = time.perf_counter()
    print(f"\ncounting_sort ({n:,} items, max={max_val}): {(t1-t0)*1000:.2f}ms")

    t0 = time.perf_counter()
    sorted(big_list)
    t1 = time.perf_counter()
    print(f"sorted()       ({n:,} items, max={max_val}): {(t1-t0)*1000:.2f}ms")

    print("\nNote: Python's built-in sorted() (Timsort) is highly optimized C code,")
    print("so it often beats a pure-Python counting_sort even when counting sort has")
    print("better algorithmic complexity. The lesson: Big-O matters, but constants do too.")
```

---

## When to Use Each

| Algorithm | Time | Space | When to use |
|-----------|------|-------|-------------|
| Merge sort | O(n log n) | O(n) | General purpose, stable, predictable |
| Quicksort | O(n log n) avg | O(log n) | General purpose, fast in practice |
| Heapsort | O(n log n) | O(1) | When memory is constrained |
| Counting sort | O(n + k) | O(k) | Integer keys, small known range |
| Radix sort | O(d·n) | O(n + k) | Multi-digit integers, strings by prefix |

The comparison-based sorts are your default. Reach for counting sort or radix sort only when you *know* your data is integer-valued with a bounded range — then it's a genuine win.
