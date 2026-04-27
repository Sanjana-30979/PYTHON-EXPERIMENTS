# Week 1: Basic Input & Output

name = input("Enter Name: ")
sid = input("Enter Student ID: ")
dept = input("Enter Department: ")

print("1.Academic 2.Exam 3.Hostel 4.Fees 5.Others")
choice = input("Choose Category: ")

categories = ["Academic", "Exam", "Hostel", "Fees", "Others"]
category = categories[int(choice)-1] if choice.isdigit() else "Others"

desc = input("Enter Grievance: ")

print("\n--- Details ---")
print("Name:", name)
print("ID:", sid)
print("Dept:", dept)
print("Category:", category)
print("Grievance:", desc)