class person:
    name="Harry"                              #these are default values and can be modified later.
    occupation="Engineer"
    networth=20
    def info(self):      #self means vo object jiske liye ye method calll hora h ,like we called for simrat and xyz.
        print(f"{self.name} is a {self.occupation} and {self.networth}")     #here self.netorth will remain
        #these functions are methods.
a=person()
a.name="Simrat"                       #we can also change
a.occupation="Doctor"                    # a is object

b=person()
b.name="xyz"                       #if we do not denote every
b.occupation="Cricketer"
# here self.netorth will remain 20 as we havent denoted or changed it.its default will be used,.
a.info()
b.info()

