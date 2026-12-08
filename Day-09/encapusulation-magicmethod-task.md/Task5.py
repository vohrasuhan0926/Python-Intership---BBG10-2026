#5. Stack (Private List + push , pop, __str__).

class Stack:
    def __init__(self):
        self.__items = []

    def push(self, item):
        self.__items.append(item)

    def pop(self):
        if not self.__items:
            raise IndexError("Cannot pop from an empty stack.")
        return self.__items.pop()

    def __str__(self):
        return f"Stack (top -> bottom): {self.__items[::-1]}"

# Test
s = Stack()
s.push(10)
s.push(20)
s.push(30)
print(s)
s.pop()
print("After pop:", s)