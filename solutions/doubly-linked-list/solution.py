"""
Exercise: The Doubly Linked List
Module 2 — Advanced Python, Lesson 3 Stretch Challenge
Estimated time: 30 minutes

Objective: Extend a singly linked list to a doubly linked list where each
node has both next AND prev pointers. Understand the tradeoffs.

============================================================
Key advantages of a doubly linked list:

1. O(1) insert_at_end — keep a tail pointer; no traversal needed
   Singly linked: O(n) (must walk to the last node first)
   Doubly linked: O(1) (tail always points to the last node)

2. O(1) delete (when you have the node) — know both neighbors immediately
   Singly linked: O(n) to find the previous node
   Doubly linked: O(1) since node.prev gives us the predecessor directly

3. O(n) display_reverse — traverse from tail to head using prev pointers
   Singly linked: impossible without converting to a list first
============================================================
"""


class DoublyNode:
    """A node in a doubly linked list — stores data, next pointer, and prev pointer."""

    def __init__(self, data):
        self.data = data
        self.next = None   # points to the node AFTER this one
        self.prev = None   # points to the node BEFORE this one

    def __repr__(self):
        return f"DoublyNode({self.data!r})"


class DoublyLinkedList:
    """
    A doubly linked list.

    Maintains both a head (first node) and tail (last node) pointer.
    The tail pointer makes insert_at_end O(1) instead of O(n).
    """

    def __init__(self):
        self.head = None
        self.tail = None   # <- the key addition over a singly linked list

    # ----------------------------------------------------------
    # INSERT AT END — O(1) because we have a tail pointer
    # ----------------------------------------------------------

    def insert_at_end(self, data) -> None:
        """Append a new node to the end. O(1) — no traversal needed."""
        new_node = DoublyNode(data)

        if self.head is None:
            # Empty list — new node is both head and tail
            self.head = new_node
            self.tail = new_node
            return

        # Wire up the new node's prev, then update tail
        new_node.prev = self.tail
        self.tail.next = new_node
        self.tail = new_node

    # ----------------------------------------------------------
    # INSERT AT BEGINNING — O(1)
    # ----------------------------------------------------------

    def insert_at_beginning(self, data) -> None:
        """Prepend a new node before the current head. O(1)."""
        new_node = DoublyNode(data)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
            return

        new_node.next = self.head
        self.head.prev = new_node
        self.head = new_node

    # ----------------------------------------------------------
    # DELETE — O(n) to find the node, O(1) to remove it
    # (no separate traversal needed to find the previous node)
    # ----------------------------------------------------------

    def delete(self, target) -> bool:
        """
        Remove the first node with the given value.

        Returns True if found and deleted, False if not found.
        The prev pointer lets us fix up both neighbors in O(1) once found.
        """
        current = self.head

        while current:
            if current.data == target:
                # Fix the previous node's next pointer
                if current.prev:
                    current.prev.next = current.next
                else:
                    # Deleting the head — update head pointer
                    self.head = current.next

                # Fix the next node's prev pointer
                if current.next:
                    current.next.prev = current.prev
                else:
                    # Deleting the tail — update tail pointer
                    self.tail = current.prev

                return True

            current = current.next

        return False   # value not found

    # ----------------------------------------------------------
    # DISPLAY — O(n) forward from head
    # ----------------------------------------------------------

    def display(self) -> None:
        """Print the list forward: 10 <-> 20 <-> 30 <-> None"""
        parts = []
        current = self.head
        while current:
            parts.append(str(current.data))
            current = current.next
        print(" <-> ".join(parts) + " <-> None")

    # ----------------------------------------------------------
    # DISPLAY REVERSE — O(n) backward from tail using prev pointers
    # No conversion to Python list needed!
    # ----------------------------------------------------------

    def display_reverse(self) -> None:
        """Print the list backward: 30 <-> 20 <-> 10 <-> None"""
        parts = []
        current = self.tail     # start at the tail
        while current:
            parts.append(str(current.data))
            current = current.prev  # walk backward using prev pointers
        print(" <-> ".join(parts) + " <-> None")

    def __len__(self) -> int:
        count = 0
        current = self.head
        while current:
            count += 1
            current = current.next
        return count


# ============================================================
# TEST CODE
# ============================================================

if __name__ == "__main__":
    dll = DoublyLinkedList()

    # Insert 5 values at the end
    for value in [10, 20, 30, 40, 50]:
        dll.insert_at_end(value)

    print("After inserting 10, 20, 30, 40, 50:")
    print("Forward:  ", end=""); dll.display()
    print("Backward: ", end=""); dll.display_reverse()
    print(f"Length:   {len(dll)}")

    # Insert at beginning
    dll.insert_at_beginning(5)
    print("\nAfter insert_at_beginning(5):")
    print("Forward:  ", end=""); dll.display()

    # Delete the middle value (30)
    removed = dll.delete(30)
    print(f"\nAfter delete(30) — found: {removed}:")
    print("Forward:  ", end=""); dll.display()
    print("Backward: ", end=""); dll.display_reverse()
    print(f"Length:   {len(dll)}")

    # Delete the head
    dll.delete(5)
    print("\nAfter delete(5) [was head]:")
    print("Forward:  ", end=""); dll.display()

    # Delete the tail
    dll.delete(50)
    print("\nAfter delete(50) [was tail]:")
    print("Forward:  ", end=""); dll.display()
    print("Backward: ", end=""); dll.display_reverse()

    # Delete nonexistent value
    found = dll.delete(999)
    print(f"\ndelete(999) → {found} (expected False)")
