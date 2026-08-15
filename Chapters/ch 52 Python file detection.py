# Python file detection

import os

file_path = "Chapters\\abc.txt"

if os.path.exists(file_path):
          print("That is a file")
elif os.path.isdir(file_path):
          print("There is a directory")
else:
          print("That location doesn't exist")