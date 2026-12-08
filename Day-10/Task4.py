file = open("input.txt", "r")
data = file.read()
file.close()

file = open("copy.txt", "w")
file.write(data)
file.close()

print("File copied successfully!")