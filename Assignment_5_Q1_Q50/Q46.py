import os

directory = input("Enter directory path (or press Enter for current folder): ")
if directory == "":
    directory = "."
for filename in os.listdir(directory):
    print(filename)
