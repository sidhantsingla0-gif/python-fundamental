import sys

# Manual iteration with iter() and next()
languages = ["Python", "C++", "Java"]
it = iter(languages)

print(next(it))
print(next(it))
print(next(it))


# Generator function uses 'yield' to produce values one at a time
def fibonacci(limit: int):
    a, b = 0, 1
    for _ in range(limit):
        yield a
        a, b = b, a + b


print("First 8 Fibonacci numbers:", list(fibonacci(8)))


# Generator expression vs list comprehension (memory usage)
nums_list = [x * x for x in range(10000)]
nums_gen = (x * x for x in range(10000))

print("List size (bytes):", sys.getsizeof(nums_list))
print("Generator size (bytes):", sys.getsizeof(nums_gen))

# Generators work directly with sum(), max(), min(), etc.
total_squares = sum(x * x for x in range(1, 6))
print("Sum of squares (1 to 5):", total_squares)
