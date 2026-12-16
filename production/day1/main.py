#! production ready kinda code environment

def can_transfer(balance, amount, minimum, maximum):
    if amount <= 0:
        return (False, "Amount cannot be less or 0.00")
    
    elif amount < minimum:
        return (False, f"Amount cannot be less than {minimum}")
    
    elif amount > maximum:
        return (False, f"Amount cannot be greater than {maximum}")

    elif balance < amount:
        return (False, "Insufficient funds, balance too low to initiate a transfer")

    else:
        return (True, "Can send!")

print(can_transfer(200, 300, 50, 500))