with open("write_read.txt", "w+") as file:
    file.write("Hello Python!")
    file.seek(0)
    print(file.read())
