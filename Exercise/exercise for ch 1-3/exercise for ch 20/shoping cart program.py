# Shopping cart program

foods = []
prices = []
total = 0

while True:
          food = input("Enter food item (or d to finish): ")
          if food.lower() == "d":
                    break     
          else:
                    price = float(input("Enter price of item: $"))
                    foods.append(food)
                    prices.append(price)

print("\nShopping Cart:")

for food, price in zip(foods, prices):
          print(f"{food} ${price:.2f}")
          total += price
print (f"the total price is {total}")
          