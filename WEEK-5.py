students = {}
ids = set()
logs = []

def add_student():
    sid = input("ID: ")
    if sid in ids:
        print("Duplicate")
        return

    students[sid] = {
        "name": input("Name: "),
        "dept": input("Dept: "),
        "grievances": []
    }

    ids.add(sid)
    logs.append((sid, "Added"))

def add_grievance():
    sid = input("ID: ")

    if sid in students:
        students[sid]["grievances"].append(
            (input("Category: "), input("Desc: "))
        )
        logs.append((sid, "Grievance"))
    else:
        print("Not found")

def view():
    for k in students:
        print(k, students[k])

while True:
    print("\n1.Add 2.Grievance 3.View 4.Logs 5.Exit")
    ch = input()

    if ch == "1":
        add_student()
    elif ch == "2":
        add_grievance()
    elif ch == "3":
        view()
    elif ch == "4":
        print(logs)
    elif ch == "5":
        break