x2=float(input("Enter the value of x2 :"))
y2=float(input("Enter the value of y2 :"))
x1=float(input("Enter the value of x1 :"))
y1=float(input("Enter the value of y1 :"))

Dist=(((x2-x1)**2+(y2-y1)**2)**0.5)

print("The distanc between point "+str(x1)+","+str(y1)+" and "+str(x2)+","+str(y2)+" is :",Dist)