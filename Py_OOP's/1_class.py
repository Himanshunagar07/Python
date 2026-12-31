# Class : Class is a blueprint or a template. Eg. Form for an exam that cotains name, age, electives, father's name etc.

# Object : Specific intance from the template (class). eg. Form which contains the data for john Doe.

# class Employee:
#     company = "HP"

#     def get_salary(self):
#         print(self)
#         return 34000

# e = Employee() # An Object of lcass employee is created here
# print(e.get_salary())# Employee e's get salary method is called.


# e1 = Employee() # An Object of lcass employee is created here
# print(e1.get_salary())
# print(e1.company) # Employee e's company attribute is called.
class Dog:  # We define a class called "Dog"
    species = "Canis familiaris" # A class attribute (shared by all Dogs)

    def __init__(self, name, breed):  # The constructor (explained later)
        self.name = name     # An instance attribute to store the dog's name
        self.breed = breed   # An instance attribute to store the dog's breed

    def bark(self):          # A method (an action the dog can do)
        print(f"{self.name} says Woof!")

# Now, let's create some Dog objects:
my_dog = Dog("Buddy", "Golden Retriever")  # Creating an object called my_dog
another_dog = Dog("Lucy", "Labrador")     # Creating another object

# We can access their attributes:
print(my_dog.name)       # Output: Buddy
print(another_dog.breed)  # Output: Labrador

# And make them perform actions:
my_dog.bark()            # Output: Buddy says Woof!
print(Dog.species)       # Output: Canis familiaris