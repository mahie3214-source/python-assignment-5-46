file = open("sample.txt", "w")
file.write("Apple\nBanana\nMango\n")
file.close()

file = open("sample.txt", "r")
lines = file.readlines()
print(lines)
file.close()