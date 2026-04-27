def add_student():
    name = input("Enter Name: ")
    sid = input("Enter ID: ")
    dept = input("Enter Department: ")

    return {
        "name": name,
        "id": sid,
        "dept": dept
    }

student = add_student()

print("\nStudent Details")
print("Name:", student["name"])
print("ID:", student["id"])
print("Department:", student["dept"])