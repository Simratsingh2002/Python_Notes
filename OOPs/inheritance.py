class employee(object):
    def __init__(self,name,id):
        self.name=name
        self.id=id
    def info(self):
        print(f"emoloyee {self.id} name is {self.name}")
class manager(employee):        #here inheritance of class employee
    def showlanguage(self):
        print("basic language is python")

x=manager("simrat","420")
x.info()