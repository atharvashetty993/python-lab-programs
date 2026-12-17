m1=float(input("enter the marks of subject 1 out of 100:"))
m2=float(input("enter the marks of subject 2 out of 100:"))
m3=float(input("enter the marks of subject 3 out of 100:"))
m4=float(input("enter the marks of subject 4 out of 100:"))

t=m1+m2+m3+m4
a=t/4

print(f"total marks of the all subject is:{t}")
print(f"the average marks of the student is:{a}") 

if(a>=75):
    print(f"congratulation you got a grade A with averaeg of {a}")
    
elif(60<=a>75):
    print(f"congratulation you got a grade B with averaeg of {a}")
    
elif(50<=a>60):
    print(f"congratulation you got a grade C with averaeg of {a}")
    
elif(40<=a>50):
    print(f"congratulation you got a grade D with averaeg of {a}")
    
else:
    print(f"you got the avaerge of {a} study hard")