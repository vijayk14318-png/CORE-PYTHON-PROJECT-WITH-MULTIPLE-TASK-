
# # Task 4: Inheritance – Employee and Developer
# # Scenario: An organization has different types of employees. Every employee has common information, while
# # developers have additional information.
# # Your Task:
# # • Create a parent class Employee with name and salary.
# # • Add a display_info() method to Employee.
# # • Create a child class Developer that inherits Employee.
# # • Add a programming_language attribute to Developer.
# # • Create a method show_developer_info().
# # • Create a Developer object and display all information.

# Bonus Challenge: Add another child class Tester with a testing_tool attribute


class Employee:                        # • Create a parent class Employee with name and salary.
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
    def display (self):                # • Add a display_info() method to Employee.
        print(f"Name :   {self.name}")
        print(f"Salary : {self.salary}")
class Developer(Employee):                 # • Create a child class Developer that inherits Employee.
    def __init__(self, name, salary,pro_lang):         # • Add a programming_language attribute to Developer.
        super().__init__(name, salary)

        self.programming_language = pro_lang

    def show_developer_info(self):             # • Create a method show_developer_info().
        
        print(f"Programing Language : {self.programming_language}")

class Tester(Developer):                           # Bonus Challenge: Add another child class Tester with a testing_tool attribute


    def __init__(self, name, salary, pro_lang,t_tool):
        super().__init__(name, salary, pro_lang)

        self.testing_tool = t_tool

    def show_tester_info(self):

        print(f"Testing tool : {self.testing_tool}")


emp_1 = Tester("VijayKumar",45000,"Python","abcd")              # Bonus Challenge: Add another child class Tester with a testing_tool attribute

emp_1.display()
emp_1.show_developer_info()
emp_1.show_tester_info()
