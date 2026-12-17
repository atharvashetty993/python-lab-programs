
filename = "user_notes.txt"


with open(filename, "a+", encoding="utf-8") as f:
    f.seek(0)
    if not f.read():
        f.write("First line of Python file handling.\nSecond line of text.\nThird line for testing.\n")

print("--- 1. Using read() ---")
with open(filename, "r", encoding="utf-8") as file:
    full_text = file.read()
    print(full_text.strip())


print("\n--- 2. Using readline() ---")
with open(filename, "r", encoding="utf-8") as file:
    line_num = 1
    while True:
        line = file.readline()
        if not line:
            break
        print(f"Line {line_num}: {line.strip()}")
        line_num += 1


print("\n--- 3. Using readlines() with Line Numbers ---")
with open(filename, "r", encoding="utf-8") as file:
    lines_list = file.readlines()
    for index, line in enumerate(lines_list, start=1):
        print(f"Line {index}: {line.strip()}")
