import os

filename = "sample.txt"
file = open(filename, "w")
file.write("Checking whether file exists.")
file.close()

if os.path.isfile(filename):
    print("File exists.")
else:
    print("File does not exist.")