# 3. Nested dictionary for a small library & issuing a book
library = {
    "B101": {"title": "Python Crash Course", "author": "Eric Matthes", "copies": 4},
    "B102": {"title": "Clean Code", "author": "Robert Martin", "copies": 2},
    "B103": {"title": "Automate the Boring Stuff", "author": "Al Sweigart", "copies": 5}
}
# Issue book B102 (reduce available copies by 1)
library["B102"]["copies"] -= 1
print("3. Updated Library after issuing B102:", library["B102"])
