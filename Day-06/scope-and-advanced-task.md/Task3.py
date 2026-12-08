#3.Create two completely independent counters using the same closure function from the example, and prove they do not affect each other by calling each one a different number of times and printing both results.

def make_counter(start):
    count = start
    def increment():
        nonlocal count
        count += 1
        return count
    
    return increment

counter_a = make_counter(0)
counter_b = make_counter(100)

#call counter_a 3 times
counter_a()
counter_a()
result_a = counter_a()

#call counter_b 2 times
counter_b()
result_b = counter_b()

print("Result for counter_a:", result_a)
print("Result for counter_b:", result_b)