file = open("sample.txt", "w")
file.write("Hello")
file.close()

file = open("sample.txt", "r+")
print("Original:", file.read())
file.seek(0)
file.write("Hi")
file.close()

file = open("sample.txt", "r")
print("Updated:", file.read())
file.close()