file = open("sample.txt", "w")
file.write("Python is easy.\nJava is popular.\nPython is powerful.")
file.close()

word = input("Enter word to search: ")
file = open("sample.txt", "r")
for line in file:
    if word.lower() in line.lower():
        print(line, end="")
file.close()