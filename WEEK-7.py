from datetime import datetime

class Record:
    def __init__(self):
        self.created_time = datetime.now()

class Grievance(Record):
    def __init__(self, name, dept, category, desc):
        super().__init__()
        self.name = name
        self.dept = dept
        self.category = category
        self.desc = desc

    def display(self):
        print("\nStudent Name:", self.name)
        print("Department:", self.dept)
        print("Category:", self.category)
        print("Description:", self.desc)
        print("Created Time:", self.created_time)

name = input("Enter Student Name: ")
dept = input("Enter Department: ")
category = input("Enter Grievance Category: ")
desc = input("Enter Description: ")

g = Grievance(name, dept, category, desc)
g.display()
print("Grievance Record Created Successfully")