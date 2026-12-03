with open("sample.txt", "r") as file:
    data = file.read()
upper = 0
lower = 0
for character in data:
    if character.isupper():
        upper += 1
    elif character.islower():
        lower += 1
print("Uppercase letters:", upper)
print("Lowercase letters:", lower)
