file = open("sample.txt", "w")
file.write("First line\nSecond line\nThird line")
file.close()

file = open("sample.txt", "r")
line = file.readline()
while line:
    print(line, end="")
    line = file.readline()
file.close()