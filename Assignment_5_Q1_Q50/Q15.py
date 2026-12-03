text = input("Enter text to append: ")
with open("sample.txt", "a") as file:
    file.write("\n" + text)
print("Text appended successfully.")
