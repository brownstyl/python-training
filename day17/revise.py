
__counter = 0

def add1(the_list):
    global __counter
    __counter += 1
    total = 0
    for i in the_list:
        total += i
    return total

def prod1(the_list):
    global __counter
    __counter += 1
    total = 1
    for i in the_list:
        total *= i
    return total

if __name__ == "__main__":
    print("i'm going to run these functions that i have in store for you as you have called me because that's what i have to offer.")
    the_list = [x + 1 for x in range(5)]
    print(add1(the_list) == 15)
    print(prod1(the_list) == 120)