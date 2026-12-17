
names = ("Aarav", "Diya", "Rohan", "Ananya", "Diya")
print("Names Tuple:", names)

# 1. Accessing elements
print("First Name:", names[0])
print("Last Name:", names[-1])


print("Count of 'Diya':", names.count("Diya"))
print("Index of 'Rohan':", names.index("Rohan"))


more_names = names + ("Vikram", "Sneha")
print("Combined Tuple:", more_names)


first, second, third, *rest = more_names
print(f"Unpacked: 1st={first}, 2nd={second}, 3rd={third}")
