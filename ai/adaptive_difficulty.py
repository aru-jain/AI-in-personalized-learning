def adjust_difficulty(current_score, current_difficulty):
    order = ["Easy", "Medium", "Hard"]
    
    if current_score > 80:
        # Move to next difficulty
        if current_difficulty != "Hard":
            return order[order.index(current_difficulty)+1]
    elif current_score < 50:
        # Move to easier difficulty
        if current_difficulty != "Easy":
            return order[order.index(current_difficulty)-1]
    return current_difficulty
