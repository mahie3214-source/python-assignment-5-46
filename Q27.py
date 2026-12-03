file = open("sample.txt", "w")
file.write("Python file pointer")
file.close()

file = open("sample.txt", "r")
print("File pointer position:", file.tell())
file.read(6)
print("Position after reading 6 characters:", file.tell())
file.close()