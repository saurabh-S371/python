class Person:
    def __init__(self, name, age):
        self.name = name          # Public
        self._age = age           # Protected
        self.__salary = 50000     # Private

    def show_salary(self):
        return self.__salary

p = Person("John", 30)
print(p.name)         # OK#
print(p._age)         # OK but not recommended
#print(p.show_salary())  # OK
print(p.__salary)   # ❌ AttributeError
