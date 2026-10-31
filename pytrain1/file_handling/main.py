#file handling 
with open("exam.txt", "w", encoding="utf-8") as file:
    file.write("ABCDE")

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

print("=============using tell() function and  seek() ===================")

with open("exam.txt", "r") as checking:
    print(checking.tell())
    print(checking.read(2))

    print(checking.tell())
    print(checking.seek(0))

    print(checking.tell())

print("========binary reading=========")
with open("images.png", "rb") as image:
    data = image.read()
    print(data)

# print("================ to writing binary file===============")
# with open("images.png","wb") as img:
#     img.write(b"ABC")

