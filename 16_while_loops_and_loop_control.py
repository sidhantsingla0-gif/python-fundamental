# While loop: sum of digits of a number
num = 4521
digit_sum = 0
temp = num

while temp > 0:
    digit_sum += temp % 10
    temp //= 10

print(f"Sum of digits of {num} is {digit_sum}")


# break and continue
print("\nSkipping multiples of 3, stopping at 13:")
for i in range(1, 20):
    if i % 3 == 0:
        continue
    if i == 13:
        break
    print(i, end=" ")
print()


# pass is used as a placeholder when code is not written yet
for x in range(3):
    pass


# for...else: else runs only if the loop did NOT hit break
nums = [4, 8, 15, 16, 23, 42]
target = 10

for n in nums:
    if n == target:
        print(f"Found {target}!")
        break
else:
    print(f"{target} was not found in the list.")


# enumerate() gives both index and value
subjects = ["Python", "DSA", "DBMS"]
for idx, subject in enumerate(subjects, start=1):
    print(f"{idx}. {subject}")


# zip() pairs items from multiple lists together
names = ["Sidhant", "Aman", "Riya"]
scores = [88, 92, 79]
for name, score in zip(names, scores):
    print(f"{name} scored {score}")
