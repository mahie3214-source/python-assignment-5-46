file1 = open("first.txt", "w")
file1.write("Content of first file.\n")
file1.close()

file2 = open("second.txt", "w")
file2.write("Content of second file.")
file2.close()

file1 = open("first.txt", "r")
data1 = file1.read()
file1.close()

file2 = open("second.txt", "r")
data2 = file2.read()
file2.close()

file3 = open("merged.txt", "w")
file3.write(data1 + data2)
file3.close()
print("Files merged successfully.")