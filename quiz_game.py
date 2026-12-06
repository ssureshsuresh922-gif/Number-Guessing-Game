
questions = [
    {
        "question": "1. Which language is used for web development?",
        "options": ["A. HTML", "B. Python", "C. C", "D. Java"],
        "answer": "A"
    },
    {
        "question": "2. Which is a programming language?",
        "options": ["A. MS Word", "B. Java", "C. Paint", "D. Chrome"],
        "answer": "B"
    },
    {
        "question": "3. Which symbol is used for comments in Python?",
        "options": ["A. //", "B. /*", "C. #", "D. @"],
        "answer": "C"
    },
    {
        "question": "4. Which function displays output in Python?",
        "options": ["A. input()", "B. print()", "C. scan()", "D. show()"],
        "answer": "B"
    },
    {
        "question": "5. Which data type stores True or False?",
        "options": ["A. int", "B. str", "C. float", "D. bool"],
        "answer": "D"
    }
]

score = 0

print("Welcome to Quiz Game!")

for q in questions:
    print("\n" + q["question"])

    for option in q["options"]:
        print(option)

    user_answer = input("Enter your answer (A/B/C/D): ").upper()

    while user_answer not in ["A", "B", "C", "D"]:
        print("Invalid answer! Try again.")
        user_answer = input("Enter A/B/C/D: ").upper()

    if user_answer == q["answer"]:
        print("Correct Answer!")
        score += 1
    else:
        print("Wrong Answer!")

print("\nQuiz Completed!")
print("Your Score:", score, "/", len(questions))
