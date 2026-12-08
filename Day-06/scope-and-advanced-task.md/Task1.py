#1.Write a function that uses a global variable to keep track of how many times it has
# been called in total, across multiple calls. Call it 4 times and print the final count.

call_count = 0

def track_calls():
    global call_count
    call_count += 1
    
track_calls()
track_calls()
track_calls()
track_calls()

print("Number of times track_calls() was called:", call_count)