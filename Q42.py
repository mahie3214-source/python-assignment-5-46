import os

filename = "sample.txt"
file = open(filename, "w")
file.write("File information example.")
file.close()

print("File name:", os.path.basename(filename))
print("File size:", os.path.getsize(filename), "bytes")
print("Absolute path:", os.path.abspath(filename))