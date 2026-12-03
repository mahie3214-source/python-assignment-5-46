file = open("sample.txt", "w")
file.write("ABCDEFGHIJKLMN")
file.close()

file = open("sample.txt", "r")
file.seek(5)
print("Position after seek:", file.tell())
print(file.read())
file.close()