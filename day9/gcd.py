def gcd(a, b):
    if a < b:
        limit = a
    else:
        limit = b
    highest_common_divisor = 1

    for i in range(1, limit + 1):
        if a % i == 0 and b % i == 0:
            highest_common_divisor = i

    return highest_common_divisor
   

print(gcd(8, 12))
