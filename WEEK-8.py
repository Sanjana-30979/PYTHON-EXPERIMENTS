import json
import csv

student = {
    "id": input("Enter ID: "),
    "name": input("Enter Name: "),
    "dept": input("Enter Department: "),
    "grievance": input("Enter Grievance: ")
}

with open("student.json", "w") as f:
    json.dump(student, f)

with open("students.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["ID", "Name", "Department", "Grievance"])
    writer.writerow([
        student["id"],
        student["name"],
        student["dept"],
        student["grievance"]
    ])

print("Data saved to JSON and CSV successfully")