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

# print("========binary reading=========")
# with open("image.png", "rb") as image:
#     data = image.read()
#     print(data)

# print("================ to writing binary file===============")
# with open("image.png","ab") as img:
#     img.write(b"ABC")


#sorting from a dictionary
print('================sorting from dictionary=============')
books = [
    {
        "id":"001",
        "title": "python",
        "price": 2000,
    },

    {

        "id":"002",
        "title": "go-lang",
        "price": 5000,
    },

    {

        "id":"003",
        "title": "c++",
        "price": 10000,
    }
]

for values in books:
    retrieve_id = values['id']
    their_price = values['price']
    
    if retrieve_id == '001':
        print(retrieve_id)
        print('froma price:', their_price)
        their_price = 40300
        print('current price', their_price)

print('=========fixing to each othert to avoid double or same team pairing with each other======')

teams = ["chelsea", "bacca", "MTD", "Arsenal"]
N = len(teams)

for i in range(0, N):
    for j in range(i + 1, N):
        print(teams[i] +"-"+ teams[j])

print('========= a function that only accepts positive integers======')

def positive_ints(num):
    if not isinstance(num, int) or type(num) is bool or num < 0 :
        return f"Oops [{num}] you enter needs to be a (positive int from 0-any num) not {num}"
    else:
        return num

print(positive_ints(False))

