# Exercise 2 Shopping Cart Program
# This program simulates a simple shopping cart where users can add items and calculate the total cost
items = (input("What items you want to add to the cart: "))
price = float(input("Enter the price of the item: "))
quantity = int(input("Enter the quantity of the item: "))
total_cost = price * quantity
print(f"You have added {quantity} of {items} to your cart. The total cost is: ${total_cost}.")

