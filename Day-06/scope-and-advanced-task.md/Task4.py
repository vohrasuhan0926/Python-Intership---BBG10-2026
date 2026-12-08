#4.Write a function with a nested inner function where the outer function has a variable status = "pending".
# The inner function should change this to "completed" using nonlocal,and the outer function should print the final status after calling the inner function.

def process_task():
    status = "pending"
    
    def complete_task():
        nonlocal status
        status = "completed"
    
    complete_task()
    print("Final status:", status)
    
process_task()