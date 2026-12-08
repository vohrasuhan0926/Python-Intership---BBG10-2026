#2.Write a closure function make_greeting(language) that returns a function which greets a  name in either English or Hindi depending on the language passed when make_greeting
# was first called. For example, make_greeting("hindi")should return a function  that prints Namaste, <name> when called with a name.

def make_greeting(language):
    def greeting(name):
        if language.lower() == "hindi":
            return f"Namaste, {name}"
        else:
            return f"Hello, {name}"
    return greeting

hindi_greet = make_greeting("hindi")
english_greet = make_greeting("english")

print(hindi_greet("Alice"))
print(english_greet("Bob")) 
