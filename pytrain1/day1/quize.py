

quize_question = {
    "1": "what year did Nigeria got their first independece?",
    "2": "what is the name of the current president of nigeria?",
    "3": "what currency does nigeria uses?"
}

answer = {
    "1": "1960",
    "2": "Tinubu",
    "3": "naira"
}

def start_quize(questions):
    score = 0
    answered_questions = set()
    question_choices = ", ".join(questions)

    while True:
        choice = input(
            f"Select a question ({question_choices}) or enter 0 to exit: "
        ).strip().lower()

        if choice == "0":
            print(f"thank you for playing. You scored: {score}/{len(questions)}")
            break

        if choice not in questions:
            print("Oops! Not this time, you entered an invalid question number.")
            continue

        if choice in answered_questions:
            print("You already answered that question. Please choose another.")
            continue

        print(questions[choice])

        select = input("Answer: ").strip().lower()
        
        answered_questions.add(choice)

        if select == answer[choice].lower():
            score += 1
            print(f"correct: [{answer[choice]}] is the right answer!!")
        else:
            print("Oops! that's not the correct ans")

        if len(answered_questions) == len(questions):
            print(f"Thank you for playing. You scored: {score}/{len(questions)}")
            break


start_quize(quize_question)