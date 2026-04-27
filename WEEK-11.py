try:
    age = int(input("Enter Age: "))

    if age < 0:
        raise ValueError("Age cannot be negative")

    print("Valid Age:", age)

except ValueError as e:
    print("Error:", e)