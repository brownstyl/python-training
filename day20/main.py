votes = ["pizza", "tacos", "burgers", "pizza", "sushi", "pizza", "tacos"]

amount = None
highest_vote_count = 0

for num in set(votes):

    counter = votes.count(num)

    if counter > highest_vote_count:
        highest_vote_count = counter
        amount = num

print(f"{amount} voted {highest_vote_count} times")


print("=========================================")
# solving for the most repeated alphabet in a word ignoring spaces

message = "banana bandana"

winner = None
highest_count = 0

for word in set(message):
    if word == " ":
        continue
    count = message.count(word)
    if count > highest_count:
        highest_count = count
        winner = word

print(winner)
print(highest_count)
print(f"the value ({winner}), was seen ({highest_count}) times in the word")

print("=============================================")

numbers = [5, 2, 5, 8, 2, 9]
winners = []
highest_count = 0

for nums in set(numbers):

    count = numbers.count(nums)
    
    if count > highest_count:
        highest_count = count
        winners = [nums]
    elif count == highest_count:
        winners.append(nums)
    


print(winners)
print(highest_count)
print(f"the number {winners} appeared ({highest_count}) times in the list ")