class Demo():
    value=42
    def __init__(self,pm1,pm2):
        self.no1=pm1
        self.no2=pm2

    def fun(self):
        print(f"Value of instance variables is:\n{self.no1}\n{self.no2}")
        
    def gun(self):
        print(f"Value of instance variables is:\n{self.no1}\n{self.no2}")


obj1=Demo(11,21)
#Demo(obj1,11,21)
obj2=Demo(51,101)

obj1.fun() #Demo.fun(obj1)
obj2.fun()
obj1.gun()
obj2.gun()
