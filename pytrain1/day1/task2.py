def count_comleted_task(tasks):
    if not tasks:
        print("Task manager is currently empty and cannot be empty please add some task")
        import sys
        sys.exit()

    completed_task = 0
    for value in tasks:
        try:
            status_value = value["status"]
        except KeyError:
           return "failed to lookup non-existing key"
        

        if status_value == "completed":
         completed_task += 1
    return f"completed task: {completed_task}"

task = [
    {"title": "Build API", "status": "completed"},
    {"title": "Design database", "status": "pending"},
    {"title": "Write tests", "status": "completed"},
    {"title": "Deploy application", "status": "pending"},
]

if __name__ == "__main__":
   
    def main():
     print(count_comleted_task(task))

    main()


    #abs represents absolute difference that means it turns all negative numbers to positive integers
    def differences(a, b):
        return abs(a // b)

    print(differences(-10, 5))

    def least_difference(a, b, c):
        """Return the smallest difference between any two numbers
        among a, b and c.
        """
        diff1 = abs(a - b)
        diff2 = abs(b - c)
        diff3 = abs(a - c)
        return min(diff1, diff2, diff3)
        
    print(
        least_difference(1, 10, 100),
        least_difference(1, 10, 10),
        least_difference(5, 6, 7),
    )

    print(1, 2, 3, sep='...', flush=True )


    print("==============finding the max length of words in a list===================")
    items = ["apple", "banana", "growel", "anabella"]
    find_max_item_length = max(items, key=len)
    print(find_max_item_length)