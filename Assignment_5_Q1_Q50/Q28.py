with open("sample.txt", "r") as file:
    file.seek(5)
    print("Position after seek:", file.tell())
    print(file.read())
