import sys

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
    counter = 0
    while start:
        choice = input("select a question from (1-3) select 0 to exit: ").strip().lower()

        if choice == "0":
            print("thank you for chosing glo.. bye")
            sys.exit()
            
        if counter == 3:
                      print(f"thank  you for playing total questio is 3 and you had gone {counter} times")
                      print(f"you scored: {len(questions)-score}")
                      sys.exit()
                        

        if choice in questions:
            print(questions[choice])

            select = input("Answer: ").strip().lower()

            if select == answer[choice]:
                score += 1
                counter += 1
                print(f"correct: [{answer[choice]}] is the right answer!!")
            else:
                print("Oops! Not this time, you entered a wrong answer.")

        else:
            print("Oops! Not this time, you entered a wrong answer.")
        
            
        
        
       
    start = False


print(start_quize(quize_question))