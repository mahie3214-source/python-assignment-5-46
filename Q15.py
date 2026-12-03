file = open("notes.txt", "w")
file.write("This is the original text.\n")
file.close()

file = open("notes.txt", "a")
file.write("This text is appended.")
file.close()

file = open("notes.txt", "r")
print(file.read())
file.close()