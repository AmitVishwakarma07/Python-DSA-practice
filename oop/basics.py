'''class Animal:
    def speak(self):
        print("boof")
class Dog(Animal):
    def bark(self):
        print("barking")

d = Animal()
d.speak()'''

class Employee:
    def __init__(self, name, salary, department):
        self.name = name
        self.salary = salary
        self.department = department

    def display_details(self):
        print("Name:", self.name)
        print("Salary:", self.salary)
        print("Department:", self.department)


E1 = Employee("Amit", 10000, "IT")
E2 = Employee("Rahul", 20000, "HR")

E1.display_details()
E2.display_details()
