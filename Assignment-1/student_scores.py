import matplotlib.pyplot as plt

students = [
    {"name": "Anu", "score": 85},
    {"name": "Ravi", "score": 90},
    {"name": "Priya", "score": 78},
    {"name": "Kiran", "score": 92},
    {"name": "Sita", "score": 88}
]


scores = [student["score"] for student in students]
average = sum(scores) / len(scores) if scores else 0

print(f"Average student score: {average:.2f}")


names = [student["name"] for student in students]

plt.bar(names, scores)
plt.xlabel("Students")
plt.ylabel("Scores")
plt.title("Student Scores")
plt.ylim(0, 100)
plt.show()
