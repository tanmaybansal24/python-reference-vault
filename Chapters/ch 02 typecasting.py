# Typecasting = Converting one data type into another data type.
# In Python, we can convert data types using built-in functions like int(), float(), str(), etc.
name = "John"
age = "25"  # age is a string here
# Convert age from string to integer
age = int(age)  
# Now we can perform arithmetic operations
next_year_age = age + 1
gpa = 3.5
# Convert gpa from float to string for concatenation
gpa_str = str(gpa)
print(f"Hello {name}, next year you will be {next_year_age} years old and your GPA is {gpa_str}.")
is_true = True
# Convert boolean to string
is_true_str = str(is_true)
print(f"Is it true? {is_true_str}.")