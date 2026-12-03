number = int(input("Enter a number: "))
file = open("table.txt", "w")
for i in range(1, 11):
    file.write(str(number) + " x " + str(i) + " = " + str(number * i) + "\n")
file.close()
print("Multiplication table saved.")