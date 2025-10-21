from utils.data_loader import load_data
from ai.recommendation import recommend_lessons
from ai.adaptive_difficulty import adjust_difficulty
from ai.feedback import generate_feedback
from ai.quiz_generator import generate_quiz
from ai.quiz_taker import take_quiz


# Load data
lessons = load_data("data/lessons.json")
learners = load_data("data/learners.json")
performance = load_data("data/performance.json")

learner_id = 1  # Example

# 1. Recommend Lessons
recommended = recommend_lessons(lessons, performance, learner_id)
print("Recommended Lessons:")
for lesson in recommended:
    print(f"{lesson['topic']} ({lesson['difficulty']})")

# 2. Show Feedback
print("\nFeedback:")
for perf in performance:
    if perf['learner_id'] == learner_id:
        lesson = next(l for l in lessons if l['id'] == perf['lesson_id'])
        feedback = generate_feedback(lesson['topic'], perf['score'])
        print(f"{lesson['topic']}: {feedback}")

# 3. Generate and Take Quiz for first recommended lesson
if recommended:
    lesson_topic = recommended[0]['topic']
    quiz = generate_quiz(lesson_topic)
    final_score = take_quiz(lesson_topic, quiz)
    print(f"You scored {final_score:.2f}% in {lesson_topic} quiz.")
