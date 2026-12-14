"""
Three kinds of methods on a class: instance methods (need self), class
methods (need cls, share state across ALL instances), and static methods
(need neither -- just live inside the class namespace for organization).
"""

from datetime import date


class Employee:
    raise_percentage = 1.05  # class attribute shared by all employees

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def apply_raise(self):
        # Instance method: operates on THIS specific employee's salary.
        self.salary *= Employee.raise_percentage

    @classmethod
    def set_raise_percentage(cls, new_percentage):
        # Classmethod: changes something shared by ALL instances, not just one.
        cls.raise_percentage = new_percentage

    @classmethod
    def from_birth_year(cls, name, birth_year):
        # Common classmethod pattern: an "alternative constructor".
        salary = 50_000  # some default starting salary
        age = date.today().year - birth_year
        instance = cls(name, salary)
        instance.age = age
        return instance

    @staticmethod
    def is_workday(day):
        # Staticmethod: logically related to Employee, but doesn't need
        # self OR cls -- it's just a plain function grouped here for organization.
        return day.weekday() < 5  # Mon-Fri = 0-4


if __name__ == "__main__":
    emp1 = Employee("Asha", 60_000)
    emp1.apply_raise()
    print(f"Asha's salary after raise: {emp1.salary:.2f}")

    # Classmethod changes the setting for EVERY employee, present and future.
    Employee.set_raise_percentage(1.10)
    emp2 = Employee("Ravi", 60_000)
    emp2.apply_raise()
    print(f"Ravi's salary with new raise %: {emp2.salary:.2f}")

    emp3 = Employee.from_birth_year("Neha", 1998)
    print(f"Neha created via alt constructor, age={emp3.age}, salary={emp3.salary}")

    print(f"Is today a workday? {Employee.is_workday(date.today())}")

    print("\nPitfall: calling a classmethod via an INSTANCE still affects the")
    print("shared class attribute for everyone -- it does not make a private copy.")
