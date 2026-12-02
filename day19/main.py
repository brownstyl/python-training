"""Day 19: Converting strings and values in Python."""

import json


def main() -> None:
    # Convert values to display text.
    for value in (42, 3.14, True, None):
        print(f"{value!r} -> {str(value)!r}")

    # Parse numeric strings; invalid input raises ValueError.
    age = int("25")
    price = float("19.99")
    print(f"Age: {age}; price: {price:.2f}")
    try:
        int("twenty")
    except ValueError:
        print("That text is not a valid integer.")

    # Non-empty strings are truthy, even when they say "False".
    print(f"bool('False') -> {bool('False')}")
    answer = " yes ".strip().lower() in {"yes", "y", "true", "1"}
    print(f"Parsed yes/no answer: {answer}")

    # input() returns text, so convert it before numeric calculations.
    age_text = "30"  # Replace with input("Age: ") to ask the user.
    print(f"Next year: {int(age_text) + 1}")

    # Use JSON, not str(), to serialize structured data.
    person = {"name": "Ada", "active": True}
    encoded = json.dumps(person)
    print(f"JSON: {encoded}")
    print(f"Decoded: {json.loads(encoded)}")










deal = "I love Python!"
print(deal[0:11:3])  # Slicing with a step of 3

trial = "learn2earn otukpo"
modify = trial.replace('learn2earn', 'TalentNation')
print(modify)

# ising if statements to check for the presence of a substring
if modify.startswith('learn'):
    print("they do not know their right and left")
else:
    print("they know their right and left")

dic_comp = {x: x**3 for x in range(3)}
print(dic_comp)



numbers = [4, 2, 7, 2, 8, 2, 4, 9]

most_repeated = None
highest_count = 0

# Loop through each unique number using set()
for num in set(numbers):
    count = numbers.count(num)
    print(count)

    # Update if we find a number with a higher count
    if count > highest_count:
        highest_count = count
        most_repeated = num

print(f"Most repeated number: {most_repeated} (appeared {highest_count} times)")









if __name__ == "__main__":
    # main()
    pass
