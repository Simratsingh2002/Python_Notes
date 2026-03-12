class Employee(object):
    def __init__(self,fname,lname):
        self.fname=fname
        self.lname=lname

    def explain(self):
        return f"This employee is {self.fname} {self.lname}"

    @property
    def  email(self):
        if self.fname==None or self.lname==None:
            return "Email is not  valid"
        return f"{self.fname}.{self.lname}@gmail.com"

    @email.setter      #first we write what input we will take to change as we will change email
    def email(self,string):
        print("Settting now...")
        names=string.split("@")[0]
        self.fname=names.split(".")[0]
        self.lname=names.split(".")[1]

    @email.deleter              #decorator for deleting attribute
    def email(self):
        self.fname=None
        self.lname=None

ssbhatia=Employee("ss","bhatia")
print(ssbhatia.explain())
print(ssbhatia.email)
ssbhatia.fname="xyz"
print(ssbhatia.email)
ssbhatia.email="abc.cba@gmail.com"            #now this went into setter and modified value
print(ssbhatia.fname)
del ssbhatia.email      #we cant delete an attribute directly









"""ssbhatia.fname="xyz"
print(ssbhatia.email())   #now this answer will be same , this happened coz during object  creation we name fname as ss"""

