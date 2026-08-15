# String Indexing
# In Python, strings are indexed starting from 0.
# The first character of a string is at index 0.
# The last character of a string is at index -1.
# accessing characters in a string can be done using square brackets [] and the index of the character.
#              [start : end : step]
credit_number = "1234-5678-9012-3456"
print(credit_number[0])  # Output: "1"
print(credit_number[:4])  # Output: "1234"
print(credit_number[5:9])  # Output: "5678"
print(credit_number[-1])  # Output: "6"
print(credit_number[::3])  # Output: "13579"
print(credit_number[::-1])  # Output: "6543-2109-8765-4321"
