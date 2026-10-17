quize_question = {
    "1": "what year did Nigeria got their first independece?",
    "2": "what is the name of the current president of nigeria?",
    "3": "what currency does nigeria uses?"
}

answer

def start_quize(questions):
    score = 0
    for key, question in questions.items():
        choice = input("select a question: ").strip().lower()
        if choice == key:
            return f"{question}"

print(start_quize(quize_question))