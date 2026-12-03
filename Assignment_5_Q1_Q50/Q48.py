import os

filename = input("Enter file name: ")
if os.path.exists(filename):
    print("File exists.")
    print("File size:", os.path.getsize(filename), "bytes")
else:
    print("File does not exist.")
