def highest_score(students):
    top_student = students[0]
    for student in students[1:]:
        if student["score"] > top_student["score"]:
            top_student = student
    return top_student["name"]


students = [
    {"name": "John", "score": 87},
    {"name": "Jane", "score": 95},
    {"name": "Mike", "score": 91}
]

print(highest_score(students))