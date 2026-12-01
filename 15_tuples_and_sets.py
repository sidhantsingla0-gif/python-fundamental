# Tuples: ordered and immutable (cannot be changed after creation)
point = (10, 20)
print("Point:", point)
print("X:", point[0], "Y:", point[1])

# Single element tuple needs a trailing comma
single = (5,)
not_a_tuple = (5)
print("Type of single:", type(single))
print("Type of not_a_tuple:", type(not_a_tuple))

# Tuple unpacking and swapping values
student = ("Sidhant", 20, "B.Tech CSE")
name, age, course = student
print(f"Name: {name}, Age: {age}, Course: {course}")

a, b = 10, 25
a, b = b, a
print("After swap -> a:", a, "b:", b)

# Tuple methods
marks = (85, 90, 85, 78, 92)
print("Count of 85:", marks.count(85))
print("Index of 90:", marks.index(90))


# Sets: unordered collection of unique elements
empty_set = set()  # {} creates an empty dictionary, not a set
nums = {1, 2, 3, 2, 4, 3, 5}
print("Unique nums:", nums)

nums.add(6)
nums.discard(2)  # discard won't raise an error if item is missing
print("After add & discard:", nums)

# Set operations
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}

print("Union:", set1 | set2)
print("Intersection:", set1 & set2)
print("Difference (set1 - set2):", set1 - set2)
print("Symmetric difference:", set1 ^ set2)

# Practical example: common subjects between two students
sidhant_subjects = {"Python", "DSA", "DBMS", "OS"}
friend_subjects = {"Java", "DSA", "CN", "DBMS"}

common = sidhant_subjects & friend_subjects
only_sidhant = sidhant_subjects - friend_subjects
print("Common subjects:", common)
print("Only Sidhant has:", only_sidhant)
