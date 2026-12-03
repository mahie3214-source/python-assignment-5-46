import os

filename = "temporary.txt"
file = open(filename, "w")
file.write("This file is created, written, read and deleted.")
file.close()

file = open(filename, "r")
print("File content:", file.read())
file.close()

os.remove(filename)
print("File closed and deleted successfully.")