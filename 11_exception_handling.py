# Handling ValueError and ZeroDivisionError
def divide_100_by(raw_value):
    try:
        number = int(raw_value)
        result = 100 / number
    except ValueError:
        print(f"'{raw_value}' -> Enter a valid integer.")
    except ZeroDivisionError:
        print(f"'{raw_value}' -> Number cannot be zero.")
    else:
        print(f"100 / {number} = {result}")
    finally:
        print("Finished division check.\n")


divide_100_by("25")
divide_100_by("0")
divide_100_by("abc")


# Catching general exceptions alongside specific ones
def divide_numbers(raw_a, raw_b):
    try:
        num1 = int(raw_a)
        num2 = int(raw_b)
        result = num1 / num2
    except ValueError:
        print("Enter valid integers.")
    except ZeroDivisionError:
        print("The second number cannot be zero.")
    except Exception as e:
        print(f"An error occurred: {e}")
    else:
        print(f"{num1} / {num2} = {result}")


divide_numbers("20", "4")
divide_numbers("20", "0")


# Raising custom ValueError
def check_age(raw_age):
    try:
        age = int(raw_age)
        if age < 0:
            raise ValueError("Age cannot be negative.")
    except ValueError as ve:
        print(f"Invalid input: {ve}")
    else:
        print(f"Valid age: {age}")
    finally:
        print("Age validation complete.")


print()
check_age("-5")
check_age("20")
