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

def main():
   print(count_comleted_task(task))

main()


#abs represents absolute difference that means it turns all negative numbers to positive integers
def differences(a, b):
   return abs(a // b)

print(differences(-10, 5))