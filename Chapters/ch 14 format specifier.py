# format specifiers = {:flags} format a value based on what flags are inserted
# .(number)f = round to that many decimal places(fixed point)
# :(number) = allocate that many spaces for the value
# :03 = allocate and zero pad the value to 3 spaces
# :< = left align the value
# :> = right align the value
# :^ = center align the value
# :+ = use a plus sign to indicate positive values
# := = place the sign to the left of the padding
# : = insert a space between positive numbers
# :, = use a comma as a thousands separator

price1 = 3000.14159
price2 = -9870.65
price3 = 12.34

print(f"Price 1: {price1:.2f}")
print(f"Price 2: {price2:.2f}")
print(f"Price 3: {price3:.2f}")

print(f"Price 1: {price1:10}")
print(f"Price 2: {price2:10}")
print(f"Price 3: {price3:10}")

print(f"Price 1: {price1:010}")
print(f"Price 2: {price2:010}")
print(f"Price 3: {price3:010}")

print(f"Price 1: {price1:<10}")
print(f"Price 2: {price2:<10}")
print(f"Price 3: {price3:<10}")

print(f"Price 1: {price1:>10}")
print(f"Price 2: {price2:>10}")
print(f"Price 3: {price3:>10}")

print(f"Price 1: {price1:^10}")
print(f"Price 2: {price2:^10}")
print(f"Price 3: {price3:^10}")

print(f"Price 1: {price1:+}")
print(f"Price 2: {price2:+}")
print(f"Price 3: {price3:+}")

print(f"Price 1: {price1: }")
print(f"Price 2: {price2: }")
print(f"Price 3: {price3: }")

print(f"Price 1: {price1:,}")
print(f"Price 2: {price2:,}")
print(f"Price 3: {price3:,}")

print(f"Price 1: {price1:+,.2f}")
print(f"Price 2: {price2:+,.2f}")
print(f"Price 3: {price3:+,.2f}")