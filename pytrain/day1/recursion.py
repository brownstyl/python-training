#write a recursive function that counts down to zero

def countdown(n):
    if n <= 0:
        print("you just hit the limit!!")
        return
    else:
        print(n)
        countdown(n-1)

countdown(5)
print("===============factorial using recursion method============")
#solving factorial using recursion method
def factorial(n):
    initial = n
    if n == 1 or n == 0:
        return 1
    else:
        return f" the factorial of {initial} is [{n * factorial(n-1)}]"

print(factorial(4))