"""
Library Catalog — Solution
Lesson 4 Practice Exercise: OOP with inheritance, overriding, and a catalog class
"""


# =============================================================================
# Book — base class
# =============================================================================

class Book:
    """
    Represents a physical book in the library.

    Design decision: We store `checked_out` as a boolean because a physical
    book can only be in one place at a time.  EBook overrides this with a
    counter to allow multiple simultaneous checkouts.
    """

    def __init__(self, title, author, year):
        # Validate year early — better to raise immediately than store bad data
        if not isinstance(year, int) or year <= 0:
            raise ValueError(f"year must be a positive integer, got {year!r}")
        self.title = title
        self.author = author
        self.year = year
        self.checked_out = False   # physical copy: either available or not

    def check_out(self):
        """Mark the book as checked out.  Raises if already out."""
        if self.checked_out:
            raise ValueError(f"{self.title!r} is already checked out.")
        self.checked_out = True

    def return_book(self):
        """Return the book to the shelf.  Raises if it wasn't checked out."""
        if not self.checked_out:
            raise ValueError(f"{self.title!r} was not checked out.")
        self.checked_out = False

    def __repr__(self):
        status = "OUT" if self.checked_out else "available"
        return f"Book({self.title!r}, {self.author!r}, {self.year}) [{status}]"


# =============================================================================
# EBook — subclass of Book
# =============================================================================

class EBook(Book):
    """
    An electronic book.

    Why inherit from Book?  EBook shares most attributes and behaviour
    (title, author, year, search, catalog methods).  Inheritance lets us
    reuse all of that and only override what genuinely differs.

    Key difference: digital files can be "checked out" by multiple users
    simultaneously, so we replace the boolean with an integer counter.
    """

    def __init__(self, title, author, year, file_size_mb):
        super().__init__(title, author, year)
        self.file_size_mb = file_size_mb
        # Override: use a counter instead of a boolean
        # We inherit self.checked_out = False, but we'll ignore it for EBooks.
        self._checkout_count = 0

    @property
    def checked_out(self):
        """Make checked_out readable as a bool for catalog compatibility."""
        return self._checkout_count > 0

    @checked_out.setter
    def checked_out(self, value):
        # Called by Book.__init__ with False — just ignore it for EBooks
        pass

    def check_out(self):
        """
        Increment the checkout counter.
        Unlike physical books, multiple users can hold the same EBook.
        """
        self._checkout_count += 1

    def return_book(self):
        """Decrement the counter; guard against going below zero."""
        if self._checkout_count == 0:
            raise ValueError(f"{self.title!r} has no active checkouts to return.")
        self._checkout_count -= 1

    def __repr__(self):
        # Override to include file size and active checkout count
        return (
            f"EBook({self.title!r}, {self.author!r}, {self.year}, "
            f"{self.file_size_mb} MB) [{self._checkout_count} active checkout(s)]"
        )


# =============================================================================
# Catalog — container and search layer
# =============================================================================

class Catalog:
    """
    Holds a collection of Book (and EBook) objects and provides search methods.

    Design decision: We store books in a plain list.  For a real library system
    you'd use a database, but a list is fine for a small in-memory catalog and
    keeps the implementation simple.
    """

    def __init__(self):
        self.books = []

    def add_book(self, book):
        """Add a Book or EBook to the catalog."""
        self.books.append(book)

    def search_by_author(self, author):
        """Return all books whose author matches (case-insensitive)."""
        query = author.lower()
        return [b for b in self.books if query in b.author.lower()]

    def search_by_title(self, keyword):
        """
        Case-insensitive partial match on title.
        'python' matches 'Python Crash Course', 'Learning Python', etc.
        """
        query = keyword.lower()
        return [b for b in self.books if query in b.title.lower()]

    def get_available(self):
        """Return books that are currently available (not checked out)."""
        return [b for b in self.books if not b.checked_out]

    def summary(self):
        """Print a brief catalog summary."""
        total     = len(self.books)
        available = len(self.get_available())
        ebooks    = sum(1 for b in self.books if isinstance(b, EBook))
        print(f"\nCatalog Summary:")
        print(f"  Total books : {total}")
        print(f"  Available   : {available}")
        print(f"  Checked out : {total - available}")
        print(f"  EBooks      : {ebooks}")


# =============================================================================
# Test code from the exercise specification
# =============================================================================
print("=" * 60)
print("Library Catalog — Tests")
print("=" * 60)

catalog = Catalog()
catalog.add_book(Book("Python Crash Course", "Eric Matthes", 2019))
catalog.add_book(Book("Clean Code", "Robert Martin", 2008))
catalog.add_book(EBook("AI Engineering", "Chip Huyen", 2025, 15.2))

results = catalog.search_by_title("python")
print(f"\nsearch_by_title('python'): {results}")   # Should find "Python Crash Course"

catalog.books[0].check_out()
available = catalog.get_available()
print(f"Available: {len(available)} books")         # 2 (Clean Code + AI Engineering)

catalog.summary()

# Extra: demonstrate EBook multi-checkout
print("\nEBook multi-checkout demo:")
ebook = catalog.books[2]
ebook.check_out()
ebook.check_out()
print(f"  After 2 checkouts: {ebook}")
ebook.return_book()
print(f"  After 1 return   : {ebook}")
