
students = {
    "S001": {
        "name": "Alice Chen",
        "courses": {
            "CS101": {"grade": 92, "credits": 3},
            "MATH201": {"grade": 88, "credits": 4},
            "AI301": {"grade": 95, "credits": 3},
        },
        "advisor": "Dr. Smith",
    },
    "S002": {
        "name": "Bob Lee",
        "courses": {
            "CS101": {"grade": 85, "credits": 3},
            "MATH201": {"grade": 90, "credits": 4},
        },
        "advisor": "Dr. Patel",
    },
}





# 1) Get Alice's AI301 grade
alice_grade = students["S001"]["courses"]["AI301"]["grade"]
print(f"Alice AI301 Grade: {alice_grade}")

# 2) Bob's Weighted GPA
bob_courses = students["S002"]["courses"]
total_points = 0
total_credits = 0

for course in bob_courses.values():
    total_points += course["grade"] * course["credits"]
    total_credits += course["credits"]

bob_gpa = total_points / total_credits
print(f"Bob's GPA: {bob_gpa}")

# 3) All students in CS101
cs101_list = []
for sid in students:
    if "CS101" in students[sid]["courses"]:
        cs101_list.append(students[sid]["name"])
print(f"In CS101: {cs101_list}")

# 4) Average grade across all courses
all_grades = []
for sid in students:
    for course in students[sid]["courses"].values():
        all_grades.append(course["grade"])

avg = sum(all_grades) / len(all_grades)
print(f"Overall Average: {avg}")

# 5) Student with highest GPA
highest_gpa = 0
top_student_name = ""

for sid in students:
    # Calculate GPA for current student
    s_points = 0
    s_credits = 0
    for c in students[sid]["courses"].values():
        s_points += c["grade"] * c["credits"]
        s_credits += c["credits"]

    current_gpa = s_points / s_credits

    # Check if this is the highest we've seen
    if current_gpa > highest_gpa:
        highest_gpa = current_gpa
        top_student_name = students[sid]["name"]

print(f"Highest GPA: {top_student_name}")



#Lab 5

import json
from pathlib import Path

# 1) Load training config from JSON
config_path = Path("config.json")


if not config_path.exists():
    with open(config_path, "w") as f:
        json.dump({"learning_rate": 0.01, "batch_size": 32, "epochs": 10}, f)

# Load config.json from disk
with open(config_path, "r") as f:
    config = json.load(f)

# Print config values
print("--- Training Configuration ---")
for key, value in config.items():
    print(f"{key}: {value}")

# 2) Simulate training results (dict)
results = {
    "status": "success",
    "final_accuracy": 0.945,
    "total_epochs_run": config.get("epochs", 0),
    "model_name": "ResNet-50"
}

# 3) Save results to JSON safely
results_path = Path("results.json")

#  Create results dict and write to results.json

with open(results_path, "w") as f:
    json.dump(results, f, indent=4) 

print(f"\nResults successfully saved to {results_path}")