file = open("sample.txt", "w")
file.write("Hello Python!\nWelcome to file handling.")
file.close()

file = open("sample.txt", "r")
print(file.read())
file.close()