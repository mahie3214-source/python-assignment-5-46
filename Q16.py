file = open("mode_demo.txt", "w")
file.write("Original content\n")
file.close()

file = open("mode_demo.txt", "w")
file.write("New content using write mode\n")
file.close()

file = open("mode_demo.txt", "a")
file.write("Additional content using append mode\n")
file.close()

file = open("mode_demo.txt", "r")
print(file.read())
file.close()