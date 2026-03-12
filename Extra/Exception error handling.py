"""We use this to run` the program even after the error happens and tell what kind of error happemned

"""
print("Lets start")
try:                  #trying this first if there occurs error then code stops and goes to except to see what kind error.
    x=int(input("tell a number: "))
    a=[6,3,5]
    print(a[x])
except ValueError:
    print("the number is not integer")
except IndexError:
    print("this is out of index")
#except Exception as e:         #this itself gives the error.
#    print(e)
finally:            #finally is used to excecute things ,vo hokr hi rhega execute no matter what ,it is used in functions
    print("i am always executedd")                       #as print wont run after return function in function,but finally will
                                                        #execute.

