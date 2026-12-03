import os

filename = input("Enter file name: ")
if os.path.exists(filename):
    print("File name:", os.path.basename(filename))
    print("Absolute path:", os.path.abspath(filename))
    print("File size:", os.path.getsize(filename), "bytes")
else:
    print("File does not exist.")
