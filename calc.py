class Calc:
    def add(self,a,b):
        return a+b
    def sub(self,a,b):
        return a-b
    def mul(self,a,b):
        return a*b
    def div(self,a,b):
        return a/b
    
c = Calc()

a = int(input("Enter 1st number : "))
b =  int(input("Enter 2nd number : "))
x = input("Enter + , - , * , /  : ")

if  x=="+" :
    print("sum of ",a," and ",b ,"is :" ,c.add(a,b))
elif x=="-" :
    print("sub of ",a," and ",b ,"is :" ,c.sub(a,b))
elif x=="*":
    print("mul of ",a," and ",b ,"is :" ,c.mul(a,b))
elif x=="/" :
    print("division of ",a," and ",b ,"is :" ,c.div(a,b))
else:
    print("invalid input try again")
    