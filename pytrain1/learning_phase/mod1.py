import json

from pytrain1.day1.task2 import count_comleted_task

task = [
    {"title": "Build API", "status": "completed"},
    {"title": "Design database", "status": "completed"},
    {"title": "Write tests", "status": "completed"},
    {"title": "Deploy application", "status": "pending"},
]

if __name__ == "__main__":
    print(json.dumps({"name":"brownstyl"}))
    print(count_comleted_task(task))