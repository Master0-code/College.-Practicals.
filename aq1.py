
# Create an employee class using inheritance

class employee:
    def __init__(self, name, salary, department):
        self.name = name
        self.salary = salary
        self.department = department

    def display(self):
        print("Name:", self.name)
        print("Salary:", self.salary)
        print("Department:", self.department)


class manager(employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary, department)


m1 = manager("rahul", 5000, "IT")
e1 = employee("heesan", 1000000, "UPPER-LEVEL")

m1.display()
print()
e1.display()
