x=10                #global variable
def fun():
    global x    #global keyword being used to access the global variable not the one in function
    x=4
    y=5        #local variable
    print(y)
fun()
print(x)         #print x being run after fun() has been run 