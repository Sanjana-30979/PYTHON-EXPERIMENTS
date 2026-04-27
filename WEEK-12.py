import matplotlib.pyplot as plt

category = ["Academic", "Hostel", "Exam", "Fees"]
count = [10, 6, 8, 4]

print("Grievance Data")
for i in range(len(category)):
    print(category[i], "-", count[i])

plt.bar(category, count)
plt.title("Grievance Categories")
plt.xlabel("Category")
plt.ylabel("Count")
plt.show()