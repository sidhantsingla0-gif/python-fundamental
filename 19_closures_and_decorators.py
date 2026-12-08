import time
from functools import wraps


# Closure: inner function remembers variables from outer scope
def make_multiplier(factor: int):
    def multiply(number: int) -> int:
        return number * factor

    return multiply


double = make_multiplier(2)
triple = make_multiplier(3)
print("Double of 7:", double(7))
print("Triple of 7:", triple(7))


# Decorator: wraps a function to add extra behavior
def log_and_time(func):
    @wraps(func)  # keeps original function's __name__ and __doc__
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        print(f"Running {func.__name__}...")
        result = func(*args, **kwargs)
        elapsed = (time.perf_counter() - start) * 1000
        print(f"Finished {func.__name__} in {elapsed:.3f} ms")
        return result

    return wrapper


@log_and_time
def sum_upto(n: int) -> int:
    """Return sum of numbers from 1 to n."""
    return sum(range(1, n + 1))


ans = sum_upto(100000)
print("Result:", ans)
print("Function name preserved:", sum_upto.__name__)
