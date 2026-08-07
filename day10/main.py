#like button counter

def like_button_counter():
    #set the parent counter to zero
    counter = 0
    #declare a function that does the count per-click
    def per_click():
        #call in your non-local variable
        nonlocal counter
       
        counter = counter + 1
        print(f"thumbs_up {counter}")

    return per_click


user_click = like_button_counter()
user_click()
user_click()
user_click()
user_click()

