with open("file1.txt", "r") as first:
    data1 = first.read()
with open("file2.txt", "r") as second:
    data2 = second.read()
with open("merged.txt", "w") as third:
    third.write(data1 + data2)
print("Files merged successfully.")
