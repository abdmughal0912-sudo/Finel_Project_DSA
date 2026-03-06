print("I am starting a Tuple Function and Methods\n")

# Creating Tuples
my_tuple = (1, 2, 3, 4, 5)
print("Original Tuple:", my_tuple)

names = ("Abdullah", "Ali", "Hassan")
print("Names Tuple:", names)

mixed_tuple = (1, "Hello", 3.14, True)
print("Mixed Tuple:", mixed_tuple)

# Single element tuple
single = (5,)
print("Single element tuple:", single)

# Tuple Indexing
print("\nTuple Indexing")
print(names[0])
print(names[1])
print(names[2])
print(names[-1])
print(names[-2])
print(names[-3])

# Convert negative indexing to positive
print("\nConverting negative indexing to positive")
for i in range(-len(names), 0):
    print(names[i], "=", names[i+len(names)])

# Tuple Slicing
numbers = (0, 1, 2, 3, 4, 5, 6, 7, 8, 9)
print("\nTuple Slicing Examples")
print(numbers[0:5])
print(numbers[2:7])
print(numbers[:5])
print(numbers[5:])
print(numbers[:])
print(numbers[::2])  # Every second element
print(numbers[1::2]) # Odd indexed elements
print(numbers[::-1])  # Reverse tuple

# Tuple Methods (limited compared to lists)
print("\nTuple Methods")
fruits = ("apple", "banana", "cherry", "apple")
print("Original tuple:", fruits)

# count
apple_count = fruits.count("apple")
print("Count of apple:", apple_count)

# index
index_of_cherry = fruits.index("cherry")
print("Index of cherry:", index_of_cherry)

# Nested Tuples
nested = ((1, 2), (3, 4), (5, 6))
print("\nNested Tuple:", nested)
print("Access 4 from nested tuple:", nested[1][1])

# Tuple Unpacking
a, b, c = (10, 20, 30)
print("\nTuple Unpacking:")
print("a:", a, "b:", b, "c:", c)

# Extended unpacking
x, *y, z = (1, 2, 3, 4, 5)
print("x:", x, "y:", y, "z:", z)

# Tuple Membership
print("\nMembership Test")
print(3 in numbers)
print(10 not in numbers)

# Tuple Immutability
print("\nTuple Immutability")
try:
    numbers[0] = 100
except TypeError as e:
    print("Error:", e)

# Concatenation and Repetition
t1 = (1, 2, 3)
t2 = (4, 5)
print("\nTuple Concatenation:", t1 + t2)
print("Tuple Repetition:", t1 * 3)

# Tuple Formatting (like f-strings)
student = ("Abdullah", 95)
name, marks = student
print(f"Hi {name}, your marks are {marks}")

# Converting between list and tuple
lst = [1, 2, 3]
tpl = tuple(lst)
print("\nList to Tuple:", tpl)
lst2 = list(tpl)
print("Tuple to List:", lst2)

# Tuple Comprehension? (Actually use generator expressions)
gen = (x**2 for x in range(1, 6))
print("\nTuple-like generator:")
print("Generator object:", gen)
print("Converted to tuple:", tuple(gen))