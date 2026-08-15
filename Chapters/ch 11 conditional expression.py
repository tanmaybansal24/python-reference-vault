#Conditional Expression  - A one line shortcut for the if-else statement (ternary operator)
#                   Print or assign one of two values based on a condition 
#                   x if condition else y
# Code to check if num is positive or negative
num = 5
print ("positive" if num > 0 else "Negative")
# Code to check if no. is odd or even
result = "Even" if num % 2 == 0 else "odd"
print(result)
# Code to tell the maximum or minimum no.
a = 6
b = 7
max_num = a if a > b else b
print(max_num)
min_num = a if a < b else b
print(min_num)
# code to tell if you are adult or child
age = int(input("Enter your age: "))
print("Adult" if age >= 18 else "Child")
# code to tell the weather condition ("Hot" or "Cold")
temp = int(input("Enter the temperature whose weather condition you want to find out: "))
weather = "Hot" if temp > 20 else "Cold"
print(weather)
# code to check if the password is write or wrong if wrong you will not get access
key = input("Enter password to get access: ")
access_level = "Full Access" if key == "admin" else "Limited access"
print(access_level)