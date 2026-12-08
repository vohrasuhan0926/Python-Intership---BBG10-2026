# 1. build_invoice using normal parameter, *args, and **kwargs
def build_invoice(customer_name, *prices, **details):
    print(f"1. Invoice for: {customer_name}")
    print(f"   Total Item Price: Rs. {sum(prices)}")
    print("   Extra Details:")
    for key, value in details.items():
        print(f"     - {key}: {value}")

build_invoice("Rumana", 250, 400, 150, discount="10%", tax="5%", payment_mode="UPI")
