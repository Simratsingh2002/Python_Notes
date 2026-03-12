class myclass:
    def __init__(self,value):
        self._value=value
    def show(self):
        print(f"value is {self._value}")

    @property             #@property lgane se vo method property bnjata h     #getter
    def ten_value(self):
        return 10*self._value

    @ten_value.setter         #method ka name.setter lgake it becomes setter ,ye value ko set krta h
    def ten_value(self,new_value):
        self._value=new_value/10

#if there is a modification in method outside the class then setter is setting the value first and getter will give the value
obj=myclass(10)
obj.ten_value=67
print(obj.ten_value)
obj.show()