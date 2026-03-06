---

# Time and Space Complexity Table

This table summarizes the **time and space complexities** of common data structures and operations, including linear structures, hashing, trees, heaps, and caches.

---

## 1. Linear Data Structures

| Data Structure               | Operation             | Time Complexity | Space Complexity | Notes                               |
| ---------------------------- | --------------------- | --------------- | ---------------- | ----------------------------------- |
| ArrayList / Dynamic Array    | Access                | O(1)            | O(n)             | Direct indexing                     |
| ArrayList / Dynamic Array    | Insert End            | O(1)*           | O(n)             | *Amortized, resizing may take O(n)* |
| ArrayList / Dynamic Array    | Insert Middle / Start | O(n)            | O(n)             | Shifting required                   |
| ArrayList / Dynamic Array    | Delete                | O(n)            | O(n)             | Shifting required                   |
| LinkedList (Singly / Doubly) | Access                | O(n)            | O(n)             | Sequential traversal                |
| LinkedList                   | Insert / Delete       | O(1)            | O(n)             | If position known                   |
| Stack (Array / LinkedList)   | Push / Pop            | O(1)            | O(n)             | LIFO operations                     |
| Queue (Array / LinkedList)   | Enqueue / Dequeue     | O(1)            | O(n)             | FIFO operations                     |
| Deque                        | Add / Remove at Ends  | O(1)            | O(n)             | Double-ended operations             |

---

## 2. Hashing

| Structure                    | Operation               | Average Case | Worst Case | Space Complexity |
| ---------------------------- | ----------------------- | ------------ | ---------- | ---------------- |
| HashMap / Dictionary         | Get / Put               | O(1)         | O(n)       | O(n)             |
| HashSet                      | Add / Contains / Remove | O(1)         | O(n)       | O(n)             |
| HashMap with chaining        | Search                  | O(1)         | O(n)       | O(n)             |
| HashMap with open addressing | Search                  | O(1)         | O(n)       | O(n)             |

*Worst-case occurs due to collisions (all elements in one bucket).

---

## 3. Trees

| Structure                | Operation                | Average Case | Worst Case | Space Complexity     | Notes                                     |
| ------------------------ | ------------------------ | ------------ | ---------- | -------------------- | ----------------------------------------- |
| Binary Search Tree (BST) | Search                   | O(log n)     | O(n)       | O(n)                 | Unbalanced BST may degrade to linked list |
| BST                      | Insert / Delete          | O(log n)     | O(n)       | O(n)                 | Depends on balance                        |
| AVL Tree                 | Search / Insert / Delete | O(log n)     | O(log n)   | O(n)                 | Self-balancing BST                        |
| Red-Black Tree           | Search / Insert / Delete | O(log n)     | O(log n)   | O(n)                 | Guarantees height ≤ 2 * log(n+1)          |
| Segment Tree             | Query / Update           | O(log n)     | O(log n)   | O(n)                 | Used for range queries                    |
| Fenwick Tree / BIT       | Update / Query           | O(log n)     | O(log n)   | O(n)                 | Efficient prefix sums                     |
| Trie                     | Insert / Search          | O(L)         | O(L)       | O(ALPHABET_SIZE * L) | L = length of string                      |

---

## 4. Heap

| Operation                  | Min/Max Heap | Space Complexity | Notes                       |
| -------------------------- | ------------ | ---------------- | --------------------------- |
| Insert                     | O(log n)     | O(n)             | Maintains heap property     |
| Remove / Extract Max / Min | O(log n)     | O(n)             | Remove root element         |
| Peek / Top                 | O(1)         | O(n)             | Access root                 |
| Build Heap                 | O(n)         | O(n)             | Bottom-up heap construction |

---

## 5. Graphs

| Representation   | Operation   | Time Complexity | Space Complexity | Notes        |
| ---------------- | ----------- | --------------- | ---------------- | ------------ |
| Adjacency Matrix | Add Edge    | O(1)            | O(V²)            | V = vertices |
| Adjacency Matrix | Remove Edge | O(1)            | O(V²)            |              |
| Adjacency Matrix | Check Edge  | O(1)            | O(V²)            |              |
| Adjacency List   | Add Edge    | O(1)            | O(V+E)           | E = edges    |
| Adjacency List   | Remove Edge | O(E)            | O(V+E)           |              |
| Adjacency List   | Check Edge  | O(V)            | O(V+E)           |              |

**Graph Traversal**

| Algorithm | Time Complexity | Space Complexity | Notes                 |
| --------- | --------------- | ---------------- | --------------------- |
| BFS       | O(V+E)          | O(V)             | Level-order traversal |
| DFS       | O(V+E)          | O(V)             | Depth-first traversal |

---

Cache: 

HashMap:
1 → Node(1)
2 → Node(2)
3 → Node(3)

Doubly Linked List:
HEAD ⇄ 1 ⇄ 2 ⇄ 3 ⇄ TAIL
MRU                     LRU


## 6. LRU Cache

| Operation | Time Complexity | Space Complexity | Notes                                      |
| --------- | --------------- | ---------------- | ------------------------------------------ |
| Get       | O(1)            | O(n)             | Typically uses HashMap + Doubly LinkedList |
| Put       | O(1)            | O(n)             | Update or insert and possibly evict LRU    |

---

## 7. Summary of Notations

* **O(1)** – Constant time
* **O(log n)** – Logarithmic time
* **O(n)** – Linear time
* **O(n log n)** – Linearithmic time
* **O(n²)** – Quadratic time
* **Amortized** – Average time over multiple operations
* **V** – Number of vertices in graph
* **E** – Number of edges in graph

---

