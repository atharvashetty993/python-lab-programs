
filename = "user_notes.txt"


initial_text = input("Enter initial text to write to the file: ")
with open(filename, "w", encoding="utf-8") as file:
    file.write(initial_text + "\n")


append_text = input("Enter additional text to append to the file: ")
with open(filename, "a", encoding="utf-8") as file:
    file.write(append_text + "\n")


with open(filename, "r", encoding="utf-8") as file:
    content = file.read()

lines = content.splitlines()
words = content.split()
char_count = len(content)

print("\n--- File Content ---")
print(content.strip())

print("\n--- File Statistics ---")
print(f"Total Lines      : {len(lines)}")
print(f"Total Words      : {len(words)}")
print(f"Total Characters : {char_count}")
