class Employee:
    company = "Asus" # This is class attributes

    def __init__(self, salary, name, bond, company):
        self.salary = salary # Create an instance attributes of name salary
        self.name = name
        self.bond = bond
        self.company = company
        


    def get_salary(self):
        return self.salary

    def get_info(self):
        print(f"The name of the employee is {self.name}. Salary is {self.salary}. The bond is for {self.bond}")

e1 = Employee(34000, "John Doe", 3, "tesla")
print(e1.company) # Will alwaysprint instance attributes whenever present.
print(Employee.company)  # This will always print the class atrributes.

# Object introspection: It is the process of examining the attributes and methods of an object at runtime. In Python, we can use the built-in functions dir() and type() to perform object introspection.
print(dir(e1)) # This will print all the attributes and methods of the object e1.
