import os

old_name = input("Enter existing file name: ")
new_name = input("Enter new file name: ")
if os.path.exists(old_name):
    os.rename(old_name, new_name)
    with open(new_name, "r") as file:
        print(file.read())
else:
    print("File does not exist.")
