# List comprehension = A concise way to create lists in python
#                      Compact and easier to read than traditional loops
#                      [expression for value in iterable if condition]
# traditional way
# doubles = []
# for x in range(1, 11):
#           doubles.append(x * 2)
          
# print(doubles)
# modern way
doubles = [x * 2 for x in range(1, 11)]
print(doubles)
triples = [y * 3 for y in range(1, 11)]
print(triples)
squares = [z * z for z in range (1, 11)]
print(squares)
#----------String----------
fruits = ["apples", "orange", "banana","coconut" ]
fruits = [fruit.upper()for fruit in fruits]
print(fruits)
# To return first character 
fruit_chars = [fruit[0] for fruit in fruits]
print(fruit_chars)
# to check the use if
numbers = [1, -2, 3, -4, 5, -6, 8, -7]
positive_nums = [num for num in numbers if num >= 0]
negative_nums = [num for num in numbers if num < 0]
even_nums = [num for num in numbers if num % 2== 0]
odd_nums  = [num for num in numbers if num % 2 == 1]

print(positive_nums)
print(negative_nums)
print(even_nums)
print(odd_nums)
# exercise
grades = [85, 42, 79, 90, 56, 61, 30]
passing_grades = [grade for grade in grades if grade >= 60]

print(passing_grades)