class person:
    def __init__(self,name,age):
        self.name = name 
        self.age = age
    def print_person(self):
        print(f"Name of a person is {self.name} and age is {self.age}.")

p1 = person("Jhon Dhoe",25)
# print(p1.name, p1.age)
p1.print_person()
