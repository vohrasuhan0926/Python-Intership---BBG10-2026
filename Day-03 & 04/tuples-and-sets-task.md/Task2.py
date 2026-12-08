# 2. Product tuple immutability and creating an updated tuple
product = ("Laptop", 55000, 10)
 #product[1] = 52000  # This causes TypeError: 'tuple' object does not support item assignment
updated_product = (product[0], 52000, product[2])
print("2. Updated Product:", updated_product)
