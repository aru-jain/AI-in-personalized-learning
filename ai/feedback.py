def generate_feedback(topic, score):
    if score > 80:
        return f"Great! You mastered {topic}."
    elif score >= 50:
        return f"You did okay in {topic}. Review key concepts to improve."
    else:
        return f"You need more practice in {topic}. Focus on examples and exercises."
