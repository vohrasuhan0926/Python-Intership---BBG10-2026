file = open("my_story.txt", "r")

for line in file:
    print(line.strip(), "Length:", len(line.strip()))

file.close()