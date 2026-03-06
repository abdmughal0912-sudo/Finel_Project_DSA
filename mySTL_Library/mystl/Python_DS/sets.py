print("I am starting a Set Function and Methods\n")

# Creating Sets
my_set = {1, 2, 3, 4, 5}
print("Original Set:", my_set)

empty_set = set()  # Empty set
print("Empty Set:", empty_set)

mixed_set = {1, "Hello", 3.14, True}
print("Mixed Set:", mixed_set)

# Duplicate elements are removed automatically
dup_set = {1, 2, 2, 3, 3, 3}
print("Set with duplicates removed automatically:", dup_set)

# Sets are unordered (no indexing)
print("\nNote: Sets are unordered. Indexing and slicing do not work.")

# Membership Test
print("\nMembership Test")
print(3 in my_set)    # True
print(10 not in my_set)  # True

# Adding Elements
print("\nAdding Elements")
my_set.add(6)
print("After add(6):", my_set)

my_set.update([7, 8, 9])
print("After update([7,8,9]):", my_set)

# Removing Elements
print("\nRemoving Elements")
my_set.remove(9)  # Raises KeyError if not present
print("After remove(9):", my_set)

my_set.discard(10)  # No error if not present
print("After discard(10) (no error):", my_set)

popped_item = my_set.pop()  # Removes a random element
print("After pop():", my_set, "Popped item:", popped_item)

# Clearing Set
temp_set = {1, 2, 3}
temp_set.clear()
print("After clear():", temp_set)

# Set Operations
set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}

print("\nSet Operations")
print("Set A:", set_a)
print("Set B:", set_b)
print("Union (A | B):", set_a | set_b)
print("Intersection (A & B):", set_a & set_b)
print("Difference (A - B):", set_a - set_b)
print("Symmetric Difference (A ^ B):", set_a ^ set_b)

# Subset and Superset
print("\nSubset and Superset")
print("Is A subset of B?", set_a.issubset(set_b))
print("Is A superset of B?", set_a.issuperset(set_b))

# Frozen Sets (immutable sets)
frozen = frozenset([1, 2, 3])
print("\nFrozen Set (immutable):", frozen)
try:
    frozen.add(4)
except AttributeError as e:
    print("Error trying to add to frozen set:", e)

# Set Formatting with f-strings
students = {"Abdullah", "Ali", "Hassan"}
marks = [95, 88, 92]

print("\nUsing Sets with f-strings (unordered output)")
for student, mark in zip(students, marks):
    print(f"Hi {student}, your marks are {mark}")

# Converting between set and list/tuple
set_from_list = set([1, 2, 3, 3])
print("\nList to Set:", set_from_list)

list_from_set = list(set_from_list)
print("Set to List:", list_from_set)

tuple_from_set = tuple(set_from_list)
print("Set to Tuple:", tuple_from_set)

# Set Comprehension
squared_set = {x**2 for x in range(1, 6)}
print("\nSet Comprehension (squares):", squared_set)