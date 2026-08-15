# Iterables = An object/collection that can returns its elements one at a time,
#             allowing it to iterated over in a loop
# one thing to note that list turple are iterable and can be reverse
numbers = (1, 2, 3, 4, 5)

for number in numbers:
          print(number)
# it can use reverse like
# for number in reversed(numbers):

# one thing to note that objects cannot be reversed
fruits = {"apple", "orange", "banana", "coconut"}

for fruit in fruits:
          print(fruit)
# it cannot be reverse like 
# for fruit in reversed(fruits):

name = "Bro Code"

for character in name:
          print(character, end=" ")
          
my_dictionary = {"A": 1, "B": 2, "C": 3}

for key, value in my_dictionary.items():
          print(f"{key} = {value}")
          