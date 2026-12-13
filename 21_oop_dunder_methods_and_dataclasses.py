from dataclasses import dataclass


# Dunder (magic) methods customize how objects behave with built-ins & operators
class Book:
    def __init__(self, title: str, pages: int):
        self.title = title
        self.pages = pages

    def __str__(self) -> str:
        return f"'{self.title}' ({self.pages} pages)"

    def __repr__(self) -> str:
        return f"Book(title={self.title!r}, pages={self.pages})"

    def __len__(self) -> int:
        return self.pages

    def __eq__(self, other) -> bool:
        if not isinstance(other, Book):
            return False
        return self.title == other.title and self.pages == other.pages


b1 = Book("Python Crash Course", 544)
b2 = Book("Python Crash Course", 544)
print(b1)
print("Pages:", len(b1))
print("Same book?", b1 == b2)


# @property lets us validate values when setting an attribute
class Product:
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price  # uses the setter below

    @property
    def price(self) -> float:
        return self._price

    @price.setter
    def price(self, value: float) -> None:
        if value < 0:
            raise ValueError("Price cannot be negative.")
        self._price = value


laptop = Product("Laptop", 55000)
print(f"\n{laptop.name} price: {laptop.price}")
laptop.price = 52500
print("Updated price:", laptop.price)


# @dataclass automatically generates __init__, __repr__, and __eq__
@dataclass
class Student:
    name: str
    roll_no: int
    cgpa: float = 0.0


s1 = Student("Sidhant", 101, 8.7)
s2 = Student("Sidhant", 101, 8.7)
print("\nDataclass instance:", s1)
print("Equal?", s1 == s2)
