file = open("my_story.txt", "r")

data = file.read()

words = data.split()

print("Total words:", len(words))

file.close()