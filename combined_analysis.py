
import sqlite3
from pathlib import Path

# Connect Python to SQLite
db_path = Path(__file__).with_name("student_analysis.db")

connection = sqlite3.connect(db_path)
cursor = connection.cursor()

print("PYTHON + SQL INTEGRATION")
print("------------------------")

# Calculate average marks
query = """
SELECT
    AVG(python_score),
    AVG(sql_score),
    AVG(dbms_score)
FROM students;
"""

cursor.execute(query)
result = cursor.fetchone()

print("Average Python:", round(result[0], 2))
print("Average SQL:", round(result[1], 2))
print("Average DBMS:", round(result[2], 2))

# Find top 5 students
query = """
SELECT student_name,
       (python_score + sql_score + dbms_score) / 3.0
FROM students
ORDER BY 2 DESC
LIMIT 5;
"""

cursor.execute(query)

print("\nTOP 5 STUDENTS")

for row in cursor.fetchall():
    print(row[0], round(row[1], 2))

connection.close()

print("\nAnalysis completed successfully!")
