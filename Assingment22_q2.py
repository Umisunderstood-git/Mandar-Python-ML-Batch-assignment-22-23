class Circle():
    pi=3.14
    def __init__(self):
        self.radius=0
        self.circum=0
        self.area=0
    
    def accept(self,radius):
        self.radius=radius

    def Calculatearea(self):
        self.area=Circle.pi*(self.radius*self.radius)
    
    def CalculateCircum(self):
        self.circum=2*Circle.pi*self.radius


    def display(self):
        print(f"Radius of circle is {self.radius}\nArea of circle is {self.area}\nCircumference of circle is {self.circum}")



obj1=Circle()
obj1.accept(5) #Circle.accept(obj1)
obj1.Calculatearea() #Circle.Calculatearea(obj1)
obj1.CalculateCircum()#Circle.CalculateCircum(obj1)
obj1.display() #Circle.display(obj1)