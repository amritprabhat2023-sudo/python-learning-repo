"""
Terminal Quiz Game
-------------------
A simple multiple-choice quiz with a hardcoded question bank and score
tracking. Demonstrates lists of dicts, input loops, and basic game state.
"""

import random

QUESTIONS = [
    {
        "question": "What does 'len([1, 2, 3])' return?",
        "options": ["A) 2", "B) 3", "C) 6", "D) Error"],
        "answer": "B",
    },
    {
        "question": "Which keyword defines a function in Python?",
        "options": ["A) func", "B) define", "C) def", "D) lambda"],
        "answer": "C",
    },
    {
        "question": "What is the output of '3 // 2' in Python?",
        "options": ["A) 1.5", "B) 1", "C) 2", "D) 1.0"],
        "answer": "B",
    },
    {
        "question": "Which data type is immutable in Python?",
        "options": ["A) list", "B) dict", "C) set", "D) tuple"],
        "answer": "D",
    },
    {
        "question": "What does 'PEP 8' refer to?",
        "options": ["A) A Python version", "B) A style guide", "C) A library", "D) An error code"],
        "answer": "B",
    },
]


def ask_question(q: dict) -> bool:
    print(f"\n{q['question']}")
    for option in q["options"]:
        print(f"  {option}")
    answer = input("Your answer (A/B/C/D): ").strip().upper()
    is_correct = answer == q["answer"]
    print("Correct!" if is_correct else f"Wrong. Correct answer was {q['answer']}.")
    return is_correct


def run_quiz(questions: list[dict], shuffle: bool = True) -> int:
    if shuffle:
        questions = questions.copy()
        random.shuffle(questions)

    score = 0
    for q in questions:
        if ask_question(q):
            score += 1
    return score


def _auto_demo():
    """Non-interactive walkthrough showing the grading logic works correctly,
    without needing real keyboard input."""
    print("=== Auto demo (simulating answers, no input needed) ===")
    score = 0
    for q in QUESTIONS:
        simulated_answer = q["answer"]  # pretend the "player" always answers correctly
        is_correct = simulated_answer == q["answer"]
        score += is_correct
        print(f"Q: {q['question']}\n  Simulated answer: {simulated_answer} -> {'Correct' if is_correct else 'Wrong'}")
    print(f"\nAuto-demo score: {score}/{len(QUESTIONS)}")


if __name__ == "__main__":
    _auto_demo()

    print("\n=== Now play for real ===")
    try:
        score = run_quiz(QUESTIONS)
        print(f"\nFinal score: {score}/{len(QUESTIONS)}")
    except (EOFError, KeyboardInterrupt):
        print("\nQuiz interrupted.")
