products = {"apple": 3, "banana": 5, "bread": 2, "milk": 4}

product1 = input ("1. product: ")
product2 = input ("2. product: ")
product3 = input ("3. product: ")

basket = [product1, product2, product3]

total = 0
found =[]

for item in basket:
    if item in products:
        total = total + products[item]
        found.append(item)
    else:
        print(f"Warning: {item} is not available.")

print("Your basket:", ",".join(found))
print("Total price:", total)





