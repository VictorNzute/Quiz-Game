def run_quiz():
    score =  0
    questions = {
        "What is the capital of Nigeria?" : "Abuja",
        "Who was the first president of the United States?" : "George Washington",
        "What is the largest planet in our solar system?" : "Jupiter",
        "What is the chemical symbol for water?" : "H2O",
        "What is the hardest natural substance on Earth?" : "Diamond"

    } 
    for question, answer in questions.items():
        user_input = input(question + " ")
        if user_input.strip().lower() == answer.lower():
            print("CORRECT!")
            score += 1
        else:
            print(f"WRONG ANSWER! The correct answer is {answer}.")
    print(f"Your final score is {score} out of {len(questions)}")

if __name__ == "__main__":
    run_quiz()