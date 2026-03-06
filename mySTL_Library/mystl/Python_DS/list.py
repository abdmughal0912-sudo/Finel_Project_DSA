print("I am starting a List Function and Methods")

my_list = [1, 2, 3, 4, 5]
print("Original List:", my_list)

names = ["Abdullah", "Ali", "Hassan"]
print("Names List:", names)

mixed_list = [1, "Hello", 3.14, True]
print("Mixed List:", mixed_list)

# List Indexing
print("\nList Indexing")
print(names[0])
print(names[1])
print(names[2])
print(names[-1])
print(names[-2])
print(names[-3])

# List Slicing
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print("\nList Slicing Examples")
print(numbers[0:5])
print(numbers[2:7])
print(numbers[:5])
print(numbers[5:])
print(numbers[:])
print(numbers[::2])  # Every second element
print(numbers[1::2]) # Odd indexed elements
print(numbers[::-1])  # Reverse list

# List Methods
fruits = ["apple", "banana", "cherry"]
print("\nList Methods")

# append
fruits.append("orange")
print("After append:", fruits)

# insert
fruits.insert(1, "mango")
print("After insert at index 1:", fruits)

# extend
fruits.extend(["kiwi", "pineapple"])
print("After extend:", fruits)

# remove
fruits.remove("banana")
print("After remove banana:", fruits)

# pop
popped_item = fruits.pop()
print("After pop:", fruits, "Popped item:", popped_item)

# index
index_of_cherry = fruits.index("cherry")
print("Index of cherry:", index_of_cherry)

# count
fruits.append("apple")
apple_count = fruits.count("apple")
print("Count of apple:", apple_count)

# sort
numbers_to_sort = [4, 2, 7, 1, 9]
numbers_to_sort.sort()
print("Sorted numbers:", numbers_to_sort)

# reverse
numbers_to_sort.reverse()
print("Reversed numbers:", numbers_to_sort)

# clear
temp_list = [1, 2, 3]
temp_list.clear()
print("Cleared list:", temp_list)

# Copy
copy_list = numbers.copy()
print("Copy of numbers:", copy_list)

# Nested Lists
nested = [[1, 2], [3, 4], [5, 6]]
print("\nNested List:", nested)
print("Access 4 from nested list:", nested[1][1])

# List Membership
print(3 in numbers)
print(10 not in numbers)

# List Formatting (similar to f-string)
student_names = ["Abdullah", "Ali"]
marks = [95, 88]

for i in range(len(student_names)):
    print(f"Hi {student_names[i]}, your marks are {marks[i]}")

# List Comprehension
squared_numbers = [x**2 for x in range(1, 6)]
print("Squares using list comprehension:", squared_numbers)

# Using functions with lists
def square_list(lst):
    return [x**2 for x in lst]

print("Squared numbers using function:", square_list([1, 2, 3, 4, 5]))