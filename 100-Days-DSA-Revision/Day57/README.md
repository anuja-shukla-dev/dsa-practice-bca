# Day 57 — Stack Applications: Matching Parentheses

## 📌 Topic

**Stack Application — Matching Parentheses**

## 🧠 What I Learned

* Used a **stack** to check whether brackets are balanced.
* Opening brackets `(`, `{`, `[` are pushed into the stack.
* When a closing bracket appears, it is matched with the most recent opening bracket.
* The stack follows **LIFO (Last In, First Out)**.
* If all brackets are matched correctly and the stack becomes empty, the parentheses are balanced.

## 🔑 Key Logic

1. Traverse the expression.
2. Push every opening bracket into the stack.
3. For every closing bracket:

   * Check whether the stack is empty.
   * Check whether the top opening bracket matches it.
   * If not, the parentheses are invalid.
4. At the end, the stack must be empty.

## 💻 File

`matching-paranthesis.py`

## ⏱️ Complexity

* **Time:** O(n)
* **Space:** O(n)

## 🎯 DSA Concept

**Stack → LIFO → Matching / Nested Structures**

## 🚀 Progress

**DSA 100-Day Revision — Day 57/100**

> Practiced applying stack concepts to a real problem instead of only implementing basic stack operations.
