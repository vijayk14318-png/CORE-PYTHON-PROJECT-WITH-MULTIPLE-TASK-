

# Task 2: Employee – Constructor (__init__)
# Scenario: The company wants employee details to be initialized automatically whenever an employee object is created.
# Your Task:
# • Create an Employee class with a constructor accepting employee_id, name, department and salary.
# • Store these values using self.
# • Create a method display_details().
# • Create at least three Employee objects.
# • Display the details of all employees.

class Employee :

    def __init__(self,name,department,salary):   # • Create an Employee class with a constructor accepting employee_id, name, department and salary.
        self.name = name
        self.department = department   # • Store these values using self.
        self.salary = salary

    def display_details (self):    # • Create a method display_details().

        print(f"Name :       {self.name}")
        print(f"Department : {self.department}")
        print(f"Salary :     {self.salary}")
        print("=========================================")

emp_1 = Employee("Vijaykumar","IT",45000)        
emp_2 = Employee("digvijay","Production",34000)    # • Create at least three Employee objects.
emp_3 = Employee("raj","Finance",38000)    

emp_1.display_details()
emp_2.display_details()     # • Display the details of all employees.
emp_3.display_details()  