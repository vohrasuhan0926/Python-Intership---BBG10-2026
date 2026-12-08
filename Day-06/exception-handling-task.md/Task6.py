#6.
def process_order(order):
    try:
        item = order["item"]
        price = order["price"]
    except KeyError as missing_key:
            print(f"Error: Missing key in order dictionary: {missing_key}" )
    else:
            print(f"Order conformed: {item}-Rs{price}")
    finally:
        print("Processing complete.")
        
process_order({"item": "Laptop", "price": 50000})
print("-------")
process_order({"item": "Mouse", "price": 500})
print("-------")
        

    