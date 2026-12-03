file = open("sample.txt", "w")
file.write("Demonstrating read mode.")
file.close()

file = open("sample.txt", "r")
print(file.read())
file.close()