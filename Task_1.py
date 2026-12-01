
# Task 1: Student Class – Classes and Objects
# Scenario: A training institute wants to store basic student information.
# Your Task:
# • Create a class Student with attributes name, roll_no and course.
# • Create a method display_student() that prints all student details.
# • Create at least two Student objects with different values.
# • Call display_student() for both objects.

# Bonus Challenge: Add an email attribute and display it.


class Student:

    def __init__(self,name,roll_no,course):    # • Create a class Student with attributes name, roll_no and course.
        self.name = name
        self.roll_no = roll_no
        self.course = course

    def add_email (self,email):                 # Bonus Challenge: Add an email attribute and display it.

        self.email = email

    def display_student(self):                  # • Create a method display_student() that prints all student details.
        print(f"Name :    {self.name}")
        print(f"Roll_no : {self.roll_no}")
        print(f"Course :  {self.course}")
        print(f"Email :   {self.email}")
        print("============================================")

# • Create at least two Student objects with different values.
s1 = Student("Vijay Bura",2,"Python for data analtics")
s2 = Student("Sneha dixit",14,"Python for data science")

# Bonus Challenge: Adding an email attribute and display it.
s1.add_email("abc@gmail.com")
s2.add_email("xyz@gmail.com")

s1.display_student()
s2.display_student()


Student.s1.mro()