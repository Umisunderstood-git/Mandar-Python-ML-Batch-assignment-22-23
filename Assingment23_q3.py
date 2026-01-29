class number():
    def __init__(self,number):
        self.value=number


    def chkPrime(self):
        for i in range(2,self.value):
            exp=True
            if self.value%i==0:
                exp=False
                break
            else: 
                continue
        if exp==True:
            return "Prime"
        else:
            return "Not Prime"

    def CheckPerfect(self):
        sum=0
        for i in range(1,self.value):
            if self.value%i==0:
                sum=sum+i
        if sum==self.value:
            return "Perfect"
        else:
            return "Not a perfect number"

    def Factors(self):
        list1=[]
        for i in range(2,self.value):
            if self.value%i==0:
                list1.append(i)
        return list1
    
    def sumFactors(self):
        sum=0
        for i in range(2,self.value):
            if self.value%i==0:
                sum=sum+i
        return sum


obj1=number(28) #number(obj1,28)
obj2=number(17)
obj3=number(50)

a=obj1.CheckPerfect()
print(f"{obj1.value} is {a}")

Factors=obj3.Factors()
print(f"Factors of {obj3.value} is {Factors}")

n=obj2.chkPrime() #
print(f"{obj2.value} is {n}")