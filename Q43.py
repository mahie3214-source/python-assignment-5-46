import os

old_name = "old_file.txt"
new_name = "new_file.txt"

file = open(old_name, "w")
file.write("This file will be renamed.")
file.close()

if os.path.exists(new_name):
    os.remove(new_name)
os.rename(old_name, new_name)
print("File renamed successfully.")