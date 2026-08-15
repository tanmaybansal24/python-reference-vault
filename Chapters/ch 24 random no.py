import random
number = random.randint(1, 20)
print(number)
# With variable assign you can use random
low = 1
high = 100
num = random.radint(low, high)
print(num)
# random float no.
float = random.random()
print(float)
# choice method choose randomly from given option
options = ("rock","paper","scissors")
option = random.choice(options)
print(option)
# shuffle can used for cards
cards = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
random.shuffle(cards)
print(cards)