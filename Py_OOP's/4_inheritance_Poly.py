# Inheritance and Polymorphism in Python
class Animal:  # Parent class (superclass)
    location = "Australia"
    def __init__(self, name):
        self.name = name
    def speak(self):
        print("Speaking...")

class dog(Animal): # This is how inheritamce is done in python.
    def speak(self):
        super().speak() # We are using the speak function of the parent class
        print("Woof!")

# a = Animal("Dog")
# a.speak()
d = dog("Bruno")
d.speak()
# print(d.location)
