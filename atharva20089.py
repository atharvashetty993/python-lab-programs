while True:
    print("\n*****MENU*****")
    print("1 check the number is even or odd")
    print("2 largest of 3 number")
    print("3 multiplication table of number")
    print("4 all prime numbers in given range")
    print("5 exiting the program")
    
    ch=int(input("enter your choice"))
    
    if(ch==1):
        n=float(input("enter the number"))
        if(n%2==0):
            print(f"the number {n} is even")
        else:
            print(f"the number {n} is odd")
            
    elif(ch==2):
        a=int(input("enter the value of a"))
        b=int(input("enter the value of b"))
        c=int(input("enter the value of c"))
        if(a>b & a>c):
            print(f"the number {a} is greater than {b} and {c}")
        elif(b>a & b>c):
            print(f"the number {b} is greater than {a} and {c}")
        else:
            print(f"the number {c} is greater than {a} and {b}")
    elif(ch==3):
        num=float(input("enter the number"))
        mult=1
        for i in range(1,11):
                mult=num*1
        print(f"{num} x {i} = {num*i}")
            
    elif(ch==4):
        s=int(input("enter the starting number"))
        e=int(input("enter the ending number"))
        for num in range(s,e+1):
            for i in range(2,num):
                num%i==0
                break
            else:
                print(num)
    else:
        print("exiting the program")