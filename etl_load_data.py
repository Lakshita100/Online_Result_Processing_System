import pandas as pd
import mysql.connector
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Load CSV
df = pd.read_csv("Simple 100 Student Marks.csv")

# Add StudentID column (index starting from 1)
df.insert(0, 'StudentID', range(1, len(df) + 1))

# DB connection
conn = mysql.connector.connect(
    host=os.getenv('DB_HOST'),
    user=os.getenv('DB_USER'),
    password=os.getenv('DB_PASSWORD'),
    database=os.getenv('DB_NAME')
)
cursor = conn.cursor()

# Clear existing data
print("Clearing existing data...")
cursor.execute("DELETE FROM Results")
cursor.execute("DELETE FROM Students")
cursor.execute("DELETE FROM Subjects")
conn.commit()
print("Existing data cleared.")

# Subject columns (everything except StudentID and student_name)
subjects = [col for col in df.columns if col not in ['StudentID', 'student_name']]

# Insert subjects
for sub in subjects:
    cursor.execute(
        "INSERT INTO Subjects (SubjectName) VALUES (%s)",
        (sub,)
    )

conn.commit()
print("Subjects inserted successfully.")

# Insert students
for _, row in df.iterrows():
    cursor.execute("""
        INSERT INTO Students (StudentID, Name, Department, Year)
        VALUES (%s, %s, %s, %s)
    """, (row['StudentID'], row['student_name'], "AI&DS", 2))

conn.commit()
print("Students inserted.")

# Insert results for each student and subject
for _, row in df.iterrows():
    student_id = row['StudentID']
    
    for subject in subjects:
        marks = row[subject]
        score = float(marks)  # Marks are the score
        grade = 'PASS' if score >= 40 else 'FAIL'
        
        cursor.execute("""
            INSERT INTO Results (StudentID, Score, Grade)
            VALUES (%s, %s, %s)
        """, (student_id, score, grade))

conn.commit()
print("Results inserted successfully.")

# Close connection
cursor.close()
conn.close()
print("\nData loading completed successfully!")
print(f"Total students: {len(df)}")
print(f"Total subjects: {len(subjects)}")
print(f"Total results: {len(df) * len(subjects)}")

