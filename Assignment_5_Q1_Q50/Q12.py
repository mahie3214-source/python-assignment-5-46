names = ["Mahi", "Aman", "Riya", "Rahul", "Neha"]
with open("students.txt", "w") as file:
    for name in names:
        file.write(name + "\n")
print("Student names written successfully.")
