file = open("sample.txt", "w")
file.write("Python File HANDLING")
file.close()

file = open("sample.txt", "r")
data = file.read()
upper = 0
lower = 0
for char in data:
    if char.isupper():
        upper += 1
    elif char.islower():
        lower += 1
print("Uppercase letters:", upper)
print("Lowercase letters:", lower)
file.close()