with open("append_read.txt", "a+") as file:
    file.write("New text added.\n")
    file.seek(0)
    print(file.read())
