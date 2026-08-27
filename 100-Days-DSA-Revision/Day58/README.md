# Day 58 — Monotonic Stack

## 📌 Topics Covered

Today I learned and practiced the **Monotonic Stack** pattern.

A monotonic stack is a stack in which elements are maintained in either increasing or decreasing order. Elements are popped whenever they violate the required monotonic property.

## 🧠 Core Pattern

### Next vs Previous

* **Next** → Traverse from Right to Left
* **Previous** → Traverse from Left to Right

### Greater vs Smaller

* **Greater** → Pop elements `<= current`
* **Smaller** → Pop elements `>= current`

| Problem                  | Traversal    | Pop Condition         |
| ------------------------ | ------------ | --------------------- |
| Next Greater Element     | Right → Left | `stack[-1] <= arr[i]` |
| Next Smaller Element     | Right → Left | `stack[-1] >= arr[i]` |
| Previous Greater Element | Left → Right | `stack[-1] <= arr[i]` |
| Previous Smaller Element | Left → Right | `stack[-1] >= arr[i]` |

## 🔹 Problems Practiced

### 1. Next Greater Element

For every element, find the nearest greater element to its right.

Approach:

* Traverse from right to left.
* Remove elements from the stack that are smaller than or equal to the current element.
* The remaining top element is the next greater element.
* If the stack is empty, answer is `-1`.

### 2. Next Smaller Element

For every element, find the nearest smaller element to its right.

Approach:

* Traverse from right to left.
* Remove elements greater than or equal to the current element.
* The remaining top element is the next smaller element.
* If the stack is empty, answer is `-1`.

### 3. Previous Greater Element

For every element, find the nearest greater element to its left.

Approach:

* Traverse from left to right.
* Remove elements smaller than or equal to the current element.
* The remaining top element is the previous greater element.
* If the stack is empty, answer is `-1`.

### 4. Previous Smaller Element

For every element, find the nearest smaller element to its left.

Approach:

* Traverse from left to right.
* Remove elements greater than or equal to the current element.
* The remaining top element is the previous smaller element.
* If the stack is empty, answer is `-1`.

## 🔹 Stock Span

Stock Span asks:

> How many consecutive days ending today had stock prices less than or equal to today's price?

The problem can be related to **Previous Greater Element**.

Instead of storing only values, I learned to store:

```python
(index, value)
```

This allows the distance between the current index and the previous greater element's index to be calculated.

Example:

```text
Prices: 100 80 60 70 60 75 85
Span:     1  1  1  2  1  4  6
```

## 🔹 Daily Temperatures

For every day, find how many days must be waited until a warmer temperature appears.

This is essentially a variation of **Next Greater Element**.

The difference is that instead of returning the greater temperature, the answer is the **distance between indices**.

Example:

```text
Temperatures:
[73, 74, 75, 71, 69, 72, 76, 73]

Answer:
[1, 1, 3, 2, 1, 1, 0, 0]
```

For this type of problem, the stack stores:

```python
(index, temperature)
```

## 🧩 Important Python Concept Learned

A stack can store tuples such as:

```python
stack = [(0, 100), (1, 80)]
```

Accessing:

```python
stack[-1]
```

gives the last tuple.

```python
stack[-1][0]
```

gives its index.

```python
stack[-1][1]
```

gives its value.

So:

```text
stack[-1]     → (index, value)
stack[-1][0]  → index
stack[-1][1]  → value
```

## ⏱️ Complexity

For the standard monotonic stack problems practiced today:

* **Time Complexity:** `O(n)`
* **Space Complexity:** `O(n)`

Each element is pushed into the stack once and popped at most once.

## 💡 Key Takeaway

The most important thing I learned today is that these are not separate tricks.

The pattern can be derived using two questions:

1. **Next or Previous?**

   * Next → Right to Left
   * Previous → Left to Right

2. **Greater or Smaller?**

   * Greater → Pop `<=`
   * Smaller → Pop `>=`

Once the pattern is recognized, problems like **Stock Span** and **Daily Temperatures** become variations of the same monotonic stack idea.
