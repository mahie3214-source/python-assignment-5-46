import os

old_name = "old_text.txt"
new_name = "new_text.txt"

file = open(old_name, "w")
file.write("This is the renamed text file.")
file.close()

if os.path.exists(new_name):
    os.remove(new_name)
os.rename(old_name, new_name)

file = open(new_name, "r")
print(file.read())
file.close()