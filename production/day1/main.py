#! production ready kinda code environment

def can_transfer(balance, amount, minimum, maximum):
    if amount <= 0:
        return (f"{False}: Amount cannot be less or 0.00")
    
    elif amount < minimum:
        return (f"{False}: Amount cannot be less than {minimum}")
    
    elif amount > maximum:
        return (f"{False}: Amount cannot be greater than {maximum}")

    elif balance < amount:
        return (f"{False}: Insufficient Funds, balance too low to initiate a tansfer")

    else:
        return (f"{True}: can send!")

print(can_transfer(200, 300, 50, 500))