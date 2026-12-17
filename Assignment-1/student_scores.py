
import requests
import matplotlib.pyplot as plt

API_URL = (
    "https://raw.githubusercontent.com/"
    "Reena-Kowsar-Shaik/AccuKnox-AI-Security-Engineer-Assessment/"
    "main/Assignment-1/student_scores.json"
)

# Fetch student scores
response = requests.get(API_URL, timeout=15)
response.raise_for_status()

students = response.json()

if not students:
    raise ValueError("No student records found.")

# Calculate average score
names = [student["name"] for student in students]
scores = [float(student["score"]) for student in students]

average = sum(scores) / len(scores)

print(f"Average student score: {average:.2f}")

# Display bar chart
plt.bar(names, scores)
plt.xlabel("Students")
plt.ylabel("Scores")
plt.title("Student Scores")
plt.ylim(0, 100)
plt.tight_layout()
plt.show()
