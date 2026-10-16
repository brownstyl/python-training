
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