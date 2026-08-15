# Strings method = Python has a large set of built-in strings methods that allow you to modify,search,clean and validate text
# 1. len() method = returns the length of a string
my_string = "Hello, World!"
print(len(my_string))  # Output: 13  
# 2. find() method = returns the index of the first occurrence of a substring in a string
my_string2 = "Hello, World!"              
print(my_string2.find("World"))  # Output: 7
# 3. rfind() method = returns the index of the last occurrence of a substring in a string
my_string3 = "Hello, World! Welcome to the World!"
print(my_string3.rfind("World"))  # Output: 26
# 4. index() method = returns the index of the first occurrence of a substring in a string, raises ValueError if not found
my_string4 = "Hello, World!"
print(my_string4.index("World"))  # Output: 7
# 5. rindex() method = returns the index of the last occurrence of a substring in a string, raises ValueError if not found
my_string5 = "Hello, World! Welcome to the World!"
print(my_string5.rindex("World"))  # Output: 26
# 6. count() method = returns the number of occurrences of a substring in a string
my_string6 = "Hello, World! Welcome to the World!"
print(my_string6.count("World"))  # Output: 2
# 7. upper() method = returns a copy of the string with all characters converted to uppercase
my_string7 = "Hello, World!"
print(my_string7.upper())  # Output: "HELLO, WORLD!"
# 8. lower() method = returns a copy of the string with all characters converted to lowercase
my_string8 = "Hello, World!"
print(my_string8.lower())  # Output: "hello, world!"
# 9. strip() method = returns a copy of the string with leading and trailing whitespace removed
my_string9 = "   Hello, World!   "
print(my_string9.strip())  # Output: "Hello, World!"
# 10. replace() method = returns a copy of the string with all occurrences of a substring replaced with another substring
my_string10 = "Hello, World! Welcome to the World!"
print(my_string10.replace("World", "Universe"))  # Output: "Hello, Universe! Welcome to the Universe!"
# 11. split() method = returns a list of substrings by splitting the string at a specified delimiter
my_string11 = "Hello, World! Welcome to the World!"
print(my_string11.split(" "))  # Output: ['Hello,', 'World!', 'Welcome', 'to', 'the', 'World!']
# 12. join() method = returns a string that is the concatenation of the strings in an iterable, separated by a specified delimiter
my_list = ["Hello", "World", "Welcome", "to", "the", "World!"]
print(" ".join(my_list))  # Output: "Hello World Welcome to the World!"
# 13. isalpha() method = returns True if all characters in the string are alphabetic, otherwise False
my_string12 = "HelloWorld"
print(my_string12.isalpha())  # Output: True
# 14. isdigit() method = returns True if all characters in the string are digits, otherwise False
my_string13 = "12345"
print(my_string13.isdigit())  # Output: True
# 15. isspace() method = returns True if all characters in the string are whitespace, otherwise False
my_string14 = "   "
print(my_string14.isspace())  # Output: True
# 16. startswith() method = returns True if the string starts with a specified prefix
my_string15 = "Hello, World!"
print(my_string15.startswith("Hello"))  # Output: True
# 17. endswith() method = returns True if the string ends with a specified suffix
my_string16 = "Hello, World!"
print(my_string16.endswith("World!"))  # Output: True
# 18. capitalize() method = returns a copy of the string with the first character capitalized and the rest lowercased
my_string17 = "hello, world!"
print(my_string17.capitalize())  # Output: "Hello, world!"
# 19. title() method = returns a copy of the string with the first character of each word capitalized
my_string18 = "hello, world! welcome to the world!"
print(my_string18.title())  # Output: "Hello, World! Welcome To The World!"
# 20. swapcase() method = returns a copy of the string with uppercase characters converted to lowercase and vice versa
my_string19 = "Hello, World!"
print(my_string19.swapcase())  # Output: "hELLO, wORLD!"
# 21. zfill() method = returns a copy of the string left filled with ASCII '0' digits to make a string of length width
my_string20 = "42"
print(my_string20.zfill(5))  # Output: "00042"
# 22. format() method = returns a formatted string using placeholders
my_string21 = "Hello, {}! Welcome to {}."
print(my_string21.format("Alice", "Wonderland"))  # Output: "Hello, Alice! Welcome to Wonderland."
# 23. f-string = returns a formatted string using f-strings (available in Python 3.6+)
name = "Alice"
place = "Wonderland"
print(f"Hello, {name}! Welcome to {place}.")  # Output: "Hello, Alice! Welcome to Wonderland."
# 24. isalnum() method = returns True if all characters in the string are alphanumeric (letters and numbers), otherwise False
my_string22 = "Hello123"
print(my_string22.isalnum())  # Output: True
# 25. islower() method = returns True if all cased characters in the string are lowercase and there is at least one cased character, otherwise False
my_string23 = "hello"
print(my_string23.islower())  # Output: True
# 26. isupper() method = returns True if all cased characters in the string are uppercase and there is at least one cased character, otherwise False
my_string24 = "HELLO"
print(my_string24.isupper())  # Output: True
# 27. isprintable() method = returns True if all characters in the string are printable or the string is empty, otherwise False
my_string25 = "Hello, World!"
print(my_string25.isprintable())  # Output: True
# 28. help(str) = displays the documentation for the str class and its methods
print(help(str))  # Output: Displays the documentation for the str class and its methods