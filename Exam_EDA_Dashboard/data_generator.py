import pandas as pd
import numpy as np
import random

np.random.seed(42)

students = 300

student_ids = [f"S{i+1:03d}" for i in range(students)]
names = [f"Student_{i+1}" for i in range(students)]
grades = np.random.choice(["Grade 6", "Grade 7", "Grade 8", "Grade 9", "Grade 10"], students)
genders = np.random.choice(["Male", "Female"], students)
subjects = np.random.choice(["Maths", "English", "Science", "Social", "Computer"], students)
scores = np.random.randint(35, 100, students)
attendance = np.random.randint(60, 100, students)
exam_type = np.random.choice(["Midterm", "Final"], students)
year = np.random.choice([2023, 2024], students)
teachers = np.random.choice(["Mr. Kumar", "Ms. Priya", "Mr. Arjun", "Ms. Lakshmi"], students)

df = pd.DataFrame({
    "Student_ID": student_ids,
    "Student_Name": names,
    "Grade": grades,
    "Gender": genders,
    "Subject": subjects,
    "Exam_Score": scores,
    "Attendance_Percentage": attendance,
    "Exam_Type": exam_type,
    "Year": year,
    "Class_Teacher": teachers
})

df.to_csv("exam_results.csv", index=False)
print("Dataset created successfully!")
