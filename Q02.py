file = open("sample.txt", "w")
file.write("Python file handling")
file.close()

file = open("sample.txt", "r")
print(file.read())
file.close()