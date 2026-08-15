# Python reading files (.txt, .json, .csv)
# Python txt file
file_path = "C:/Users/hp/Desktop/output.txt"

try:
          with open(file_path, "r") as file:
                    content = file.read()
                    print(content)
except FileNotFoundError:
          print("That file was not found")
except PermissionError:
          print("You do not have permission to rea that file")
          
# Python json file
import json

file_path = "C:/Users/hp/Desktop/output.json"

try:
          with open(file_path, "r") as file:
                    content = json.load(file)
                    print(content)
except FileNotFoundError:
          print("The file was not found")
except PermissionError:
          print("You do not have permission to read that file")
          
# python csv file
import csv

file_path = "C:\\Users\\hp\\Desktop\\output.csv"

try:
          with open(file_path, "r") as file:
                    content = csv.reader(file)
                    for line in content:
                              print(line)
except FileNotFoundError:
          print("That file was not found")
except PermissionError:
          print("You do not have permission to read that file")