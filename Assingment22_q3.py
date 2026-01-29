class arithematic():
    def __init__(self):
        self.value1=0
        self.value2=0

    def getValue(self,pm1,pm2):
        self.value1=pm1
        self.value2=pm2
    
    def add(self):
        return self.value1+self.value2
    def substract(self):
        return self.value1-self.value2
    def multiply(self):
        return self.value1*self.value2
    
    
obj1=arithematic()

obj1.getValue(50,25)
add=obj1.add()
substract=obj1.substract()
multiply=obj1.multiply()

print(f"addition:{add}\nsubstraction: {substract}\nmultiply: {multiply}")