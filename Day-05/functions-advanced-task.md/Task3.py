# 3. Convert Celsius list to Fahrenheit using map() and lambda
celsius_temps = [0, 20, 30, 37, 100]
fahrenheit_temps = list(map(lambda c: (c * 9/5) + 32, celsius_temps))
print("3. Fahrenheit temperatures:", fahrenheit_temps)
