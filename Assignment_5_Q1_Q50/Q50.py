import os

filename = "final_demo.txt"
with open(filename, "w") as file:
    file.write("This is the file data.")

file = open(filename, "r")
print("File contents:", file.read())
file.close()

os.remove(filename)
print("File closed and deleted successfully.")
