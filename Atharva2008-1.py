NAME=input("enter the student name:")
USN=input("enter the student usn:")

SUBJECT1=float(input("enter the marks:"))
SUBJECT2=float(input("enter the marks:"))
SUBJECT3=float(input("enter the marks:"))

SUM=SUBJECT1+SUBJECT2+SUBJECT3
AVG=SUM/3

print("\n STUDENT DETAILS  ")

print("STUDENT NAME:",NAME)
print("USN:",USN)
print("TOTAL MARKS:",SUM)
print("AVERAGE:",AVG)