import customer_order as co

name    = "  aRJUN kUMAR  "
address = "42-b, 3rd Cross St., Bangalore,  KA,  560001"
product = "Wireless Headphones Pro (Black, 40mm)"

clean_name = name.strip().title()
print(f"Clean name : {clean_name}")

first_name = clean_name.split()[0]
print(f"First name : {first_name}")

parts = [p.strip() for p in address.split(",")]
city, state, pincode = parts[2], parts[3], parts[4]

print(f"Address city state and pincode : {city}, {state}, {pincode}")

Greeting = f"Hello {first_name}, you customer id is {co.customer_id}"
print(Greeting)

total = co.quantity * co.price

print(f"Total price for the order is {total:.2f}")

product = "Wireless Headphones Pro (Black, 40mm)"
product_name = product[:product.index("(")].strip()
product_specs = product[product.index("(")+1 : product.index(")")]
print(product_name)
print(product_specs)
