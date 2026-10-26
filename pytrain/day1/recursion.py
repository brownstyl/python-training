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

print("=================reversing a string using recursive method===================")

def reverse_string(text):
    if len(text) <= 1:
        return text
    else:
        return reverse_string(text[1:]) + text[0]

print(reverse_string("hello"))

print("==============sum a list using recursive backtracking=============")

def sum_list(numbers):
    if len(numbers) == 0 :
        return 0
    else:
        return numbers[0] + sum_list(numbers[1:])

print(sum_list([1,2,3,4]))

print("================fibonancci using recursion==================")

def fibonacci(n):
    if n <= 1:
        return n
    else:
        return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(6))

def fib2(n):
    step1 = 0
    step2 = 1

    for _ in range(0, n):
        temp = (step2, step1+step2)
        step1 = temp[0]
        step2 = temp[1]
    return step1

print(fib2(5))

def rev_string(word):
    string_to_reverse = ""
    for char in word:
        string_to_reverse = char + string_to_reverse
    return string_to_reverse

print(rev_string("apple"))

print("=====================implementing two pointer method in reversing string===================")

def reverse_pointer_method(word):
    #convert the str to list
    char = list(word)

    #declare your pointer, one at the front and another at the back
    left = 0
    right = len(char)-1

    while left < right:
        char[left], char[right] = char[right], char[left]
        left += 1
        right -= 1
    return "".join(char)

print(reverse_pointer_method("browen"))

print("=====================censored text banned word================")

def censor_words(text, banned_word):
   word = text.split(banned_word)
   return "***".join(word)

print(censor_words("[my, pussy, is, big]", "pussy"))

a = [1, 2, 3]
b = a
b += [4]
print(id(a), id(b))
print(a)