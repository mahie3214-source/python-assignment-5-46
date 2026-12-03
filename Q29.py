file = open("sample.txt", "w")
file.write("Python programming")
file.close()

file = open("sample.txt", "r")
file.seek(7)
print(file.read())
file.close()