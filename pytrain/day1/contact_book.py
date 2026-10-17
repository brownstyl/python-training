
#tuple =======
app_metadata = ("ContactBookApp", "v1.0", "2026")


#dictionary ======
contact = {
    "customer_1": {
        "name": "John Doe",
        "phone": "123-456-7890",
        "tags": {"VIP", "WORK"} #set ======
    },
    "customer_2": {
        "name": "Jane Smith",
        "phone": "987-654-3210",
        "tags": {"family", "friends"}
    }
}

add_contact = contact["customer_3"] = {
    "name": "Alice Johnson",
    "phone": "555-555-5555",
    "tags": {"FRIEND", "WORK"}
}


#print(f"BrownTech: {app_metadata[0]}, Version: {app_metadata[1]}, Invented_in: {app_metadata[2]}" )

# print(f"saved contact: Name:{contact['customer_1']['name']}, phone: {contact['customer_1']['phone']}, tags: {contact['customer_1']['tags']}")
# print(f"saved contact: Name:{contact['customer_2']['name']}, phone: {contact['customer_2']['phone']}, tags: {contact['customer_2']['tags']}")
# print(f"saved contact: Name:{contact['customer_3']['name']}, phone: {contact['customer_3']['phone']}, tags: {contact['customer_3']['tags']}")

for customer_id, customer_tags in contact.items():
    #print(f"{customer_id}: tags: {customer_tags['tags']}")
    if "VIP" in customer_tags['tags']:
        print(f" found in: {customer_id} Tag: {customer_tags['tags']} Note that: you're a vip member")
    else:
        print(f" {customer_id} you're just an ordinary member ")

print("==================================================")
#function implementation
def format_contact(name, phone):
    return f"Contact: {name} and Phone: {phone}"


print(format_contact("brown", 81118843322))

print("==================================================")


def calculate_bill(item_price, quantity):
    discount = 500
    sub_total = item_price * quantity
    print(f"Total: {sub_total}")

    if sub_total > 5000:
        dis = sub_total - discount
        return f"Note: a discount of {discount} was applied to your bill, so you can now pay {dis}"
    else:
        return f"Oops there's no discount for {sub_total}, buy something that total up to 5000 Naira so you can get a discount"
    

print(calculate_bill(300, 20))


print("==========default arguments===========")

def default_cal(item_price, quantity, discount = 500):
    sub_total = item_price * quantity
    return sub_total - discount

print(default_cal(10000, 3))


def calculate_custom_bill(item_price, quantity, discount_rate = 0.05):
    sub_total = item_price * quantity
    print(f"{sub_total * discount_rate} Discount was applied")
    return sub_total -(sub_total* discount_rate)

print(calculate_custom_bill(1000, 3))
print(calculate_custom_bill(1000, 3, 0.10))


#*agrs(AGUMENTS) AND **kwargs(KEY WORD ARGUMENTS)

print("==============*args (ARGUMENT implementation) ==============")

def _total_student_(*students):
    return sum(students)

print(_total_student_(50, 70, 30))

print("==============**kwargs (KEY-WORD ARGUMENT implementation) ==============")

def print_receipt_metadata(**metadata):
    for key, values in metadata.items():
        print(f"{key} : {values}")

print_receipt_metadata(name="bola",  office ="ikeja", drawer=4)


#test....

def sum_daily_sales(*amount):
    return sum(amount)

print(sum_daily_sales(400, 7400, 600, 600, 1000))


print("======Exercise on *args and **kwargs===========")

def sales_report(*amount, **branch_info):
    cal = sum(amount)
    return f"The total amount sold is {cal}, under {branch_info}"

#lambda function
add_vat = lambda total: total * 1.075

print(sales_report(3500,500, branch = "otukpo", cashier = "brown", shift ="morning_shift"))
print(add_vat(4000))
