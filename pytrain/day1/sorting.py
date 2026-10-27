product = [
    {"name": "laptop", "price":1200, "rating":2.4},
    {"name": "mouse", "price":300, "rating":5.4},
    {"name": "dell", "price":4000, "rating":3.4},
]

best_rated = max(product, key= lambda x: x["rating"])
print(best_rated)