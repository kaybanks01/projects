def top_three_unique_scores(scores):

    unique_scores = []
    for score in scores:
        if score not in unique_scores:
            unique_scores.append(score)

       top_three = []
    remaining = unique_scores.copy()

    for _ in range(3):
        if len(remaining) == 0:
            break
        largest = remaining[0]
        for value in remaining:
            if value > largest:
                largest = value
        top_three.append(largest)
        remaining.remove(largest)

    return top_three


scores = [95, 80, 95, 76, 88, 100, 88]
print(top_three_unique_scores(scores))