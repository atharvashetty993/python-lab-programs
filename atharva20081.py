Num1=int(input("Enter the integer value: "))
Num2=float(input("Enter the flooat value: "))
Txt=str(input("Enter the string: "))
Bool_value=bool(input("Enter Boolean value: "))

sum=Num1+Num2
sub=Num1-Num2
a=len(Txt)
b=Bool_value>0

print("Addition of "+str(Num1)+"and"+str(Num2)+"is:",sum,type(sum))
print("Subtraction of "+str(Num1)+"and"+str(Num2)+"is:",sub,type(sub))
print("number of character in "+str(Txt)+"is: ",a,type(a))
print("The Boolean value of "+str(Bool_value)+" is:",b,type(b))
