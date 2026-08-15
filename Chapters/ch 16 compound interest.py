# Python compound interest calculator
# This program calculates the compound interest on an investment
principle = 0
rate = 0
time = 0

while True:# While principle <= 0: (can also be used but it will not work if principle is not defined before the loop)
          principle = float(input("Enter the principle amount: "))
          if principle <= 0:
                    print("Please enter a valid principle amount greater than 0.")
          else:
                    break

while True:# While rate <= 0: (can also be used but it will not work if rate is not defined before the loop) 
          rate = float(input("Enter the rate of interest: "))
          if rate <= 0:
                    print("Please enter a valid rate of interest greater than 0.")
          else:
                    break

while True: # While time <= 0: (can also be used but it will not work if time is not defined before the loop)
          time = int(input("Enter the time period: "))
          if time <= 0:
                    print("Please enter a valid time period greater than 0.")
          else:
                    break

# Calculate total balance amount after the time period using the compound interest formula
total_balance = principle * (1 + rate/100) ** time 

print(f"Balance amount after {time} year/s: ${total_balance:.2f}")