def factorial(n):
    fact=1
    for i in range (1,n+1):
        fact=fact*i
        return fact
    num=int(input("enter the number :"))
    result=factorial(num)
    print(f"factorial of {num} is : {result}")
    
def simple_interest(p,t,r):
    si=(p*t*r)/100
    return si
p=float(input("enter the principle amount:"))
t=float(input("enter the time:"))
r=float(input("enter rate of intreset:"))
result=simple_interest(p,t,r)
print(f"simple interest is : {result}")

square=lambda num:num*num
num=int(input("enter the numbers:"))
print(f"square of {num} is :{square}")



import mymath
a=int(input("enter the first number:"))
b=int(input("enter the secound number:"))
print(f"addition of {a} and {b} is:{mymath.add(a,b)} ")
print(f"multiplication of {a} and {b} is:{mymath.mul(a,b)} ")
print(f"substarction of {a} and {b} is:{mymath.sub(a,b)} ")
print(f"division of {a} and {b} is:{mymath.div(a,b)} ")