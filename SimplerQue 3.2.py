questions = [
    #Just Plucked it into 1 line cant be bothered to spread it out if it works it works
    {"question": "What is the capital of France?", "options": ["London", "Paris", "Rome", "Berlin"], "answer": "Paris"},
    {"question": "Which planet is known as the Red Planet?", "options": ["Mars", "Jupiter", "Mercury", "Earth"], "answer": "Mars"},
    {"question": "What is the largest mammal?", "options": ["Elephant", "Whale", "Giraffe", "Hippopotamus"], "answer": "Whale"}
]
#just a score input and Sum calculation
score = sum(input(f"{q['question']} ({'/'.join(q['options'])}): ").strip().lower() == q["answer"].lower() for q in questions)


print(f"Your total score is: {score}/{len(questions)}")
#Aaron Kilbride