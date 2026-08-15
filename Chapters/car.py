# Attributes are variables that an object has
class Car:
          def __init__(self, model, year, color, for_sale):
                    self.model = model
                    self.year = year
                    self.color = color
                    self.for_sale = for_sale
                    
# Methods are the function that object they define what the object can perform
          def drive(self):
                    print(f"You drive the {self.color} {self.model}")
          
          def stop(self):
                    print(f"You stop the {self.color} {self.model}")
                    
          def describe(self):
                    print(f"{self.year} {self.color} {self.model}")