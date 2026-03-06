---

"Hello All You know from AI"
# 📦 mystl_project

A Custom Python STL-Inspired Data Structures Library

---

## 📖 Overview

`mystl_project` is a **Data Structures and Algorithms (DSA) Lab project** that implements commonly used data structures from scratch in Python, inspired by the C++ Standard Template Library (STL).

This project demonstrates:

* Core linear data structures
* Hash-based collections
* Tree-based structures (BST & AVL)
* Heap (Priority Queue)
* LRU Cache
* Iterators
* Performance benchmarking

The goal is to understand **internal implementation details**, **time complexities**, and **real-world usage** of these data structures.

---

## 🚀 Features

### 🔹 Linear Structures

* `ArrayList`
* `LinkedList`
* `Stack`
* `Queue`
* `Deque`

### 🔹 Hashing

* `HashMap`
* `HashSet`

### 🔹 Trees

* `BST` (Binary Search Tree)
* `AVLTree` (Self-balancing BST)
* `TreeIterator`

### 🔹 Heap

* `Heap` (Min-Heap implementation)

### 🔹 Cache

* `LRUCache`

### 🔹 Utilities

* Benchmark suite
* Interactive CLI (`main.py`)
* Example demos

---

## 📂 Project Structure

```
mystl_project/
│
├── mystl/
│   ├── linear.py
│   ├── hashing.py
│   ├── trees.py
│   ├── heap.py
│   ├── cache.py
│   └── __init__.py
│
├── examples/
│   ├── demo_linear.py
│   ├── demo_hashing.py
│   ├── demo_trees.py
│   └── demo_cache.py
│
├── docs/
│   └── (documentation files)
│
├── main.py
└── README.md
```

---

## ⚙️ Installation

No external dependencies required.

Clone or download the project:

```bash
git clone <your-repo-url>
cd mystl_project
```

Make sure you're using **Python 3.8+**.

---

## ▶️ Running the Project

Run the interactive CLI:

```bash
python main.py
```

You will see:

```
1. Run Linear Structures Demo
2. Run Hashing Demo
3. Run Trees Demo
4. Run Heap Demo
5. Run Cache Demo
6. Run All Benchmarks
7. Run Everything
0. Exit
```

---

## 🧪 Example Usage

### ArrayList

```python
from mystl.linear import ArrayList

arr = ArrayList()
arr.add(10)
arr.add(20)
print(list(arr))
```

### HashMap

```python
from mystl.hashing import HashMap

hm = HashMap()
hm.put("key", 100)
print(hm.get("key"))
```

### AVL Tree

```python
from mystl.trees import AVLTree

avl = AVLTree()
avl.insert(10)
avl.insert(20)
avl.insert(30)
print(avl.inorder())
```

---

## ⏱ Time Complexity Overview

| Data Structure | Insert    | Search      | Delete    |
| -------------- | --------- | ----------- | --------- |
| ArrayList      | O(1)*     | O(n)        | O(n)      |
| LinkedList     | O(1)      | O(n)        | O(n)      |
| Stack          | O(1)      | O(n)        | O(1)      |
| Queue          | O(1)      | O(n)        | O(1)      |
| HashMap        | O(1)**    | O(1)**      | O(1)**    |
| BST            | O(log n)* | O(log n)*   | O(log n)* |
| AVL Tree       | O(log n)  | O(log n)    | O(log n)  |
| Heap           | O(log n)  | O(1) (peek) | O(log n)  |
| LRU Cache      | O(1)      | O(1)        | O(1)      |

* Amortized
** Average case

---

## 📊 Benchmarks

Run:

```bash
python main.py
```

## 🎯 Learning Objectives

This project demonstrates:

* Memory management concepts
* Collision handling in hash tables
* Tree rotations in AVL Trees
* Heap property maintenance
* Doubly linked list + hashmap hybrid design (LRU)
* Iterators and traversal techniques
* Amortized time complexity
* CLI-based modular application design

---

## 🛠 Technologies Used

* Python 3
* No external libraries
* Pure object-oriented design

---

## 📚 Academic Use

This project is suitable for:

* DSA Lab submission
* Viva demonstration
* Understanding STL internals
* Portfolio project
* Interview preparation

---

## 🔮 Possible Improvements

* Add unit tests (pytest)
* Add visualization for trees
* Add graph data structure
* Add priority queue wrapper
* Add performance comparison with Python built-ins
* Package as pip module
* Add documentation site (Sphinx)

---

## 👨‍💻 Author

**Abdullah**
**abdmughal0912@gmail.com**
DSA Lab Project
Year: 2026

---

## 📜 License

This project is for academic and educational purposes.

---
