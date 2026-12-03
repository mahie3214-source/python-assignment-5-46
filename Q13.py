lines = ["Hello\n", "Welcome to Python\n", "File handling example\n"]
file = open("lines.txt", "w")
file.writelines(lines)
file.close()
print("Multiple lines written successfully.")