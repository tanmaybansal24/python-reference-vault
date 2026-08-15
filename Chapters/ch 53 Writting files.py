# Python writting files (.txt, .json, .csv)
# For writting and saving the files of txt
txt_data = "I like pizza!"

file_path = "C:/Users/hp/Desktop/output.txt"

try:
          with open(file_path, "w") as file:
                    file.write("\n" + txt_data)
          print(f"txt file '{file_path}' was created")
except FileExistsError:
          print("That file already exists!")
          
# For writting and saving the files of txt
employees = ["Eugene", "Squidward", "Spongebob", "Patrick"]

file_path = "C:/Users/hp/Desktop/employees.txt"

try:
          with open(file_path, "w") as file:
                    for employee in employees:
                              file.write(employee + "\n")
                    print(f"txt file '{file_path}' was created")
                    
except FileExistsError:
          print("That file is already exists!")

# For writting and saving the files of json          
import json

employee = {
          "name": "Spongebob",
          "age": 30,
          "job": "cook"
}

file_path = "C:/Users/hp/Desktop/output.json"

try:
          with open(file_path, "w") as file:
                    json.dump(employee, file, indent=4)
                    print(f"json file '{file_path}' was created")
except FileExistsError:
          print("That file already exists!")
          

# For writting and saving the files of csv
import csv

employees = [["Name", "Age", "Job"],
          ["Spongebob", 30, "Cook"],
          ["Patrick", 37, "Unemployed"],
          ["Sandy", 27, "Scientist"]]

file_path = "C:/Users/hp/Desktop/output.csv"

try:
          with open(file_path, "w") as file:
                    writer = csv.writer(file)
                    for row in employees:
                              writer.writerow(row)
                    print(f"csv file '{file_path}' was created")
except FileExistsError:
          print("That file already exists!")