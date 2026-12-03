import os

filename = "sample.txt"
file = open(filename, "w")
file.write("Checking file path functions.")
file.close()

print("Path exists:", os.path.exists(filename))
print("File size:", os.path.getsize(filename), "bytes")