# *args = allows you to padd multiple non-key arguments(turple)
# **kwargs = allows you to pass multiple keyword-arguments(dicyionary)
#            * unpacking operator

def add(*args):
          total = 0
          for arg in args:
                    total += arg
          return total
print(add(1))

def display_name(*args):
          for arg in args:
                    print(arg , end=" ")
                    
display_name("Dr.", "Spongebob", "Harold", "Squarepants", "III")

# *kwargs
def print_address(**kwargs):
          for key, value in kwargs.items():
                    print(f"{key}: {value}")


print_address(street="123 Fake St.",
                    apt = "100",
                    city = "Detroit",
                    state= "MI",
                    zip = "54321")
