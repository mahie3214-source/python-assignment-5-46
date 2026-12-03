file = open("sample.txt", "w")
file.write("Python programming")
file.close()

file = open("sample.txt", "r")
print(file.read(10))
file.close()