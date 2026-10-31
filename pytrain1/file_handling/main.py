#file handling 
with open("exam.txt", "w", encoding="utf-8") as file:
    file.write("obi: i'm coming\n")
    file.write("my name is gabriel\n") 

try:
    with open("exam.txt", "r", encoding="utf-8") as reading:
        content = reading.read()
        print(content)
except FileNotFoundError:
    print("error file not found")

print("=====reading file using readline()")
with open("exam.txt", "r", encoding="utf-8") as file_reading:
    first_line = file_reading.readline()
    second_line = file_reading.readline()

    print(first_line)
    print(second_line)

