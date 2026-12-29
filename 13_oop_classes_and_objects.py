from abc import ABC, abstractmethod


# 1. Class, __init__, instance attributes, and class/static methods
class Student:
    school = "ABC College"

    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

    def display(self):
        print(f"Student: {self.name}, Age: {self.age}, Course: {self.course}")

    @classmethod
    def school_name(cls):
        print("School:", cls.school)

    @staticmethod
    def welcome():
        print("Welcome students!")


Student.welcome()
Student.school_name()
student1 = Student("Sidhant", 20, "B.Tech in CSE")
student2 = Student("Ujla", 19, "B.Tech in CSE")
student1.display()
student2.display()


# 2. Encapsulation (private attribute __balance)
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Invalid or insufficient balance for withdrawal.")

    def get_balance(self):
        return self.__balance


account = BankAccount(5000)
print("\nInitial balance:", account.get_balance())
account.deposit(2000)
print("After deposit:", account.get_balance())
account.withdraw(1000)
print("After withdraw:", account.get_balance())


# 3. Inheritance and method overriding with super()
class Machine:
    def __init__(self, name, status="Stopped"):
        self.name = name
        self.status = status

    def start(self):
        self.status = "Running"
        print(f"{self.name}: starting machine -> status is now {self.status}.")

    def show_status(self):
        print(f"{self.name} [{self.status}]")


class Motor(Machine):
    def __init__(self, name, rpm, status="Stopped"):
        super().__init__(name, status)
        self.rpm = rpm

    def start(self):
        self.status = "Running at full speed"
        print(f"{self.name} (Motor, {self.rpm} RPM): energizing windings -> {self.status}.")


print()
machine = Machine("Pump-01", "Idle")
machine.show_status()
machine.start()

motor = Motor("Induction-Motor-A", rpm=1450)
motor.show_status()
motor.start()
motor.show_status()


# 4. Polymorphism and Abstract Base Class (ABC)
class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass


class Dog(Animal):
    def sound(self):
        print("Dog says: Bark")


class Cat(Animal):
    def sound(self):
        print("Cat says: Meow")


def make_sound(animal):
    animal.sound()


print()
make_sound(Dog())
make_sound(Cat())
