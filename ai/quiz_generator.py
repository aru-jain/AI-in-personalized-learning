import random

sample_questions = {
    "Variables": [
        {
            "question": "Which of the following is a valid variable name in Python?",
            "options": ["1name", "_name", "for", "my-var"],
            "answer": "_name"
        },
        {
            "question": "What keyword is used to assign a value to a variable?",
            "options": ["var", "let", "=", "define"],
            "answer": "="
        }
    ],
    "Loops": [
        {
            "question": "Which loop is used to iterate over a sequence?",
            "options": ["for", "while", "do-while", "switch"],
            "answer": "for"
        },
        {
            "question": "How do you stop a loop prematurely?",
            "options": ["continue", "break", "exit", "stop"],
            "answer": "break"
        }
    ],
    "Recursion": [
        {
            "question": "Recursion means a function:",
            "options": ["calls itself", "runs infinitely", "calls another function", "stops immediately"],
            "answer": "calls itself"
        },
        {
            "question": "Which keyword stops a recursive function?",
            "options": ["return", "stop", "end", "break"],
            "answer": "return"
        }
    ]
}

def generate_quiz(topic, num_questions=2):
    questions = sample_questions.get(topic, [])
    return random.sample(questions, min(num_questions, len(questions)))
