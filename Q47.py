import os

path = input("Enter path to check: ")
if os.path.isfile(path):
    print("The path is a file.")
elif os.path.isdir(path):
    print("The path is a directory.")
else:
    print("Path does not exist.")