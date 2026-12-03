class Animal:
    def speak(self):
        print("boof")
class Dog(Animal):
    def bark(self):
        print("barking")

d = Animal()
d.speak()