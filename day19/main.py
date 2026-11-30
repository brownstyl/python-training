"""Day 19: Learn how to convert values to and from strings in Python."""

import json


def main() -> None:
    print("DAY 19: STRING CONVERSION")

    # 1. Convert Python values into strings with str().
    print("\n1. Convert values to strings with str()")
    values = [42, 3.14, True, None, [1, 2, 3]]
    for value in values:
        text = str(value)
        print(f"{value!r} becomes {text!r} (type: {type(text).__name__})")

    # f-strings are a convenient way to put values into readable text.
    name = "Ada"
    score = 95
    print(f"An f-string: {name} scored {score}.")

    # str() is for readable text; repr() is useful for seeing a value clearly.
    message = "hello\nworld"
    print(f"str():  {str(message)}")
    print(f"repr(): {repr(message)}")

    # 2. Parse strings into numbers.
    print("\n2. Convert numeric strings into numbers")
    age_text = "  25 "
    age = int(age_text)
    price_text = "19.99"
    price = float(price_text)
    print(f"int({age_text!r}) -> {age} (type: {type(age).__name__})")
    print(f"float({price_text!r}) -> {price} (type: {type(price).__name__})")

    # int() can parse a string using a base such as binary (base 2).
    binary_text = "1010"
    print(f"int({binary_text!r}, 2) -> {int(binary_text, 2)}")

    # Invalid numeric text raises ValueError, so validate untrusted text.
    number_text = "twenty"
    try:
        number = int(number_text)
    except ValueError:
        print(f"int({number_text!r}) failed: it is not a whole-number string.")
    else:
        print(f"Converted number: {number}")

    # int() does not silently round decimal strings.
    try:
        int("3.9")
    except ValueError:
        print('int("3.9") fails; parse as float first if decimals are expected.')
    print(f"int(float('3.9')) -> {int(float('3.9'))} (truncates toward zero)")

    # 3. Converting text to bool needs special care.
    print("\n3. Convert strings to bool carefully")
    print(f"bool('') -> {bool('')}")
    print(f"bool('False') -> {bool('False')}  # non-empty strings are truthy")

    answer_text = " false "
    normalized_answer = answer_text.strip().casefold()
    answer = normalized_answer in {"true", "yes", "y", "1"}
    print(f"{answer_text!r} interpreted as yes/no -> {answer}")
    print("Choose the accepted words explicitly when parsing yes/no input.")

    # 4. Format numbers when turning them into display text.
    print("\n4. Format values for display")
    amount = 12.5
    print(f"Default: {amount}")
    print(f"Two decimal places: {amount:.2f}")
    print(f"Thousands separator: {1234567:,}")

    # 5. input() always returns str; convert it before doing numeric math.
    print("\n5. Remember: input() returns a string")
    print("Example: age = int(input('How old are you? '))")
    print("For real input, handle ValueError if the person enters non-numeric text.")

    # str() on a collection is not a standard data-storage format.
    print("\n6. Use JSON when you need structured data as text")
    person = {"name": "Ada", "active": True}
    json_text = json.dumps(person)
    restored_person = json.loads(json_text)
    print(f"JSON text: {json_text}")
    print(f"Restored value: {restored_person} (type: {type(restored_person).__name__})")

    print("\nKey idea: str(value) makes display text; int(), float(), and")
    print("explicit rules parse text back into the type your program needs.")


if __name__ == "__main__":
    main()
