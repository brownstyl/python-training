#file handling 
with open("exam.txt", "w", encoding="utf-8") as file:
    file.write("obi: i'm coming\n")
    file.write("my name is gabriel\n") 

try:
    with open("student.txt", "r", encoding="utf-8") as reading:
        content = reading.read()
        print(content)
except FileNotFoundError:
    print("error file not found")
