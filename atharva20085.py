Student_Name=str(input("Enter the student name: "))
Department=str(input("Enter the department: "))

uc=Student_Name.upper()
lc=Student_Name.lower()
len=len(Student_Name)
Co=str(Student_Name) + str(Department)

print("Student name in upper case is: ",uc)
print("Student name in lower case is: ",lc)
print("length of student name is: ",len)
print("concatenation of "+str(Student_Name)+" and "+str(Department)+" is: ",Co)
print("Engineering word in Department": ," Engineering" in "Department")