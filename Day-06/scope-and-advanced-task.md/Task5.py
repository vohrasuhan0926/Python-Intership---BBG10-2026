#5.Write a small script with three variables all named mode, one global, one inside an outer function, and one inside an inner function nested inside that outer function. Print all three at the correct points in the code to clearly show the LEGB lookup order in action.

mode = "global mode"

def outer_function():
    mode = "Enclosing mode"
    
    def inner_function():
        mode = "Local mode"
        print("Inside inner_function:", mode)
        
    inner_function()
    print("Inside outer_function:", mode)
    
outer_function()
print("In global scope:", mode)