
import os

source_file = "user_notes.txt"
destination_file = "user_notes_copy.txt"


if not os.path.exists(source_file):
    with open(source_file, "w", encoding="utf-8") as f:
        f.write("Sample content for copying and verification.\nLine 2 of sample file.\n")


with open(source_file, "r", encoding="utf-8") as src:
    data = src.read()

with open(destination_file, "w", encoding="utf-8") as dest:
    dest.write(data)

with open(source_file, "r", encoding="utf-8") as f1, open(destination_file, "r", encoding="utf-8") as f2:
    is_identical = (f1.read() == f2.read())


source_size = os.path.getsize(source_file)
dest_size = os.path.getsize(destination_file)

print("--- Copy & Verification Results ---")
print(f"Files are identical : {is_identical}")
print(f"Source File ({source_file}) Size      : {source_size} bytes")
print(f"Destination File ({destination_file}) Size : {dest_size} bytes")
