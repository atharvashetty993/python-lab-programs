
students = {
    "1MS23CS001": "Aarav Sharma",
    "1MS23CS002": "Diya Nair",
    "1MS23CS003": "Rohan Verma"
}
print("Initial Student Dictionary:", students)


print("After Adding 1MS23CS004:", students)


students["1MS23CS002"] = "Diya Krishnan"


print("Student with USN 1MS23CS001:", students.get("1MS23CS001"))


removed_student = students.pop("1MS23CS003")
print(f"Removed {removed_student}. Remaining:", students)

print("\nFinal Student Records:")
for usn, name in students.items():
    print(f"USN: {usn} -> Name: {name}")
