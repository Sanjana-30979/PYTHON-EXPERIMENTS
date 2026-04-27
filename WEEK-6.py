class Student:
    def __init__(self, name, age, phone, dept):
        self.name = name
        self.age = age
        self.phone = phone
        self.dept = dept
        self.grievances = []

    def add_grievance(self, category, desc):
        self.grievances.append({
            "category": category,
            "description": desc
        })
        print("Grievance Added")

    def display(self):
        print("\nName:", self.name)
        print("Department:", self.dept)

        for g in self.grievances:
            print(g["category"], "-", g["description"])


name = input("Enter Name: ")
age = int(input("Enter Age: "))
phone = input("Enter Phone: ")
dept = input("Enter Department: ")

s = Student(name, age, phone, dept)

while True:
    print("\n1.Add Grievance 2.View 3.Exit")
    ch = input("Choice: ")

    if ch == "1":
        cat = input("Category: ")
        desc = input("Description: ")
        s.add_grievance(cat, desc)

    elif ch == "2":
        s.display()

    elif ch == "3":
        break