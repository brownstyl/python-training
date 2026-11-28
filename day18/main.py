from pathlib import Path


sample_file = Path(__file__).parent / "sample.txt"

# "r" opens a file for reading. The with statement closes it when the block ends.
with open(sample_file, "r", encoding="utf-8") as file:
    contents = file.read()

print("Read the whole file:")
print(contents)

# Open the file again to read just its first line.
with open(sample_file, "r", encoding="utf-8") as file:
    first_line = file.readline()

print("Read one line:")
print(first_line.rstrip())

# A file can also be read one line at a time.
print("Read each line:")
with open(sample_file, "r", encoding="utf-8") as file:
    for line in file:
        print(line.rstrip())

# Other common modes are "w" to write (overwriting existing contents)
# and "a" to append to the end of a file.
