print("I am starting a Dictionary Function and Methods\n")

# Creating Dictionaries
student = {"name": "Abdullah", "age": 21, "grade": "A"}
print("Original Dictionary:", student)

empty_dict = {}
print("Empty Dictionary:", empty_dict)

# Accessing Values
print("\nAccessing Values")
print("Name:", student["name"])
print("Age:", student.get("age"))

# Adding and Updating Items
print("\nAdding/Updating Items")
student["city"] = "Gujranwala"  # Adding
print("After adding city:", student)
student["age"] = 22  # Updating
print("After updating age:", student)

# Removing Items
print("\nRemoving Items")
removed_value = student.pop("grade")  # Removes key and returns value
print("After pop('grade'):", student, "Removed value:", removed_value)
student.popitem()  # Removes the last inserted item
print("After popitem():", student)
# del student["name"]  # Remove a specific key
# student.clear()  # Remove all items

# Dictionary Keys, Values, and Items
print("\nKeys, Values, and Items")
student = {"name": "Abdullah", "age": 21, "grade": "A"}
print("Keys:", student.keys())
print("Values:", student.values())
print("Items:", student.items())

# Membership Test
print("\nMembership Test")
print("Is 'name' in student?", "name" in student)
print("Is 'city' not in student?", "city" not in student)

# Iterating through Dictionary
print("\nIterating Through Dictionary")
for key in student:
    print(f"Key: {key}, Value: {student[key]}")

print("\nUsing items()")
for key, value in student.items():
    print(f"{key} -> {value}")

# Nested Dictionaries
nested_dict = {
    "student1": {"name": "Abdullah", "age": 21},
    "student2": {"name": "Ali", "age": 22}
}
print("\nNested Dictionary:", nested_dict)
print("Access nested value:", nested_dict["student1"]["name"])

# Copying Dictionaries
copy_dict = student.copy()
print("\nCopy of Dictionary:", copy_dict)

# Merging Dictionaries
dict1 = {"a": 1, "b": 2}
dict2 = {"b": 3, "c": 4}
dict1.update(dict2)
print("After merging dict2 into dict1:", dict1)

# Dictionary Comprehension
squared_dict = {x: x**2 for x in range(1, 6)}
print("\nDictionary Comprehension (squares):", squared_dict)

# Dictionary Formatting with f-strings
student = {"name": "Abdullah", "age": 21, "grade": "A"}
print(f"\nHi {student['name']}, you are {student['age']} years old and your grade is {student['grade']}.")

# Converting between dictionary, list, and tuple
dict_keys = list(student.keys())
dict_values = list(student.values())
dict_items = list(student.items())
print("\nKeys as List:", dict_keys)
print("Values as List:", dict_values)
print("Items as List of Tuples:", dict_items)

# Using get() with default
print("\nUsing get() with default:")
print(student.get("city", "City not found"))

# Clearing Dictionary
student.clear()
print("\nAfter clear():", student)