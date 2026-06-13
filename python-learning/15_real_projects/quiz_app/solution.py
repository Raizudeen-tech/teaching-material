def get_questions():
    return [
        {
            "question": "What is the capital of France?",
            "options": ["A) London", "B) Berlin", "C) Paris", "D) Madrid"],
            "answer": "C"
        },
        {
            "question": "Which programming language is this quiz written in?",
            "options": ["A) Java", "B) Python", "C) C++", "D) JavaScript"],
            "answer": "B"
        },
        {
            "question": "What is 5 + 7?",
            "options": ["A) 10", "B) 11", "C) 12", "D) 13"],
            "answer": "C"
        }
    ]

def run_quiz(questions):
    score = 0
    
    print("Welcome to the Quiz!\n")
    
    for i, q in enumerate(questions, 1):
        print(f"Question {i}: {q['question']}")
        for opt in q['options']:
            print(opt)
            
        answer = input("Your answer (A/B/C/D): ").upper()
        
        if answer == q['answer']:
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong! The correct answer was {q['answer']}.\n")
            
    return score

def main():
    questions = get_questions()
    total = len(questions)
    
    score = run_quiz(questions)
    
    print(f"Quiz completed!")
    print(f"Your final score is {score}/{total}")
    
    percentage = (score / total) * 100
    print(f"Percentage: {percentage:.1f}%")

if __name__ == "__main__":
    main()
