file = open("sample.txt", "w")
file.write("Original text")
file.close()

file = open("sample.txt", "a+")
file.write("\nAppended text")
file.seek(0)
print(file.read())
file.close()