"""
Build and Use — Solution
Lesson 3 Practice Exercise: Extend LinkedList, implement Stack & Queue
"""

from collections import deque


# =============================================================================
# PART 1: Extended LinkedList
# =============================================================================

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    """Singly linked list with insert, delete, length, display, and to_list."""

    def __init__(self):
        self.head = None

    # ---- provided base methods ----

    def insert_at_end(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def display(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

    # ---- new methods ----

    def delete(self, target):
        """
        Remove the FIRST node whose data equals target.
        Returns True if found and deleted, False otherwise.

        Key decision: we need a reference to the node BEFORE the one we're
        deleting so we can re-link the chain.  Special case: deleting the head.
        Time: O(n)  Space: O(1)
        """
        # Special case: target is the head node
        if self.head and self.head.data == target:
            self.head = self.head.next   # just advance the head pointer
            return True

        # General case: walk until we find the node just before target
        current = self.head
        while current and current.next:
            if current.next.data == target:
                current.next = current.next.next   # skip over the target node
                return True
            current = current.next

        return False   # target not found

    def length(self):
        """
        Return the number of nodes.
        We must walk the whole list — there's no stored length counter.
        Time: O(n)  Space: O(1)
        """
        count = 0
        current = self.head
        while current:
            count += 1
            current = current.next
        return count

    def to_list(self):
        """
        Convert the linked list to a Python list.
        Useful for testing and interoperability with the standard library.
        Time: O(n)  Space: O(n)
        """
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result


# --- Tests ---
print("=" * 60)
print("PART 1: LinkedList")
print("=" * 60)

ll = LinkedList()
for value in [10, 20, 30, 40, 50]:
    ll.insert_at_end(value)

print("Initial list:  ", end=""); ll.display()
print(f"Length: {ll.length()}")
print(f"As Python list: {ll.to_list()}")

ll.delete(30)
print("After delete(30):", end=" "); ll.display()

ll.delete(10)   # delete head
print("After delete(10) [head]:", end=" "); ll.display()

ll.delete(99)   # target not present
print(f"delete(99) returned: {ll.delete(99)}")   # False


# =============================================================================
# PART 2: Stack — Reverse a String
# =============================================================================
# A stack is LIFO (Last In, First Out).
# We push every character onto the stack, then pop them all off.
# The last character pushed is the first popped → natural reversal.
# Python's list supports push via append() and pop() — both O(1) amortized.

def reverse_string(text):
    """
    Reverse a string using a stack (list with append/pop).
    Time: O(n)  Space: O(n)
    """
    stack = []
    for ch in text:
        stack.append(ch)   # push  — O(1)

    result = []
    while stack:
        result.append(stack.pop())   # pop from top (last in = first out) — O(1)

    return "".join(result)


print("\n" + "=" * 60)
print("PART 2: Stack — String Reversal")
print("=" * 60)
for word in ["hello", "Python", "12345"]:
    print(f"  reverse_string({word!r}) → {reverse_string(word)!r}")


# =============================================================================
# PART 3: Queue — Task Processor
# =============================================================================
# A queue is FIFO (First In, First Out) — like a real-world line.
# collections.deque is the right data structure:
#   - appendleft() / append()  → O(1)
#   - popleft()                → O(1)   (list.pop(0) would be O(n))
# We add tasks to the right (append) and process from the left (popleft).

class TaskProcessor:
    """FIFO task queue backed by collections.deque."""

    def __init__(self):
        # deque is O(1) for both append and popleft — better than list for queues
        self._queue = deque()

    def add_task(self, name):
        """Enqueue a new task at the back of the line."""
        self._queue.append(name)
        print(f"  Added task: {name!r}")

    def process_next(self):
        """
        Dequeue and return the next task (the one that has been waiting longest).
        Returns None if the queue is empty — callers should check the return value.
        """
        if not self._queue:
            return None
        task = self._queue.popleft()
        print(f"  Processing: {task!r}")
        return task


print("\n" + "=" * 60)
print("PART 3: Queue — Task Processor")
print("=" * 60)

processor = TaskProcessor()
processor.add_task("send_email")
processor.add_task("resize_image")
processor.add_task("update_database")

print()
processor.process_next()   # should print "send_email" first (FIFO)
processor.process_next()   # "resize_image" next
processor.process_next()   # "update_database" last

result = processor.process_next()   # queue is empty now
print(f"  Empty queue returns: {result}")
