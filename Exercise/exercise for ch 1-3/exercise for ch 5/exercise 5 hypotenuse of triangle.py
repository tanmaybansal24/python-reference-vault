import math
a = float(input ("Enter side A: "))
b = float(input ("Enter side B: "))
c = math.sqrt(a**2 + b**2)
print(f"The hypotenuse of the triangle with sides {a} and {b} is: {c:.2f}")