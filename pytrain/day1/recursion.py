#write a recursive function that counts down to zero

def countdown(n):
    if n <= 0:
        print("you successfully hit the end of the file, return back successfully")
        return
    else:
        print(n)
        countdown(n-1)

countdown(5)

print("===============factorial using recursion method============")
#solving factorial using recursion method

def factorial(n):
    if n == 1 or n == 0:
        return 1
    else:
        return n * factorial(n-1)

print(factorial(4))

print("=================reversing a string usig recursive method===================")

def reverse_string(text):
    if len(text) <= 1:
        return text
    else:
        return reverse_string(text[1:]) + text[0]

print(reverse_string("hello"))

print("==============sum a list using recursive backtracking=============")

def sum_list(numbers):
    