def quizGame():
    quiz = [
        {
            "question": "which Uni did Julius study?",
            "options": ["A: MUT", "B: TUK", "C:JKUAT"],
            "answer": "A",
        },
        {
            "question": "who is the current president of kenya?",
            "options":["A: Kafangi", "B: Jayden", "C: Kasongo"],
            "answer": "C",
        }
        
    ]

    score = 0

    print("🎉 Welcome to the Quiz Game! 🎉\n")

    #loop through the questions

    for q in quiz:
        print(q["question"])
        for option in q["options"]:
            print(option)
        
        answer = input("Your answer? (A/B/C): ").strip().upper()

        if answer == q["answer"]:
            print("Correct! \n")
            score += 1
            
        else:
            print(f"wrong! The correct answer is {q["answer"]}")

        print(f"Your score is {score}/{len(quiz)} points")

while True:
    quizGame()
    playAgain = input("Do you want to play again (yes/no): ").strip().lower()
    if playAgain != "yes":
        print("Thanks for playing! 👋")
        break