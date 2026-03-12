class Employee(object):
    companyName="Apple"    #class variable
    number_of_employees=0
    def __init__(self,name):
        self.name=name     #instance vatriable
        self.raise_Amount=1
        Employee.number_of_employees +=1     #it will be increased by one wheneverr it gets called,dont put self.numberof empl
        #as self will change when variable changed to emp2
    def details(self):
        print(f"{self.name} in company {self.companyName} has {self.raise_Amount}  and they have "
              f"{self.number_of_employees} employees")

emp1=Employee("Simrat")
emp1.details()
emp2=Employee("Harry")
emp2.raise_Amount=2     #now as we changed its instance variable it will be called first ,
#like in emp1 we did not have any instance variable for company name so then it further looked for class variable.
emp2.companyName="apple india"
emp2.details()