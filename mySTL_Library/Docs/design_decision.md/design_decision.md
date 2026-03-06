# Design Decisions – mystl

## 1. Why Modular Structure?

Each data structure is separated into its own folder.
This improves:
- Readability
- Maintainability
- Scalability
- Clean packaging

---

## 2. Why Separate Chaining in HashMap?

Chosen because:
- Easy to implement
- Good performance
- Handles collisions safely
- No clustering issues

---

## 3. Why AVL instead of only BST?

BST can degrade to O(n).
AVL guarantees:
O(log n) insert
O(log n) search
O(log n) delete

This ensures worst-case performance.

---

## 4. Why Array-based Heap?

Array representation:
- Space efficient
- Fast parent/child calculation
- Industry standard

Parent index = (i-1)//2
Left child = 2i+1
Right child = 2i+2

---

## 5. Why LRU using HashMap + Doubly Linked List?

This combination allows:

- O(1) lookup (HashMap)
- O(1) deletion (DLL)
- O(1) insertion (DLL)

Industry-level LRU implementation.

---

## 6. Custom Exceptions

Instead of generic errors:
- Better debugging
- Cleaner API
- Professional design

---

## 7. Iterator Pattern

TreeIterator implements:
- In-order traversal
- Stack-based approach

Allows Pythonic iteration:
for x in TreeIterator(tree.root)

---

## 8. Testing Approach

- Functional tests
- Edge cases
- Performance benchmarks