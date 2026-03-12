"""
Exercise: The Dunder Methods Deep Dive
Module 2 — Advanced Python, Lesson 4 Stretch Challenge
Estimated time: 25 minutes

Objective: Add special "dunder" (double-underscore) methods to a Book class
so that Python's built-in operators (==, <, len(), in) work naturally on it.

Python calls these methods automatically when you use the corresponding
operator or function. You don't call __eq__ directly — Python does it
when it sees book1 == book2.
"""


class Book:
    """
    A book in a catalog.

    Dunder methods added:
    __eq__       — enables book1 == book2  (compares title + author)
    __lt__       — enables sorted(books)   (sorts by title alphabetically)
    __len__      — enables len(book)       (returns page count)
    __contains__ — enables "word" in book  (case-insensitive title search)
    __repr__     — enables print(book)     (readable representation)
    """

    def __init__(self, title: str, author: str, year: int, pages: int):
        self.title  = title
        self.author = author
        self.year   = year
        self.pages  = pages   # needed for __len__

    # ----------------------------------------------------------
    # __repr__: called by print() and in the REPL
    # ----------------------------------------------------------

    def __repr__(self) -> str:
        return f"Book({self.title!r}, {self.author!r}, {self.year})"

    # ----------------------------------------------------------
    # __eq__: called when you write book1 == book2
    # We define "same book" as same title AND same author.
    # Year doesn't matter — a 2020 reprint is the same book as the 1995 original.
    # ----------------------------------------------------------

    def __eq__(self, other) -> bool:
        """Two books are equal if they have the same title and author."""
        if not isinstance(other, Book):
            return NotImplemented   # let Python handle comparison with non-Book types
        return (self.title.lower() == other.title.lower() and
                self.author.lower() == other.author.lower())

    # ----------------------------------------------------------
    # __lt__: called when you write book1 < book2, or sorted(books)
    # Sorting by title alphabetically (case-insensitive).
    # Python's sorted() only needs __lt__ to do a full sort.
    # ----------------------------------------------------------

    def __lt__(self, other) -> bool:
        """Less-than comparison by title — enables sorted()."""
        if not isinstance(other, Book):
            return NotImplemented
        return self.title.lower() < other.title.lower()

    # ----------------------------------------------------------
    # __len__: called when you write len(book)
    # Returns page count — makes len() meaningful on a Book.
    # ----------------------------------------------------------

    def __len__(self) -> int:
        """Return the page count of this book."""
        return self.pages

    # ----------------------------------------------------------
    # __contains__: called when you write "keyword" in book
    # Case-insensitive title search.
    # ----------------------------------------------------------

    def __contains__(self, keyword: str) -> bool:
        """Return True if keyword appears in the title (case-insensitive)."""
        return keyword.lower() in self.title.lower()


# ============================================================
# DEMO
# ============================================================

if __name__ == "__main__":
    # Create 5 books with different titles and page counts
    books = [
        Book("The Pragmatic Programmer", "David Thomas", 1999, 352),
        Book("Clean Code",               "Robert Martin", 2008, 431),
        Book("Python Crash Course",      "Eric Matthes", 2019, 544),
        Book("Design Patterns",          "Gang of Four",  1994, 395),
        Book("Automate the Boring Stuff","Al Sweigart",   2015, 504),
    ]

    # ---- sorted() — works because __lt__ is defined ----
    print("=== sorted() — alphabetical by title ===")
    for b in sorted(books):
        print(f"  {b.title:<35} ({b.pages} pages)")

    # ---- == comparison ----
    print("\n=== __eq__ — same title + author, different year ===")
    book_a = Book("Clean Code", "Robert Martin", 2008, 431)
    book_b = Book("Clean Code", "Robert Martin", 2020, 431)  # "new edition"
    book_c = Book("Clean Code", "Someone Else",  2008, 431)  # different author
    print(f"  book_a == book_b (same title+author, diff year):  {book_a == book_b}")  # True
    print(f"  book_a == book_c (same title, diff author):       {book_a == book_c}")  # False

    # ---- len() ----
    print("\n=== __len__ — page counts ===")
    for b in books:
        print(f"  len({b.title[:25]!r:<27}) = {len(b)}")

    # ---- "keyword" in book ----
    print("\n=== __contains__ — keyword search in title ===")
    target = books[2]   # "Python Crash Course"
    for kw in ["python", "crash", "COURSE", "java", "boring"]:
        print(f"  {kw!r:<10} in Python Crash Course → {kw in target}")

    # ---- Confirm sorted() result is stable and correct ----
    print("\n=== Final sorted list ===")
    sorted_books = sorted(books)
    for i, b in enumerate(sorted_books, 1):
        print(f"  {i}. {b}")
