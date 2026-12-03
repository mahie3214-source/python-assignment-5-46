source = open("source.txt", "w")
source.write("This is the content of the source file.")
source.close()

source = open("source.txt", "r")
data = source.read()
source.close()

destination = open("destination.txt", "w")
destination.write(data)
destination.close()
print("File copied successfully.")