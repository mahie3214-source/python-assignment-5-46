text = input("Enter text: ")
with open("user_text.txt", "w") as file:
    file.write(text)
print("Text saved successfully.")
