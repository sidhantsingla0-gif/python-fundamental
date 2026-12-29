# Basic dictionary creation, access, and update
student1 = {"name": "Sidhant", "grade": "A", "marks": 85}
print("Name:", student1["name"])
print("Grade:", student1.get("grade", "Not available"))
print("City:", student1.get("city", "Not available"))

student1["marks"] = 90
print("Updated marks:", student1["marks"])

print("\nStudent details:")
for key, value in student1.items():
    print(f"  {key}: {value}")


# Word frequency counter using dict.get()
text = "Python is fun and learning Python is powerful"
words = text.lower().split()

word_count = {}
for word in words:
    word_count[word] = word_count.get(word, 0) + 1

print("\nWord count:", word_count)


# Removing duplicates while preserving original order
items = [1, 2, 2, 4, 5]
unique_items = list(dict.fromkeys(items))
print("Unique items:", unique_items)
