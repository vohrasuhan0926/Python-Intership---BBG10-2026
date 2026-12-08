# 4. Group words by their first letter using setdefault()
words = ["apple", "ant", "banana", "bat", "cat", "carrot"]
grouped_words = {}
for word in words:
    first_letter = word[0]
    grouped_words.setdefault(first_letter, []).append(word)
print("4. Grouped words:", grouped_words)
