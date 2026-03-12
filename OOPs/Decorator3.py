"""Decorator is a function that takes another function as an argument and returns a new function
that modifies the behavior of the original function."""
def greet(fx):        #here greet is a decorator
    def modified_function(*args,**kwargs):
        print("Good Morning")
        fx(*args,**kwargs)
        print("Thanx for using this function")
    return modified_function

@greet       #this was one way to call greet function,we use @ above the function we want to apply greet.
def hello():
    print("hello")
hello()

def add(a,b):
    print(a+b)
greet(add)(2,2)       #or we can call greet like this

