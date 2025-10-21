def recommend_lessons(lessons, performance, learner_id):
    recommendations = []
    
    # Recommend lessons where learner scored < 60
    weak_lessons = [p['lesson_id'] for p in performance if p['learner_id'] == learner_id and p['score'] < 60]
    
    for lesson in lessons:
        if lesson['id'] in weak_lessons:
            recommendations.append(lesson)
    
    # Sort by difficulty: Easy -> Hard
    difficulty_order = {"Easy": 1, "Medium": 2, "Hard": 3}
    recommendations.sort(key=lambda x: difficulty_order[x["difficulty"]])
    
    return recommendations
