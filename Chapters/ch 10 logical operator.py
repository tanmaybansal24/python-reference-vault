# Logical Operators = evaluate multiple conditions at once (and, or, not)
                    # or = True if at least one condition is true
                    # and = True if all conditions are true
                    # not = True if the condition is false(invert the condition)

# or operator
temp = 20
is_raining = False
if temp > 35 or temp <0 or is_raining:
          print("The temp is cancelled")
else:
          print("The outdoor event is still scheduled")
          
# and operator
temp1 = 20
is_sunny = True
if temp1 >= 28 and is_sunny:
          print("It is Hot outside")
          print("It is Sunny")
elif temp1 <= 0 and is_sunny:
          print("It is cold inside")
          print("It is sunny")
elif 28 > temp1 > 0 and is_sunny:
          print("It is warm outside")
          print("it is sunny")
          
# not operator
temp2 = 20
is_sunny = True
if temp2 >= 28 and not is_sunny:
          print("It is Hot outside")
          print("It is Sunny")
elif temp2 <= 0 and not is_sunny:
          print("It is cold inside")
          print("It is sunny")
elif 28 > temp2 > 0 and not is_sunny:
          print("It is warm outside")
          print("it is sunny")
is_sunny = False
if temp >= 28 and  not is_sunny:
          print("It is Hot outside")
          print("It is cloudy")
elif temp <= 0 and not is_sunny:
          print("It is cold inside")
          print("It is cloudy")
elif 28 > temp > 0 and not is_sunny:
          print("It is warm outside")
          print("it is cloudy")