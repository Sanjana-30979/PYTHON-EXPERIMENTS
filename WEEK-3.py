students = []

def add_student():
    students.append({
        "name": input("Name: "),
        "id": input("ID: "),
        "dept": input("Dept: ")
    })

def search():
    key = input("Enter Name/ID: ")
    for s in students:
        if s["name"] == key or s["id"] == key:
            print(s)

while True:
    print("\n1.Add 2.Search 3.View 4.Exit")
    ch = input()

    if ch == "1":
        add_student()
    elif ch == "2":
        search()
    elif ch == "3":
        print(students)
    elif ch == "4":
        break