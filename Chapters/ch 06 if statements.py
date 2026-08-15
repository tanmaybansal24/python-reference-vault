# if = Do some code only if a certain condition is true
#      Else do something else
# to check the user is eligible to vote based on their age
age = int(input("Enter your age: "))
if age >= 18:
          print("You are eligible to vote.")
elif age < 18:
          print("You are not eligible to vote.")
else:
          print("You are not eligible to vote.")
# to ask the user if they want to continue and respond accordingly
response = input("Do you want to continue? (yes/no): ")
if response.lower() == "yes":
          print("You chose to continue.")
else:
          print("You choose not to continue.")
# to greet the user based on their name and if name is empty, print a message indicating that no name was entered
name = input("Enter your name: ")
if name == "":
          print("You did not enter a name.")
else:
          print(f"Hello, {name}!")
#Boolean state = True or False
online = True
if online:
          print("The user is online.")
else :
          print("The user is offline.")
