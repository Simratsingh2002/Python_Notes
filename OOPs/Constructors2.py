"""A constructor is a unique function that gets called automatically when an object of a class is created.
Its main purpose is to assign values to data members of that class."""
class person:
    def __init__(self,n,o):    #its a constructor,beacuse of this we dont need to give default values in class.
        print("Hey im executed")
        self.name=n
        self.occupation=o

    def info(self):
        print(f"{self.name} is a {self.occupation}")

a=person("Harry","doc")      #whenever we create an object __init__ will always be executed.
"""__init__ is asking for 3 arguments to be passed ,but we have written only two as self is done automatically
as we create an object"""
a.info()
#attributes in constructor cant be changed simply by denoting it outside class. like self.name ="xyz" outside class aint
#possible
