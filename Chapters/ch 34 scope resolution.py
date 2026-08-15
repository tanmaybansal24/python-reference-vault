# variable scope = where a variable is invisible and accessible
# scope resolution = (LEGB) Local -> Enclosed -> Global -> Built-in

#----- local ------
def fun1():
          x = 1
          print(x)
          
def fun2():
          x = 2
          print(x)
          
fun1()
fun2()
#------ enclosed -----
def funct1():
          x = 1
          
          def funct2():
                    print(x)
          funct2()
funct1()
#------ global ------
def func1():
          print(x)
def func2():
          print(x)
x = 3
func1()
func2()
#-------- Built-in -----
from math import e
def functi1():
          print(e)
functi1()