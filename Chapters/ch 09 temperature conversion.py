unit = input("Enter the temperature unit (C or F):  ")
temp = float(input("Enter the temperature: "))

if unit == "C":
    temp = (temp * 9/5) + 32
    print(f"The temperature is: {temp:.2f} fahrenheit")
elif unit == "F":
        temp = (temp - 32) * 5/9
        print(f"The temperature is: {temp:.2f} celsius")
else:
        print("Invalid unit. Please enter 'C' for Celsius or 'F' for Fahrenheit.")
        print(f"The temperature is: {temp:.2f} {unit}")