# Day 59 — Queue Basics

## 📌 Overview

Today I learned the fundamentals of the Queue data structure and implemented it in Python using both a regular list and collections.deque.

A Queue follows the FIFO (First In, First Out) principle, meaning the element inserted first is removed first.

## 🧠 Concepts Covered

- Queue and FIFO principle
- Enqueue operation
- Dequeue operation
- Peek / Front operation
- Checking whether a queue is empty
- Displaying queue elements
- Queue implementation using Python list
- Queue implementation using collections.deque
- Removing multiple elements from a queue
- Removing the first k elements
- Reversing a queue
- Time complexity of Queue operations
- Why deque is preferred over list for front removal

## ⚙️ Queue Operations

| Operation | List | Deque |
|-----------|------|-------|
| Enqueue | append() | append() |
| Dequeue | pop(0) | popleft() |
| Peek | queue[0] | queue[0] |
| Check Empty | if not queue | if not queue |

## ⏱️ Time Complexity

### Using List

Enqueue → O(1) amortized  
Dequeue → O(n)  
Peek → O(1)

list.pop(0) takes O(n) because the remaining elements have to be shifted after removing the first element.

### Using Deque

Enqueue → O(1)  
Dequeue → O(1)  
Peek → O(1)

deque.popleft() is O(1) because removing the front element does not require shifting all the remaining elements.

## 🐍 Why Use Deque?

Python's collections.deque is designed for efficient insertion and removal from both ends.

Example:

from collections import deque

queue = deque()

queue.append(10)
queue.append(20)
queue.append(30)

queue.popleft()

For Queue implementation, deque is preferred over a list when efficient front removal is required.

## 💻 Practice Programs

- queue_using_list.py — Queue implementation using a list
- queue_using_deque.py — Queue implementation using collections.deque
- queue_simulation.py — Simulating basic Queue operations
- count_elements.py — Counting elements in a Queue
- display_front_to_rear.py — Displaying Queue elements
- remove_all_elements.py — Removing all elements using dequeue operations
- remove_first_k_elements.py — Removing the first k elements
- reverse_a_queue.py — Reversing a Queue

## 🔑 Key Takeaways

1. Queue follows the FIFO principle.
2. Enqueue adds an element at the rear.
3. Dequeue removes an element from the front.
4. Peek returns the front element without removing it.
5. list.pop(0) takes O(n) time.
6. deque.popleft() takes O(1) time.
7. collections.deque is generally preferred for implementing a Queue in Python.
8. Understanding the reason behind time complexity is more important than memorizing it.

## 📈 Progress

DSA Revision — Day 59/100 ✅

Topic: Queue Basics

Status: Completed