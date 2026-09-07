# Day 60 — Circular Queue

## 📌 Topic
Circular Queue

## 🧠 What I Learned

Today I learned about **Circular Queue**, a FIFO (First In, First Out) data structure in which the last position of the queue is logically connected to the first position.

A Circular Queue solves the problem of **wasted space / partial overflow** in a linear queue by allowing the rear pointer to wrap around and reuse empty positions.

### Key Concepts

- Circular Queue follows the **FIFO** principle.
- `front` points to the first logical element of the queue.
- `rear` points to the last inserted element.
- Initially, both `front` and `rear` are set to `-1`.
- Circular movement is achieved using the modulo operator `%`.
- The next position is calculated using:
  - `(rear + 1) % n`
  - `(front + 1) % n`
- Queue overflow occurs when the queue is full.
- Queue underflow occurs when attempting to dequeue from an empty queue.
- The queue is empty when `front == -1`.
- The queue is full when:
  - `(rear + 1) % n == front`

## ⚙️ Operations Implemented

- `enqueue()` — Insert an element into the queue
- `dequeue()` — Remove an element from the queue
- `peek()` — View the front element
- `is_empty()` — Check whether the queue is empty
- `is_full()` — Check whether the queue is full
- `display()` — Display elements in their logical circular order

## 💻 Implementation

Implemented Circular Queue in Python using:

- Class-based approach
- Fixed-size Python list
- `front` and `rear` pointers
- Modulo `%` for circular movement
- Menu-driven program using `match-case`

The queue size is provided by the user, and the queue manages its own data and operations through the `CircularQueue` class.

## ⏱️ Time Complexity

| Operation | Time Complexity |
|-----------|-----------------|
| Enqueue | O(1) |
| Dequeue | O(1) |
| Peek | O(1) |
| Is Empty | O(1) |
| Is Full | O(1) |
| Display | O(n) |

## 🎯 Key Takeaway

The most important concept from today's learning is **wrap-around using the modulo operator**.

For a queue of size `n`:

`(index + 1) % n`

This allows the pointer to move from the last index back to the first index and reuse available space.

## 📈 DSA Progress

**Day 60 / 100**

Circular Queue ✅