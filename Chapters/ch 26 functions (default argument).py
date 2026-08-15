# default arguments = A default way for certains parameters
#                     default is used when that argument is omitted
#                     make your functions more flexible, reduces # of arguments
#                     1. positional, 2. default, 3. keyboard, 4. arbitary

def net_price(list_price, discount=0, tax=0.05):
          return list_price * (1 - discount) * (1 + tax)

# print(net_price(500))
# print(net_price(500, 0.1))
print(net_price(500, 0.1, 0))
