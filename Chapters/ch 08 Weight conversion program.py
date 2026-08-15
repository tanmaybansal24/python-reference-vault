# Python weight calculator
weight = float(input("Enter your weight: "))
unit = input("Enter your weight unit (K or L):  ")
if unit == "K":
          weight = weight * 2.205
          unit = "Lbs"
elif unit == "L":
          weight = weight / 2.205
          unit = "Kgs"
else:
          print("Invalid unit. Please enter 'K' for kilograms or 'L' for pounds.")
print(f"Your weight is: {weight:.2f} {unit}")
