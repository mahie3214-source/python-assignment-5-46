names = ["Mahi", "Aarav", "Riya", "Rahul", "Priya"]
file = open("students.txt", "w")
for name in names:
    file.write(name + "\n")
file.close()
print("Student names saved.")