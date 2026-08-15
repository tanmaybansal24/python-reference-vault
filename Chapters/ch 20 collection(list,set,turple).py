# Collection = A variable that can hold multiple values
# List = A collection that is ordered and changeable.Duplicate ok
# Set = A collection that is unordered and unindexed,but add/remove OK. No duplicate allowed
# Tuple = A collection that is ordered and unchangeable.Duplicate OK. Faster than list

##               List                ##

fruits = ["apple", "orange", "banana", "coconut"]
# print(dir(fruits)) # dir() = built-in function that returns all properties and methods of the specified object, without the values
# print(help(fruits)) # help() = built-in function that returns all properties and methods of the specified object, with the values
# print(len(fruits)) # len() = built-in function that returns the number of items in an object
# print("pineapple" in fruits) # in = built-in function that returns True if a specified value is present in the object

# fruits[0] = "pineapple" # change value of list
# fruits.append("pineapple") # add item to the end of the list
# fruits.remove("apple") # remove item from the list
# fruits.insert(1, "kiwi") # add item at specified index
# fruits.sort() # sort items in the list
# fruits.reverse() # reverse the order of the list
# fruits.clear() # remove all items from the list
# print(fruits.count("apple")) # count() = built-in function that returns the number of times a specified value occurs in a list
print(fruits)
#for fruit in fruits:
          #print(fruit) # for loop = a statement that will execute its block of code a limited amount of times

##               Set                ##  
fruits = {"apple", "orange", "banana", "coconut"}
# print(dir(fruits)) # dir() = built-in function that returns all properties and methods of the specified object, without the values
# print(help(fruits)) # help() = built-in function that returns all properties and methods of the specified object, with the values
# print(len(fruits)) # len() = built-in function that returns the number of items in an object
# print("pineapple" in fruits) # in = built-in function that returns True if a specified value is present in the object
# print(fruit[0]) # cant access items in a set by index because sets are unordered

# fruits.add("pineapple") # add item to the set
# fruits.remove("apple") # remove item from the set
# fruits.clear() # remove all items from the set
# fruits.pop() # remove a random item from the set

##               Tuple                ##
fruits = ("apple", "orange", "banana", "coconut")
# print(dir(fruits)) # dir() = built-in function that returns all properties and methods of the specified object, without the values
# print(help(fruits)) # help() = built-in function that returns all properties and methods of the specified object, with the values
# print(len(fruits)) # len() = built-in function that returns the number of items in an object
# print("pineapple" in fruits) # in = built-in function that returns True if a specified value is present in the object
# print(fruit[0]) # can access items in a tuple by index because tuples are ordered

# print(fruits.index("apple")) # index() = built-in function that returns the index of the first occurrence of a specified value
print(fruits.count("apple")) # count() = built-in function that returns the number of times a specified value occurs in a tuple

# print(fruits)
for fruit in fruits:
          print(fruit) # for loop = a statement that will execute its block of code a limited amount of times
