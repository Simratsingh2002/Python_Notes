class Employee(object):
    def __init__(self,name,age):
        self.name=name
        self.age=age

    @classmethod
    def fromstr(cls,str):    #will change class giving input format
        return cls(str.split("_")[0],str.split("_")[1])
e1=Employee("Simrat",20)
print(e1.name,e1.age)
#but if we give input in another format , we can modify it in class itself.
string="Simrat_20"  #if we expect this kind of format then
e2=Employee.fromstr(string)
print(e2.name,e2.age)