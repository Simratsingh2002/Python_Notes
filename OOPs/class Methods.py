class Employee(object):
    company="Apple"
    def __init__(self,name):
        self.name=name
    def show(self):
        print(f"{self.name} works for {self.company}")

    def changecompany(self,newname):
        self.company=newname

    @classmethod      #use to modify class  (default)
    #whenever we use classmethod, by default first argument is always class not instance
    def changecompanyname(cls,newname):       #now this would take cls as first argument
        cls.company=newname         #now this would change the class variable

e1=Employee("Harry")
e1.show()
e1.changecompany("Tesla")        #here self would refer to the object
e1.show()  #now company name  would just change for e1.
print(Employee.company)   #output will be apple
#so now we will introduce classmethod
e1.changecompanyname("Nike")
e1.show()
print(Employee.company)