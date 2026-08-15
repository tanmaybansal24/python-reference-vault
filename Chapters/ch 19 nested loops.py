# nested loops = A loop within another loop(outer,inner)
## outer loop = The loop that is on the outside             
          ## inner loop = The loop that is on the inside
rows = int(input("Enter the number of rows: "))
columns = int(input("Enter the number of columns: "))
symbol = input("Enter a symbol to use: ")

for x in range(rows):
          for y in range(columns):
                    print(symbol, end="")
          print()