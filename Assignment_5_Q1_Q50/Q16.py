with open("mode_demo.txt", "w") as file:
    file.write("This is write mode.\n")
with open("mode_demo.txt", "a") as file:
    file.write("This is append mode.\n")
with open("mode_demo.txt", "r") as file:
    print(file.read())
