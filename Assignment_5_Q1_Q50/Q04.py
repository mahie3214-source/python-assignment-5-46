filename = "sample.txt"
with open(filename, "r") as file:
    line = file.readline()
    while line:
        print(line, end="")
        line = file.readline()
