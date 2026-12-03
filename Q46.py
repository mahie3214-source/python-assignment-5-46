import os

path = input("Enter directory path (press Enter for current directory): ")
if path == "":
    path = "."

for name in os.listdir(path):
    print(name)