# while loop = execute some code as long as a condition is true
# example 1 (getting a valid name until it is provided else the code will run for infinite until it gets valid name )
name = input("Enter your name: ")
while name == "":
          print("You did not enter your name")
          name = input("Enter your name: ")
          
print(f"Hello {name}")
# example 2 (getting a valid age until it is provided else the code will run for infinite until it gets valid age )
age = int(input("Enter your age: "))
while age <= 0:
          print("You did not enter a valid age")
          age = int(input("Enter your age: "))
          
print(f"You are {age} years old")
# example 3 (enter a food you like until you enter 'quit' to exit the loop))
food = input("Enter a food you like (type 'q' to exit): ")
while not food == "q":
          print(f"You like {food}")
          food = input("Enter a food you like (type 'q' to exit): ")
print("bye")
# example 4 (enter valid no. between 1 to 10 until you write a ))
num = int(input("Enter a #between 1 - 10: "))
while num < 1 or num > 10:
          print("You did not enter a valid number")
          num = int(input("Enter a #between 1 to 10: "))
print(f"Your number is {num}")