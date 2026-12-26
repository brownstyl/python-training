def add_it_up(number):
    if number < 0:
        return 0
    temp = 0
    total = 0

    for num in range(0, number):
        temp = num
        total += temp
    return total

print(add_it_up(10))

def caesar_cipher(word, increase):
    result = ""
    for letter in word:
        byte_level = ord(letter)

        result += chr(byte_level + increase)

    return result

print(caesar_cipher("gdkkn vnqkc", 1))