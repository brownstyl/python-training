def even_odd(user_input):
    if user_input <= 0:
        return f"{user_input} is not valid... only numbers from 1 applies."
    elif isinstance(user_input, str):
        return f"{[user_input]} results to be a string please use an int."
    elif user_input % 2 == 0:
        return f"congratulations!! {user_input} is an even number,"
    else:
        return f"Oops!! {user_input} is an Odd number!."

def main():
    while True:
        req = int(input("enter a number starting from 1-infinity: "))
        validate = even_odd(req)
        print(validate)

main()