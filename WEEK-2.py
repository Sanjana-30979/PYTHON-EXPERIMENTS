students = []

while True:
    print("\n1.Add 2.View 3.Exit")
    ch = input("Choice: ")

    if ch == "1":
        name = input("Name: ")
        sid = input("ID: ")
        dept = input("Dept: ")

        students.append({"name": name, "id": sid, "dept": dept})
        print("Added!")

    elif ch == "2":
        for s in students:
            print(s)

    elif ch == "3":
        break