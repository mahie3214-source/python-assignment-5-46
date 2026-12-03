file = open("source.txt", "w")
file.write("Python File Handling")
file.close()

source = open("source.txt", "r")
data = source.read()
source.close()

destination = open("reverse.txt", "w")
destination.write(data[::-1])
destination.close()
print("Reversed content:", open("reverse.txt", "r").read())