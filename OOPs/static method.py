class Math(object):
    def __init__(self,num):
        self.num=num
    def addnum(self,n):
        self.num=self.num+n
    #this method can be used even without referring to class, its just if we will give this
    #class to someone we want this method also to get transfeered thats why we include it in classs
    #STATIC METHOD CANT BE OVERWRITTEN
    @staticmethod
    def add(a,b):   #we dont need to use self over here
        return a+b
a=Math(5)
print(a.num)
a.addnum(6)
print(a.num)

print(a.add(2,2))
print(Math.add(4,4))     #two ways to call this function

