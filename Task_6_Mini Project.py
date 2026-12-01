

# # Task 6: Mini Project – Employee Management System
# # Scenario: Build a small employee management system using OOP concepts.
# # Your Task:
# # • Create a parent class Employee with employee_id, name and salary.
# # • Create Developer(Employee) with programming_language.
# # • Create Tester(Employee) with testing_tool.
# # • Use constructors in all classes.
# # • Implement display_info() in the parent class.
# # • Override display_info() in Developer and Tester to include role-specific information.
# # • Create at least two developers and two testers.
# # • Store all objects in a list and iterate through the list to display their details.

# class Employee :

#     def __init__(self,emp_id,name,salary):
#         self.employee = emp_id
#         self.name = name
#         self.salary = salary

#     def display(self):

#         print(self.employee)
#         print(self.name)
#         print(self.salary)
#         print("=============================")

# class Developer(Employee) :

#     def __init__(self, emp_id, name, salary,pro_lang):
#         super().__init__(emp_id, name, salary)

#         self.programing_language = pro_lang

#     def display(self):

#         print(self.employee)
#         print(self.name)
#         print(self.salary)
#         print(self.programing_language)
#         print("=============================")


# class Tester(Employee) :

#     def __init__(self, emp_id, name, salary,test_tool):
#         super().__init__(emp_id, name, salary)

#         self.testing_tool = test_tool

#     def display(self):

#         print(self.employee)
#         print(self.name)
#         print(self.salary)
#         print(self.testing_tool)
#         print("=============================")



# dev_1 = Developer(1001,"VijayKumar",45000,"Python")
# dev_2 = Developer(1002,"Rishik",35000,"Python Full Stack")

# tst_1 = Tester(2001,"Kiran",50000,"only 2")
# tst_2 = Tester(2002,"Raj",60000,"only 1")

# dev_1.display()
# dev_2.display()

# tst_1.display()
# tst_2.display()
    


# numbers = [10, 20, 10, 30, 20, 40, 30]
# new_list = []
# # numbers.append(40  )
# # # numbers.extend(100[0])
# # print(numbers)
# # numbers.pop()

# # new_set = set(numbers)
# # print(new_set)
# for one in numbers:
#     if one not in new_list:
#         new_list.append(one)

# print(new_list)

# numbers.sort()
# print(numbers)
