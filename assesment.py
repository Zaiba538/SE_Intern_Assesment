"""
Data Structures & Systems Design Assessment
Problem 1: LRU Cache
Problem 2: Event Scheduler
"""

from typing import List, Tuple
import heapq


# =====================================================
# Problem 1: LRU Cache Implementation
# =====================================================

class Node:
    """
    Node used in the doubly linked list.
    """

    def __init__(self, key: int, value: int):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:
    """
    LRU Cache using:
    1. Hash Map (Dictionary)
    2. Doubly Linked List

    Time Complexity:
    - get(): O(1)
    - put(): O(1)
    """

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}

        # Dummy head and tail nodes
        self.head = Node(0, 0)
        self.tail = Node(0, 0)

        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node: Node) -> None:
        """
        Remove a node from the linked list.
        """
        previous = node.prev
        next_node = node.next

        previous.next = next_node
        next_node.prev = previous

    def _insert_at_front(self, node: Node) -> None:
        """
        Insert node right after head.
        Marks node as most recently used.
        """
        first_node = self.head.next

        self.head.next = node
        node.prev = self.head

        node.next = first_node
        first_node.prev = node

    def get(self, key: int) -> int:
        """
        Return value if key exists.
        Otherwise return -1.

        Also move the node to the front
        because it has been recently used.
        """
        if key not in self.cache:
            return -1

        node = self.cache[key]

        self._remove(node)
        self._insert_at_front(node)

        return node.value

    def put(self, key: int, value: int) -> None:
        """
        Add or update key-value pair.
        Evict least recently used item
        if capacity is exceeded.
        """

        if key in self.cache:
            node = self.cache[key]

            node.value = value

            self._remove(node)
            self._insert_at_front(node)

            return

        if len(self.cache) >= self.capacity:
            lru_node = self.tail.prev

            self._remove(lru_node)
            del self.cache[lru_node.key]

        new_node = Node(key, value)

        self.cache[key] = new_node
        self._insert_at_front(new_node)


# =====================================================
# Problem 2: Event Scheduler
# =====================================================

def can_attend_all(events: List[Tuple[int, int]]) -> bool:
    """
    Returns True if no events overlap.
    Otherwise returns False.

    Adjacent events are allowed:
    (9,10) and (10,11)
    """

    if not events:
        return True

    events = sorted(events, key=lambda x: x[0])

    for i in range(1, len(events)):
        previous_end = events[i - 1][1]
        current_start = events[i][0]

        if current_start < previous_end:
            return False

    return True


def min_rooms_required(events: List[Tuple[int, int]]) -> int:
    """
    Returns minimum number of rooms
    required to schedule all meetings.

    Uses a min-heap to track the earliest
    ending active meeting.
    """

    if not events:
        return 0

    events = sorted(events, key=lambda x: x[0])

    min_heap = []

    heapq.heappush(min_heap, events[0][1])

    for start, end in events[1:]:

        if start >= min_heap[0]:
            heapq.heappop(min_heap)

        heapq.heappush(min_heap, end)

    return len(min_heap)


# =====================================================
# Test Cases
# =====================================================

if __name__ == "__main__":

    print("=" * 50)
    print("PROBLEM 1: LRU CACHE")
    print("=" * 50)

    cache = LRUCache(2)

    cache.put(1, 10)
    cache.put(2, 20)

    print("get(1):", cache.get(1))

    cache.put(3, 30)

    print("get(2):", cache.get(2))
    print("get(3):", cache.get(3))

    print("\n")

    print("=" * 50)
    print("PROBLEM 2: EVENT SCHEDULER")
    print("=" * 50)

    events_1 = [(9, 10), (10, 11), (11, 12)]

    print("Events:", events_1)
    print("Can attend all:", can_attend_all(events_1))
    print("Rooms required:", min_rooms_required(events_1))

    print("\n")

    events_2 = [(9, 10), (9, 12), (10, 11)]

    print("Events:", events_2)
    print("Can attend all:", can_attend_all(events_2))
    print("Rooms required:", min_rooms_required(events_2))