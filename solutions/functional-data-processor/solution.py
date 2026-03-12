"""
Functional Data Processor — Solution
Lesson 5 Practice Exercise: list comprehensions, map, filter, lambda, sorted
No for-loops with append allowed — every operation uses a functional pattern.
"""

products = [
    {"name": "Laptop",      "price": 999.99, "category": "electronics", "in_stock": True},
    {"name": "Python Book", "price":  39.99, "category": "books",       "in_stock": True},
    {"name": "Headphones",  "price": 149.99, "category": "electronics", "in_stock": False},
    {"name": "Desk Lamp",   "price":  29.99, "category": "home",        "in_stock": True},
    {"name": "AI Textbook", "price":  89.99, "category": "books",       "in_stock": True},
    {"name": "Monitor",     "price": 349.99, "category": "electronics", "in_stock": True},
    {"name": "Notebook",    "price":   4.99, "category": "office",      "in_stock": True},
    {"name": "Keyboard",    "price":  79.99, "category": "electronics", "in_stock": False},
]


# --- Task 1: Get all in-stock products ---
# Pattern: filter() — keeps only items where the predicate is True.
# filter() returns a lazy iterator; we wrap it in list() to materialise it.
in_stock = list(filter(lambda p: p["in_stock"], products))

print("=" * 60)
print("Task 1 — In-stock products (filter)")
print("=" * 60)
for p in in_stock:
    print(f"  {p['name']}")


# --- Task 2: Add discounted_price field (10% off) ---
# Pattern: map() — transforms every item in the iterable.
# We create BRAND NEW dicts using {**p, ...} (spread/unpack) so the original
# products list is never mutated.
discounted = list(map(
    lambda p: {**p, "discounted_price": round(p["price"] * 0.90, 2)},
    products
))

print("\n" + "=" * 60)
print("Task 2 — Discounted prices (map, no mutation)")
print("=" * 60)
for p in discounted:
    print(f"  {p['name']:<15} original=${p['price']:>7.2f}  discounted=${p['discounted_price']:>7.2f}")

# Confirm originals unchanged
assert "discounted_price" not in products[0], "Original should not be mutated!"


# --- Task 3: Electronics under $200 ---
# Pattern: filter() with a compound predicate (two conditions in one lambda).
cheap_electronics = list(filter(
    lambda p: p["category"] == "electronics" and p["price"] < 200,
    products
))

print("\n" + "=" * 60)
print("Task 3 — Electronics under $200 (filter, two conditions)")
print("=" * 60)
for p in cheap_electronics:
    print(f"  {p['name']:<15} ${p['price']:.2f}")


# --- Task 4: Sort all products by price, lowest first ---
# Pattern: sorted() with a key lambda.
# sorted() never modifies the original list — it always returns a new list.
by_price = sorted(products, key=lambda p: p["price"])

print("\n" + "=" * 60)
print("Task 4 — All products sorted by price (sorted + key lambda)")
print("=" * 60)
for p in by_price:
    print(f"  ${p['price']:>7.2f}  {p['name']}")


# --- Task 5: Total value of all in-stock products ---
# Pattern: sum() with a generator expression (concise list-comprehension-like syntax).
# A generator expression is lazy (no intermediate list) — good for large datasets.
total_value = sum(p["price"] for p in products if p["in_stock"])

print("\n" + "=" * 60)
print("Task 5 — Total in-stock value (sum + generator expression)")
print("=" * 60)
print(f"  Total: ${total_value:.2f}")


# --- Task 6: Group products by category ---
# Pattern: dict comprehension.
# First we collect the unique category names, then build a dict mapping
# each category to its filtered list of products.
# Alternative: itertools.groupby — but that requires sorting first, so a
# dict comprehension is simpler here.
categories = {p["category"] for p in products}   # set comprehension for unique values
grouped = {
    cat: [p for p in products if p["category"] == cat]
    for cat in sorted(categories)    # sort for deterministic output
}

print("\n" + "=" * 60)
print("Task 6 — Products grouped by category (dict comprehension)")
print("=" * 60)
for cat, items in grouped.items():
    names = ", ".join(p["name"] for p in items)
    print(f"  {cat:<12}: {names}")

print("\nOriginal products list unchanged:", len(products), "items")
