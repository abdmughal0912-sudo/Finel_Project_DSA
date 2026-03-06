# mystl Project Architecture

## Overview

`mystl` is a custom Python data structures library inspired by C++ STL.
The project is modular and divided into logical phases:

- Core (Base abstractions)
- Linear Data Structures
- Hashing Structures
- Trees
- Heap
- Cache
- Utilities
- Tests & Benchmarks

---

## High-Level Architecture

mystl/
│
├── core/
├── linear/
├── hashing/
├── trees/
├── heap/
├── cache/
├── utils/

Each module is independent but follows shared interfaces defined in `core`.

---

## Core Layer

### base_collection.py
Defines abstract base class for collections.

### iterator.py
Defines a generic iterator structure.

### exceptions.py
Defines custom exceptions:
- MystlException
- EmptyCollectionError
- IndexOutOfBoundsError

All other modules rely on this layer.

---

## Linear Data Structures

- ArrayList (Dynamic Array)
- LinkedList (Singly Linked List)
- DoublyLinkedList
- Stack (LIFO)
- Queue (FIFO)
- Deque (Double-ended queue)

These are fundamental structures.

---

## Hashing

- HashMap (Separate Chaining)
- HashSet (Built on HashMap)
- HashNode (Linked list node)
- hash_functions (Utility)

Collision handling: Separate Chaining

---

## Trees

- TreeNode
- BST (Binary Search Tree)
- AVLTree (Self-balancing)
- TreeIterator (In-order traversal)

AVL maintains balance using rotations:
- LL
- RR
- LR
- RL

---

## Heap

- Min Heap
- Priority Queue (based on Heap)

Array-based binary heap.

---

## Cache

- LRUCache
- Doubly linked list + HashMap

Time Complexity:
O(1) for get and put

---

## Utilities

- hash_functions
- ComplexityReport

Used in hashing and benchmarking.

---

## Testing Strategy

- Unit tests for each module
- pytest-based
- Benchmarks measure performance