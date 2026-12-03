file = open("sample.txt", "w")
file.write("Hello Python")
file.close()

file = open("sample.txt", "r")
data = file.read()
print("Total characters:", len(data))
file.close()