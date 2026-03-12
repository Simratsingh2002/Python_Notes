class Employee(object):
    def __init__(self,name,id):
        self.name=name
        self.id=id
class Program(Employee):
    def __init__(self,name,id,language):
        super().__init__(name,id)       #super keyword is used to transfer the particular data from parent class.
        self.language=language
x=Employee("s","420")