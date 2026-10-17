import os

quize_question = {
    "1": "what year did Nigeria got their first independece?",
    "2": "what is the name of the current president of nigeria?",
    "3": "what currency does nigeria uses?"
}

answer = {
    "1": "1960",
    "2": "tinibu",
    "3": "naira"
}

def start_quize(questions):
    score = 0
    start = True
    while start:
        choice = input("select a question from (1-3) select 0 to exit: ").strip().lower()

        for key, question in questions.items():
            if choice == key:
                print(f"{question}")
        else:
            pass
        select = input("Answer: ").strip().lower()

        for ans_key, ans in answer.items():
            if select == ans or ans_key:
                score += 1
                print(f"correct: [{ans}] is the right answer!!")
                
            else:
                print("Oops! Not this time, you entered a wrong answer.")

        if choice == "0":
            os.exit()

    start = False


print(start_quize(quize_question))