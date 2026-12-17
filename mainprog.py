def factorial(n):
    fact=1
    for i in range(1,n+1):
        fact*=i
    return fact
num=int(input("enter the number"))
print('factorial=',factorial(num))

def simpleintrest(s):
    p=float(input("enter the principle amount"))
    t=float(input("enter the time period "))
    r=float(input("enter the rate of intrest"))
    
    si=p*t*r/100
    print(f"simple intrest of the amount{p} with time {t} and rate of intrst {r} is: ",si)
    
    
