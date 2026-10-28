tasks = [
    {"title": "Build API", "status": "completed"},
    {"title": "Design database", "status": "pending"},
    {"title": "Write tests", "status": "completed"},
    {"title": "Deploy application", "status": "pending"},
]

completed_task = 0
pending = 0
total_task = 0

if not tasks:
    print("Task manager is currently empty and cannot be empty please add some task")
    import sys
    sys.exit()
    

for value in tasks:
    
    status_value = value["status"]

    if status_value == "completed":
        completed_task += 1
        
    if status_value == "pending":
      pending += 1

    total_task += 1


print("total task found:", total_task)
print("pending task remaining:", pending)
print("completed task:", completed_task)

if total_task == 0:
    print("task is completely empty and cannot divide by 0 or an empty task please add some task to get the average")
else:
    percentage = completed_task / total_task * 100
    print("completed task percentage: ", percentage,"%")
