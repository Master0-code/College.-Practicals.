#create an employee class using inheritance
class employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def display(self):
        print ("Employee name", self.name)
        print("salary",self.salary)

class manager(employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department = department

    def display_details(self):
        self.display()
        print("Department", self.department)    



m1 = manager("rahul",5000, "IT")

m1.display_details()