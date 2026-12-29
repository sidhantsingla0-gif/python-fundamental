# Default argument
def add(a, b=0):
    return a + b


print("add(5, 3):", add(5, 3))
print("add(5):", add(5))


# Variable number of positional arguments (*args)
def total(*numbers):
    result = 0
    for num in numbers:
        result += num
    return result


print("total(2, 3, 4):", total(2, 3, 4))


def largest(a, b):
    if a > b:
        return a
    return b


print("largest(10, 20):", largest(10, 20))


def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True


print("is_prime(4):", is_prime(4))
print("is_prime(17):", is_prime(17))


# Lambda, map(), and filter()
multiply = lambda x, y: x * y
print("multiply(5, 3):", multiply(5, 3))

celsius = [0, 10, 20, 30, 40, 100]
fahrenheit = list(map(lambda c: (c * 9 / 5) + 32, celsius))
print("Fahrenheit:", fahrenheit)

words = ["apple", "banana", "cherry", "date"]
long_words = list(filter(lambda word: len(word) > 5, words))
print("Words longer than 5 chars:", long_words)
