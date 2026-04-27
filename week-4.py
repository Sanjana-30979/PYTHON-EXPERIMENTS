students = []

def add_student():
    students.append({
        "id": input("ID: "),
        "name": input("Name: "),
        "dept": input("Dept: "),
        "grievances": []
    })

def add_grievance():
    sid = input("Enter ID: ")
    for s in students:
        if s["id"] == sid:
            g = {
                "category": input("Category: "),
                "desc": input("Description: ")
            }
            s["grievances"].append(g)
            print("Grievance Added")
            return

def view_all():
    for s in students:
        print(s["name"], s["grievances"])

while True:
    print("\n1.Add Student 2.Add Grievance 3.View 4.Exit")
    ch = input()

    if ch == "1":
        add_student()
    elif ch == "2":
        add_grievance()
    elif ch == "3":
        view_all()
    elif ch == "4":
        break