# quiz_game.py

questions = [
    {
        "question": "What is the capital of France?",
        "options": ["A. Paris", "B. Rome", "C. Madrid", "D. Berlin"],
        "answer": "A"
    },
    {
        "question": "What is 5 + 7?",
        "options": ["A. 10", "B. 12", "C. 13", "D. 14"],
        "answer": "B"
    },
    {
        "question": "What is the biggest planet?",
        "options": ["A. Venus", "B. Saturn", "C. Earth", "D. Jupiter"],
        "answer": "D"
    },
    {
        "question": "Which animal is considered man's best friend?",
        "options": ["A. Cat", "B. Horse", "C. Dog", "D. Hamster"],
        "answer": "C"
    }
]

def ask_question(q):
    """Displays a question and returns user's answer."""
    print("\n" + q["question"])
    for option in q["options"]:
        print(option)
    try:
        return input("Your answer (A/B/C/D): ").strip().upper()
    except EOFError:
        return None

def check_answer(user_answer, correct_answer):
    """Checks if user's answer is correct."""
    return user_answer == correct_answer

def calculate_score(results):
    """Calculates the score from list of booleans."""
    return sum(results)

def main():
    score_results = []

    for q in questions:
        answer = ask_question(q)
        if answer is None:
            print("\n⚠️ No input received. Exiting quiz early.")
            break

        correct = check_answer(answer, q["answer"])
        score_results.append(correct)

        if correct:
            print("  ✅ Correct!")
        else:
            print(f"  ❌ Wrong! The correct answer was {q['answer']}.")

    final_score = calculate_score(score_results)
    print(f"\nYour final score: {final_score}/{len(score_results)}")

if __name__ == "__main__":
    main()
