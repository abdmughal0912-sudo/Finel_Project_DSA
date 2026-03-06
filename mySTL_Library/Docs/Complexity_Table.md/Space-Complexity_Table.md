# Space Complexity of Common Data Structures in Python

This document summarizes the **space complexity** of commonly used data structures in Python.

| Data Structure          | Average Space Complexity | Notes |
|-------------------------|------------------------|-------|
| **Array / List**        | O(n)                  | n = number of elements |
| **Linked List**         | O(n)                  | Each node stores data + pointer(s) |
| **Doubly Linked List**  | O(n)                  | Each node has two pointers (prev, next) |
| **Stack**               | O(n)                  | Implemented using list or linked list |
| **Queue**               | O(n)                  | Implemented using list, deque, or linked list |
| **Deque**               | O(n)                  | Double-ended queue (collections.deque) |
| **Hash Table / Dictionary** | O(n)              | n = number of key-value pairs; may have extra space due to hashing overhead |
| **Set**                 | O(n)                  | Implemented using hash table internally |
| **Binary Search Tree (BST)** | O(n)             | Each node stores data + 2 pointers |
| **AVL Tree / Red-Black Tree** | O(n)            | Balanced BST with additional pointer/storage for balancing |
| **Heap (Min/Max Heap)** | O(n)                  | Array-based heap |
| **Graph (Adjacency List)** | O(V + E)            | V = vertices, E = edges |
| **Graph (Adjacency Matrix)** | O(V^2)            | V = vertices |
| **Trie (Prefix Tree)**  | O(ALPHABET_SIZE * n) | n = number of strings, ALPHABET_SIZE = number of possible characters |
| **Segment Tree**        | O(4 * n)              | n = number of elements in base array |
| **Fenwick Tree / BIT**  | O(n)                  | Binary Indexed Tree for range queries |
| **Dynamic Programming Table** | O(n) to O(n^2)  | Depends on problem dimensions |
| **Disjoint Set / Union-Find** | O(n)             | n = number of elements |
| **Priority Queue (Heap)** | O(n)                | Array-based heap storage |
| **Circular Queue**      | O(n)                  | Fixed-size array or list |

> **Notes:**  
> - Most of these space complexities are for the **data storage itself**, excluding language-specific overhead.  
> - Python objects may consume more memory due to internal bookkeeping and references.  
> - Trees and linked structures include the space for pointers.  
