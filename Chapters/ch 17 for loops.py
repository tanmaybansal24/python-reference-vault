# for loops = execute a block of code a fixed number of times
#             You can iterate over a range, string, sequence, etc.

for x in range(1, 11):
          print(x)

for y in reversed(range(1, 3)):
          print(y) 
print("Happy New Year!")
for z in range(1, 11, 2):
          print(z)
credit_card = "1234-5678-9012-3456"
for x in credit_card:
          print(x)
for x in range(1, 21):
          if x == 13:
                    continue#/break(just to stop at 13) # skip the rest of the code in the loop for this iteration
          else:
                    print(x)