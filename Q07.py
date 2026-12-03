file = open("sample.txt", "w")
file.write("First line\nSecond line\nThird line")
file.close()

file = open("sample.txt", "r")
lines = file.readlines()
print("Total lines:", len(lines))
file.close()