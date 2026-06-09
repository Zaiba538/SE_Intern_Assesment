# Data Structures & Systems Design Assessment

## Problem 1: LRU Cache Implementation

### Approach

To achieve O(1) time complexity for both `get()` and `put()` operations, I used a combination of a Hash Map (Dictionary) and a Doubly Linked List.

The Hash Map provides direct access to cache entries using their keys in constant time. The Doubly Linked List maintains the order of usage, where the most recently used item is kept near the front and the least recently used item is kept near the end.

Whenever a key is accessed through `get()` or updated through `put()`, its corresponding node is moved to the front of the linked list. When the cache reaches its capacity and a new item must be inserted, the node at the end of the linked list is removed because it represents the least recently used item.

Using only a Hash Map would not efficiently maintain usage order, while using only a linked list would require searching through the list, resulting in O(n) time. Combining both data structures allows all required operations to run in O(1) time.

### Sample Output

```text
==================================================
PROBLEM 1: LRU CACHE
==================================================
get(1): 10
get(2): -1
get(3): 30
```

---

## Problem 2: Event Scheduler

### Approach

#### can_attend_all(events)

To determine whether a person can attend all events, I first sort the events by their start times. After sorting, I compare each event with the previous event. If the current event starts before the previous event ends, an overlap exists and the function returns False. Otherwise, the person can attend all events.

Adjacent events such as (9,10) and (10,11) are not considered overlapping because the first event ends exactly when the second event begins.

#### min_rooms_required(events)

To calculate the minimum number of meeting rooms required, I use a Min Heap.

First, I sort all events by their start times. The heap stores the ending times of meetings currently occupying rooms. For each new event:

1. If the earliest ending meeting has already finished, its room can be reused.
2. Otherwise, a new room is required.
3. The ending time of the current meeting is added to the heap.

The heap efficiently tracks active meetings and allows quick access to the earliest finishing meeting. The maximum number of simultaneous meetings determines the minimum number of rooms required.

### Sample Output

```text
==================================================
PROBLEM 2: EVENT SCHEDULER
==================================================
Events: [(9, 10), (10, 11), (11, 12)]
Can attend all: True
Rooms required: 1

Events: [(9, 10), (9, 12), (10, 11)]
Can attend all: False
Rooms required: 2
```

---

# Time & Space Complexity Analysis

## LRU Cache

### get(key)

* Time Complexity: O(1)
* Space Complexity: O(1)

The Hash Map provides direct access to the node, and the Doubly Linked List allows moving the node to the front in constant time.

### put(key, value)

* Time Complexity: O(1)
* Space Complexity: O(1)

Insertion, updating, deletion, and movement of nodes all occur in constant time due to the combination of the Hash Map and Doubly Linked List.

### Overall Cache Storage

* Space Complexity: O(capacity)

The cache stores at most the configured number of items.

---

## Event Scheduler

### can_attend_all(events)

* Sorting: O(n log n)
* Overlap Check: O(n)
* Total Time Complexity: O(n log n)
* Space Complexity: O(1) excluding sorting overhead

### min_rooms_required(events)

* Sorting: O(n log n)
* Heap Operations: O(n log n)
* Total Time Complexity: O(n log n)
* Space Complexity: O(n)

The heap may contain all active meetings in the worst case.

---

# Trade-offs

A combination of a Hash Map and a Doubly Linked List is commonly used for an LRU Cache because each data structure compensates for the limitations of the other.

The Hash Map provides O(1) key lookup but cannot efficiently maintain usage order. The Doubly Linked List maintains usage order and supports O(1) insertion and deletion when a node reference is available. Together, they provide O(1) access, updates, and eviction operations.

The main trade-off is additional memory usage because both data structures must be maintained simultaneously. However, this overhead is justified by the significant performance benefits.

---

# Future Proofing

To assign specific room names such as "Room A", "Room B", or "Room C", I would store both the room identifier and the meeting end time in the heap.

Instead of storing:

```python
(end_time)
```

I would store:

```python
(end_time, room_id)
```

When a meeting ends, its room becomes available and can be reused for future meetings. This modification would allow the scheduler to return both the minimum number of rooms required and the exact room assignment for every event while maintaining O(n log n) time complexity.

Example:

```text
Meeting 1 -> Room A
Meeting 2 -> Room B
Meeting 3 -> Room A
Meeting 4 -> Room C
```

---

# Concurrency

If multiple threads access the LRU Cache simultaneously, race conditions may occur when modifying the Hash Map or Doubly Linked List.

To make the cache thread-safe, I would use synchronization mechanisms such as a mutex lock.

All cache operations that modify shared data structures would be executed within a critical section protected by the lock. This ensures that only one thread can perform updates at a time, preventing inconsistent states and data corruption.

In Python, this can be implemented using `threading.Lock` or `threading.RLock`.

Although locking introduces some overhead, it guarantees correctness and consistency when the cache is accessed concurrently by multiple threads.
