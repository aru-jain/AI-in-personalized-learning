def take_quiz(topic, questions):
    print(f"\nStarting Quiz for {topic}:\n")
    score = 0

    for i, q in enumerate(questions, start=1):
        print(f"Q{i}: {q['question']}")
        for j, option in enumerate(q['options'], start=1):
            print(f"  {j}. {option}")

        # Ask for user choice (1, 2, 3, 4)
        while True:
            try:
                choice = int(input("Your answer (1-4): "))
                if 1 <= choice <= len(q['options']):
                    break
                else:
                    print("Please enter a valid option number.")
            except ValueError:
                print("Enter a number (1-4).")

        selected = q['options'][choice - 1]
        if selected.strip().lower() == q['answer'].strip().lower():
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong. Correct answer: {q['answer']}\n")

    final_score = (score / len(questions)) * 100
    print(f"Your quiz score: {final_score:.2f}%\n")
    return final_score
