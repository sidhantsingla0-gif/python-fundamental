# **kwargs collects extra keyword arguments into a dictionary
def print_profile(name: str, **details) -> None:
    """Print a student's name along with optional profile fields."""
    print(f"Student: {name}")
    for key, value in details.items():
        print(f"  {key}: {value}")


print_profile("Sidhant", branch="CSE", semester=4, city="Chandigarh")


# Combining positional, *args, and **kwargs
def order_summary(customer: str, *items: str, **charges: float) -> float:
    """Calculate total order amount from extra charges."""
    print(f"\nOrder for {customer}: {', '.join(items)}")
    total = sum(charges.values())
    return total


bill = order_summary("Sidhant", "Notebook", "Pen", subtotal=120.0, tax=18.0)
print("Total bill:", bill)


# Variable scope (LEGB: Local -> Enclosing -> Global -> Built-in)
college = "ABC University"  # global


def outer():
    message = "Learning Python"  # enclosing

    def inner():
        nonlocal message
        message = "Mastering Python"  # modifies enclosing variable
        local_note = "Inside inner()"
        print(local_note, "|", message, "|", college)

    inner()
    print("After inner():", message)


outer()


# Type hints make functions easier to read (checked by editors, not enforced at runtime)
def average(marks: list[int]) -> float:
    if not marks:
        return 0.0
    return sum(marks) / len(marks)


print("Average marks:", average([85, 90, 78, 92]))
