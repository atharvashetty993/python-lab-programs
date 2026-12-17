
fruits = ["Apple", "Banana", "Cherry", "Mango"]
print("Initial List:", fruits)


fruits.append("Orange")          # Add to end
fruits.insert(1, "Grapes")       # Insert at index 1
print("After Adding:", fruits)

fruits[2] = "Blueberry"
print("After Updating Index 2:", fruits)


fruits.remove("Cherry")          # Remove by value
popped_item = fruits.pop()       # Remove last item
print("After Removing:", fruits, "| Popped:", popped_item)


fruits.sort()
print("Sorted List:", fruits)
print("First Two Elements (Slice):", fruits[:2])
