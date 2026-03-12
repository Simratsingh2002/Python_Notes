class Employee(object):
    def __init__(self):
        self.__name= "Simrat"   #naming variable with __before makes it private
a=Employee()
#print(a.__name)      #private variable cant be accessed directly ,they need a different approach to be accessed
print(a._Employee__name)  #_ and class name then variable name with double __ helps to access private variables
print(dir(a))  #method dir helps to show all the methods which can be run in variable a.

"""there is no convept of public ,privte methods in python , we use _(in front of variable) to denote its private 
variable its just a convention method(it means hamne isse private maan liya , such as self._name), it can be accessed
directly  by python its just """