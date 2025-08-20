def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount = price * (discount_percent / 100)
        return price - discount
    else: 
        return price
    
print(calculate_discount(90, 10))
   

#User input
price = float(input("Enter original price: "))
discount_percent = float(input("Enter discount percentage: "))

# calculate final price

final_price = calculate_discount(price, discount_percent)

# print result

print("The final price is: {final_price}")